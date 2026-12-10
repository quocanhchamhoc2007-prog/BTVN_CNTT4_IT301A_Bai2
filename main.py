"""Chương trình menu tiết kiệm tích lũy Techcombank."""

from tiet_kiem import (
    money,
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table
)


def show_menu():
    """In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc số nguyên trong khoảng cho phép."""

    value = input(prompt).strip()

    if not value.isdigit() or not low <= int(value) <= high:
        raise ValueError(message)

    return int(value)


def main():
    """Chạy chương trình menu."""

    principal = None
    rate_bp = None

    while True:
        show_menu()

        try:
            choice = read_count(
                "Chọn chức năng (1-5): ",
                1,
                5,
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )

            # Chức năng 1: Nhập tiền gửi và lãi suất
            if choice == 1:
                new_principal = parse_money(
                    input("Tiền gửi (đồng): ")
                )

                new_rate = parse_rate(
                    input("Lãi suất (%/năm): ")
                )

                principal = new_principal
                rate_bp = new_rate

                print(
                    f"Đã lưu: gửi {money(principal)}, "
                    f"lãi {rate_bp / 100:.2f}%/năm."
                )

            # Chức năng 2: Số dư sau n tháng
            elif choice == 2:
                if principal is None:
                    print(
                        "Chưa nhập tiền gửi và lãi suất (chức năng 1)."
                    )
                    continue

                months = read_count(
                    "Số tháng: ",
                    1,
                    600,
                    "Số tháng phải là số nguyên từ 1 đến 600"
                )

                result = balance_after(
                    principal, rate_bp, months
                )

                print(f"Sau {months} tháng: {money(result)}")

            # Chức năng 3: Số tháng để đạt mục tiêu
            elif choice == 3:
                if principal is None:
                    print(
                        "Chưa nhập tiền gửi và lãi suất (chức năng 1)."
                    )
                    continue

                target = parse_money(
                    input("Số tiền mục tiêu (đồng): ")
                )

                months = months_to_reach(
                    principal, rate_bp, target
                )

                print(
                    f"Cần {months} tháng để đạt {money(target)}."
                )

            # Chức năng 4: Bảng số dư cuối mỗi năm
            elif choice == 4:
                if principal is None:
                    print(
                        "Chưa nhập tiền gửi và lãi suất (chức năng 1)."
                    )
                    continue

                years = read_count(
                    "Số năm: ",
                    1,
                    50,
                    "Số năm phải là số nguyên từ 1 đến 50"
                )

                results = yearly_table(
                    principal, rate_bp, years
                )

                for index, amount in enumerate(results, start=1):
                    print(f"Năm {index}: {money(amount)}")

            # Chức năng 5: Thoát
            elif choice == 5:
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()