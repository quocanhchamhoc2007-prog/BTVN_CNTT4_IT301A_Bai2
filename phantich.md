# **Phân tích và thiết kế: Tiết kiệm tích lũy Techcombank**

## **1\. Input / Output**

| Chức năng | Dữ liệu nhập | Kết quả / Thông báo |
| ----- | ----- | ----- |
| **1\. Nhập tiền** | **Tiền gửi, lãi suất (chuỗi)** | **Lưu thông tin thành công** |
| **2\. Số dư** | **Số tháng (1–600)** | **In số dư sau n tháng** |
| **3\. Đạt mục tiêu** | **Số tiền mục tiêu** | **In số tháng cần thiết** |
| **4\. Bảng năm** | **Số năm (1–50)** | **In số dư cuối mỗi năm** |
| **5\. Thoát** | **Không** | **Cảm ơn quý khách** |

**Các trường hợp lỗi:**

**Chưa nhập tiền: Chưa nhập tiền gửi và lãi suất (chức năng 1).**

**Nhập sai dữ liệu: Lỗi: \<thông báo\>**

**Lãi bằng 0: Số dư không tăng, không bao giờ đạt mục tiêu.**

**Quá 600 tháng: Cần hơn 600 tháng để đạt mục tiêu.**

**Đã đạt mục tiêu: Trả về 0 tháng.**

## **2\. Luồng chương trình**

**Hiển thị menu chính.**

**Nhập lựa chọn từ 1 đến 5\.**

**Thực hiện chức năng tương ứng.**

**Nếu dữ liệu sai, in thông báo lỗi và quay lại menu.**

**Nếu chọn 5, in lời cảm ơn và kết thúc chương trình.**

## **3\. Ba hàm đệ quy**

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
| ----- | ----- | ----- | ----- |
| **balance\_after** | **Số tháng \= 0** | **Tính lãi rồi giảm tháng đi 1** | **Tháng giảm về 0** |
| **months\_to\_reach** | **Số dư ≥ mục tiêu** | **Tính lãi, tăng số tháng lên 1** | **Đạt mục tiêu hoặc gặp giới hạn 600 tháng** |
| **yearly\_table** | **Số năm \= 0** | **Tính số dư 12 tháng rồi giảm số năm đi 1** | **Số năm giảm về 0** |

## **4\. Độ sâu đệ quy và giới hạn 600 tháng**

**months\_to\_reach tối đa 601 tầng gọi, tính cả lần gọi đầu tiên.**

**Giới hạn 600 tháng giúp tránh đệ quy vô hạn.**

**Nếu không đạt mục tiêu sau 600 tháng, chương trình báo lỗi thay vì tiếp tục đệ quy gây RecursionError.**

