# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | phone_text (kiểu str), items_text (kiểu str) | Đã tạo đơn DTxxxx. (lưu vào orders, gom mã đơn vào by_phone và tăng biến next) | Số sai dạng in Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; dòng thuốc thiếu x, số lượng ngoài 1 đến 10, mã ngoài 2 đến 8 ký tự chữ số, có ký tự lạ hoặc rỗng in Lỗi: Dòng thuốc sai dạng: <phần sai>; thuốc trùng (không phân biệt hoa thường) in Lỗi: Thuốc lặp trong đơn: <MÃ>; mọi lỗi đều không tăng mã đơn |
| 2 (2 cách tra) | phone_text (kiểu str), sub_choice (1 hoặc 2) | Cách 1 in Các đơn: <ds mã đơn theo thứ tự tạo>; Cách 2 in Mua nhiều nhất: <MÃ> (<tổng>) (bằng nhau lấy thuốc xuất hiện trước) | Số sai dạng báo lỗi số điện thoại như chức năng 1; khách không có đơn hoặc đã hủy hết đơn in Lỗi: Khách <số> chưa có đơn; chọn sai menu phụ in Lựa chọn không hợp lệ. |
| 3 | order_text (kiểu str) | Đã hủy đơn của khách <số>. (xóa đơn khỏi orders và gỡ mã đơn khỏi by_phone, xóa khóa số điện thoại nếu hết đơn) | Mã đơn không tồn tại hoặc đã hủy trước đó in Lỗi: Không có đơn <MÃ> |
| Menu | choice (kiểu str) | Chạy chức năng từ 1 đến 3, chọn 4 in Đang lưu <số đơn> đơn. Tạm biệt! rồi dừng | Nhập sai (chữ, số ngoài 1-4, Enter trống) in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. và lặp lại |

## 2. Luồng chương trình

1. Gọi make_book() để tạo sổ đơn mẫu gồm dict orders (lưu chi tiết đơn theo mã đơn), dict by_phone (gom list mã đơn theo số điện thoại đã chuẩn hóa) và bộ đếm next bắt đầu từ 4 sau 3 đơn mẫu DT0001 đến DT0003.
2. Chạy vòng lặp vô hạn while True:
   - Gọi show_menu() hiển thị 4 chức năng chính.
   - Đọc lựa chọn choice người dùng nhập từ bàn phím.
   - Nếu choice là 1: đọc số điện thoại và chuỗi thuốc, gọi add_order để kiểm tra số điện thoại trước rồi mới tách và kiểm tra từng dòng thuốc bằng parse_items (dùng set phát hiện thuốc lặp không phân biệt hoa thường); chỉ khi toàn bộ hợp lệ mới cấp mã DTxxxx, tăng next, lưu vào orders và gọi setdefault để nối mã vào by_phone; dính ValueError thì in Lỗi: kèm thông báo.
   - Nếu choice là 2: gọi lookup_menu đọc số điện thoại, hiển thị menu phụ rồi đọc lựa chọn 1 hoặc 2; chọn 1 gọi orders_of tra thẳng trên by_phone, chọn 2 gọi top_medicine cộng dồn số lượng thuốc qua các đơn của khách bằng dict và chọn thuốc nhiều nhất (ưu tiên xuất hiện trước khi bằng nhau); dính lỗi thì in thông báo, chọn sai menu phụ thì báo lựa chọn không hợp lệ.
   - Nếu choice là 3: đọc mã đơn, gọi cancel_order chuẩn hóa chữ hoa, kiểm tra có trong orders rồi xóa khỏi orders và gỡ khỏi danh sách trong by_phone (nếu khách hết đơn thì xóa luôn khóa số điện thoại); không thấy mã đơn thì báo lỗi.
   - Nếu choice là 4: in tổng số đơn hiện có bằng len(orders) kèm lời tạm biệt và dùng break thoát khỏi vòng lặp.
   - Trường hợp khác: báo lựa chọn không hợp lệ và hỏi lại.

## 3. Hai dict sau từng thao tác

| Thao tác | orders | by_phone |
|---|---|---|
| Khởi tạo mẫu (next là 4) | DT0001: 0912345678 với (PARA, 2), (VITC, 1); DT0002: 0987654321 với (AMOX, 1); DT0003: 0912345678 với (VITC, 3) | 0912345678 -> [DT0001, DT0003]; 0987654321 -> [DT0002] |
| 2. Tra cứu 0912345678, chọn 1 (Danh sách đơn) | Giữ nguyên 3 đơn DT0001, DT0002, DT0003 | Giữ nguyên 0912345678 -> [DT0001, DT0003]; 0987654321 -> [DT0002] |
| 2. Tra cứu 0912345678, chọn 2 (Thuốc mua nhiều nhất) | Giữ nguyên 3 đơn DT0001, DT0002, DT0003 | Giữ nguyên 0912345678 -> [DT0001, DT0003]; 0987654321 -> [DT0002] |
| 1. Tạo đơn 0987654321, PARA x1, VITC x2, para x3 (lỗi thuốc lặp) | Không đổi, next vẫn là 4 | Không đổi |
| 1. Tạo đơn 0987654321, AMOX 2 (lỗi sai dạng dòng thuốc) | Không đổi, next vẫn là 4 | Không đổi |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

- Vì sao phải tạo mã đơn sau khi kiểm tra xong toàn bộ dữ liệu: nếu cấp mã và tăng biến next trước rồi mới kiểm tra số điện thoại hoặc dòng thuốc thì khi người dùng nhập sai (sai dạng, thuốc lặp), đơn bị từ chối nhưng bộ đếm next đã bị nhảy mất một số, làm chuỗi mã đơn DTxxxx bị khuyết lỗ không liên tục. Đặt bước cấp mã ở sau cùng đảm bảo chỉ đơn hợp lệ mới nhận mã và đơn kế tiếp luôn lấy số liền sau.
- Big-O của tra đơn theo khách (orders_of) so với duyệt list toàn bộ đơn (với N là tổng số đơn của cả chuỗi nhà thuốc và k là số đơn riêng của một khách):
  - Với cách dùng dict by_phone hiện tại: băm số điện thoại và tra trực tiếp vào bảng băm mất O(1) trung bình, sau đó sao chép list mã đơn của khách mất O(k), hoàn toàn không phụ thuộc vào tổng N đơn của toàn hệ thống (nên xử lý nhanh 30.000 đơn và 3.000 lần tra).
  - Với cách cũ lưu toàn bộ đơn trong một list: mỗi lần tra đơn của một khách phải quét qua toàn bộ N đơn để lọc ra đơn trùng số điện thoại nên tốn O(N) cho mỗi lượt tra; nếu có Q khách tra cứu sẽ tốn O(Q * N), rất chậm khi dữ liệu nhà thuốc lớn.