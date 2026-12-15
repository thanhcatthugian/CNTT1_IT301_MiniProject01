# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên: Quách Trần Anh**
- **Lớp: CNTT1**
- **Link repository:https://github.com/thanhcatthugian/CNTT1_IT301_MiniProject01**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:Windows 10,Python 3.11**

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hàng đợi danh sách liên kết (`LinkedQueue`) | `enqueue` $O(1)$, `dequeue` $O(1)$, `size` $O(1)$ | Phản ánh đúng quy tắc vào trước ra trước (FIFO), thêm ở cuối và lấy ở đầu đều tốn hằng số thời gian nhờ giữ hai con trỏ `head` và `tail`. | `list` của Python vì thao tác lấy phần tử ở đầu `pop(0)` tốn $O(n)$ do phải dịch chuyển toàn bộ phần tử phía sau. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai hàng đợi `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kèm biến đếm `_lien_tiep` | Kiểm tra rỗng $O(1)$, `dequeue` $O(1)$ | Tách riêng hai luồng xe giúp lấy xe ưu tiên ngay lập tức trong $O(1)$ mà vẫn dễ kiểm soát giới hạn tối đa 3 xe ưu tiên liên tiếp. | Dùng một `list` chung rồi duyệt tìm xe ưu tiên mỗi lần gọi vì mất $O(n)$ cho mỗi lượt điều phối. |
| Xe rời hàng chờ (FR-07) | Danh sách liên kết đơn (`LinkedQueue.roi_hang`) | Tìm kiếm và ngắt liên kết node: $O(n)$ | Hỗ trợ xóa trực tiếp node ở vị trí bất kỳ (đầu, giữa, cuối) bằng cách nối lại con trỏ `prev.next` mà không cần dồn mảng. | Dùng `LinkedQueue` chỉ có `enqueue`/`dequeue` thuần túy vì không thể bỏ xe ở giữa hàng mà không làm xáo trộn thứ tự các xe còn lại. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) kết hợp hai ngăn xếp `LinkedStack` (`_lich_su`, `_lam_lai`) | `push` $O(1)$, `pop` $O(1)$, `clear` $O(1)$; `insert`/`remove` trên `list` $O(n)$ | Ngăn xếp (LIFO) lưu và khôi phục thao tác gần nhất tự nhiên; `list` hỗ trợ truy xuất và chèn lại đúng chỉ mục `vi_tri` khi hoàn tác lệnh hủy. | Chỉ dùng một ngăn xếp lịch sử vì sẽ mất thông tin các bước vừa hoàn tác nếu người dùng muốn thực hiện Làm lại (Redo). |
| Danh sách 5 xe vừa gọi (FR-06) | Hàng đợi hai đầu giới hạn kích thước `collections.deque(maxlen=5)` | `append` $O(1)$ | Tự động đẩy phần tử cũ nhất ở đầu ra khi thêm phần tử mới vượt quá 5 xe trong $O(1)$ mà không cần tự cắt mảng. | `list` thông thường vì phải kiểm tra độ dài và gọi `pop(0)` thủ công tốn $O(n)$ mỗi khi đầy. |
| Tính tiền theo bậc (FR-08) | Danh sách tuple bậc giá (`BANG_GIA`) kết hợp đệ quy | Đệ quy trên $k$ bậc giá: $O(k)$ ($k$ là số bậc, thường rất nhỏ) | Cấu trúc dữ liệu bậc thang tự nhiên chia bài toán thành phần kWh của bậc hiện tại cộng với chi phí phần kWh còn lại ở các bậc kế tiếp. | Lồng nhiều câu lệnh `if/elif` cứng nhắc theo từng mốc kWh vì khó mở rộng khi bảng giá thay đổi số bậc. |
## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
| `LinkedQueue.enqueue` | $O(1)$ | Chỉ tạo một `Node` mới, nối trực tiếp vào sau `self.tail` và cập nhật `self.tail` mà không cần duyệt danh sách. |
| `LinkedQueue.dequeue` | $O(1)$ | Lấy giá trị tại `self.head` và dời `self.head` sang `self.head.next` bằng các phép gán con trỏ cố định. |
| `LinkedQueue.roi_hang` | $O(n)$ | Trường hợp xấu nhất phải duyệt tuần tự từ `head` đến cuối danh sách qua tất cả $n$ node để tìm biển số cần xóa (hoặc không tìm thấy). |
| `LichSac.huy_lich` | $O(n)$ | Phải duyệt danh sách `ds_lich` để tìm biển số và dịch chuyển các phần tử phía sau khi xóa phần tử ở đầu hoặc giữa danh sách. |
| `LichSac.hoan_tac` (thao tác huỷ) | $O(n)$ | Thao tác `pop` trên ngăn xếp tốn $O(1)$, nhưng việc chèn lại biển số vào đúng vị trí cũ trong `ds_lich` (`insert`) phải dời tối đa $n$ phần tử. |
| `TramSac.xe_den` | $O(n)$ | Chuẩn hóa chuỗi và thêm vào cuối hàng đợi chỉ tốn $O(1)$, nhưng bước kiểm tra biển số đã tồn tại trong hai hàng chờ (`to_list()`) phải duyệt qua toàn bộ $n$ xe đang chờ. |
| `TramSac.goi_xe` | $O(1)$ | Chỉ kiểm tra điều kiện đếm, gọi `dequeue()` từ một trong hai hàng đợi và `append()` vào `deque(maxlen=5)`, tất cả đều thực hiện trong thời gian hằng số. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
2000 | 2.7 | 1.7 | 0.5
4000 | 3.2 | 5.8 | 1.3
8000 | 13.2 | 10.0 | 4.3

```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi $n$ tăng gấp đôi (đặc biệt rõ ở mốc $4000 \rightarrow 8000$), thời gian của list.pop(0) tăng khoảng 4,1 lần (từ 3,2 ms lên 13,2 ms), trong khi LinkedQueue tăng trung bình khoảng 2,4 lần (từ 1,7 ms $\rightarrow$ 5,8 ms $\rightarrow$ 10,0 ms) và deque tăng khoảng 2,9 lần (từ 0,5 ms $\rightarrow$ 1,3 ms $\rightarrow$ 4,3 ms). Nguyên nhân là do list.pop(0) có độ phức tạp $O(n)$ cho mỗi lần gọi (tổng $O(n^2)$) vì phải dịch chuyển toàn bộ phần tử phía sau sang trái, còn LinkedQueue.dequeue() và deque.popleft() đều đạt $O(1)$ cho mỗi lần lấy ở đầu (tổng $O(n)$). Do kích thước mẫu nhỏ nên số đo thực tế còn chịu ảnh hưởng nhẹ từ dao động CPU hệ thống và chi phí khởi tạo đối tượng trong Python, nhưng về mặt thuật toán hai cấu trúc hàng đợi vẫn vượt trội hoàn toàn khi dữ liệu mở rộng. Kết luận: hệ thống VoltGo nên sử dụng LinkedQueue (hoặc collections.deque) thay cho list để quản lý các hàng chờ trạm sạc.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng| $O(n)$| Duyệt một vòng qua danh sách phiên sạc để cộng dồn kwh, trả về 0 khi danh sách rỗng và không làm thay đổi dữ liệu gốc.|
| ai_bo_phien_xong | Sai| $O(n^2)$| Vừa sửa đổi trực tiếp ds_phien bằng .remove() (vi phạm yêu cầu giữ nguyên danh sách đầu vào), vừa gây lệch chỉ số vòng lặp làm bỏ sót phần tử khi có hai phiên "xong" đứng cạnh nhau.|
| ai_dem_luot | Đúng| $O(n^2)$| Trả về đúng danh sách (bien_so, so_luot) theo thứ tự xuất hiện đầu tiên, nhưng tạo list comprehension và gọi .count() bên trong vòng lặp làm chi phí tăng thành $O(n^2)$.|
