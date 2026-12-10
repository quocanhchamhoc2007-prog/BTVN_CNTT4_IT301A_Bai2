"""Nghiệp vụ tính tiết kiệm tích lũy Techcombank.
Tiền tính bằng đồng, lãi suất tính bằng điểm cơ bản.
Các hàm tính toán sử dụng đệ quy, không dùng vòng lặp.
"""

MAX_MONTHS = 600


def money(amount):
    """Định dạng tiền Việt Nam."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_money(text):
    """Kiểm tra và chuyển tiền gửi thành số nguyên."""
    text = text.strip()
    if not text.isdigit() or not 1000000 <= int(text) <= 10000000000:
        raise ValueError(
            "Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000"
        )
    return int(text)


def parse_rate(text):
    """Chuyển lãi suất thành điểm cơ bản."""
    message = "Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân"
    text = text.strip().replace(",", ".")
    whole, _, frac = text.partition(".")

    if not whole.isdigit() or len(frac) > 2 or (frac and not frac.isdigit()):
        raise ValueError(message)

    value = int(whole) * 100 + int((frac + "00")[:2])

    if value > 2000:
        raise ValueError(message)

    return value


def balance_after(principal, rate_bp, months):
    """Tính số dư sau n tháng bằng đệ quy."""

    # Trường hợp cơ sở
    if months <= 0:
        return principal

    # Tính lãi tháng hiện tại
    interest = principal * rate_bp // 120000
    new_balance = principal + interest

    # Đệ quy cho tháng tiếp theo
    return balance_after(new_balance, rate_bp, months - 1)


def months_to_reach(principal, rate_bp, target, months=0):
    """Tìm số tháng ít nhất để đạt mục tiêu bằng đệ quy."""

    # Đã đạt mục tiêu
    if principal >= target:
        return months

    # Kiểm tra giới hạn 600 tháng
    if months >= MAX_MONTHS:
        raise ValueError("Cần hơn 600 tháng để đạt mục tiêu")

    # Tính lãi tháng hiện tại
    interest = principal * rate_bp // 120000

    # Không có lãi thì không thể đạt mục tiêu
    if interest == 0:
        raise ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")

    new_balance = principal + interest

    # Đệ quy sang tháng tiếp theo
    return months_to_reach(
        new_balance, rate_bp, target, months + 1
    )


def yearly_table(principal, rate_bp, years):
    """Tạo danh sách số dư cuối mỗi năm bằng đệ quy."""

    # Trường hợp cơ sở
    if years <= 0:
        return []

    # Tính số dư sau 12 tháng
    new_balance = balance_after(principal, rate_bp, 12)

    # Chính yearly_table gọi lại chính nó
    return [new_balance] + yearly_table(
        new_balance, rate_bp, years - 1
    )