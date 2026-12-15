# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Gemini | *(https://share.gemini.google/ETQWZdX96jZH)* | Hoàn thiện `TramSac` (điều phối 2 hàng chờ), hàm đệ quy `tien_sac`, đo thời gian `do_goi_het` và rà soát `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | `[{"bien_so": "51K-123.45", "kwh": 32, "trang_thai": "xong"}, {"bien_so": "29A-111.22", "kwh": 18, "trang_thai": "dang_sac"}]` $\rightarrow$ `50`; `[]` $\rightarrow$ `0` | Duyệt một vòng qua danh sách trong thời gian $O(n)$, không làm thay đổi dữ liệu gốc, trả về `0` khi rỗng nên đáp ứng đúng yêu cầu. |
| `ai_bo_phien_xong` | Sửa | `ds = [{"bien_so": "A", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "B", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "C", "kwh": 15, "trang_thai": "dang_sac"}]` | Mắc 2 lỗi: (1) Gọi `ds_phien.remove(phien)` làm thay đổi trực tiếp list gốc truyền vào; (2) Vừa duyệt `for` vừa xóa làm lệch chỉ số, khiến phần tử `"B"` (đứng ngay sau `"A"`) bị bỏ sót không xóa hết, đồng thời tốn thời gian $O(n^2)$. Cần sửa bằng cách tạo list mới `ket_qua` và duyệt một vòng $O(n)$. |
| `ai_dem_luot` | Sửa *(hoặc giữ nếu không ép hiệu năng)* | `["51K-123.45", "29A-111.22", "51K-123.45"]` $\rightarrow$ `[("51K-123.45", 2), ("29A-111.22", 1)]` | Đầu ra đúng thứ tự xuất hiện đầu tiên nhưng độ phức tạp $O(n^2)$ do tạo list comprehension `[cap[0] ...]` và gọi `ds_bien_so.count(bs)` bên trong vòng lặp `for`. Nếu dữ liệu lớn nên sửa dùng `dict` để đạt $O(n)$. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

* **Đoạn mã AI gợi ý (ở lần mô phỏng `TramSac.xe_den` theo phong cách cá nhân):**
  Khi kiểm tra chuỗi `pin_text` là số nguyên, AI dùng `if not tmp.isdigit():` thay vì kiểm tra đầy đủ dấu âm/dương (`+`/`-`).
* **Lỗi / điểm chưa đủ:**
  Phương thức `.isdigit()` trong Python trả về `False` với chuỗi số âm như `"-5"` hoặc chuỗi có dấu cộng như `"+20"`. Dù kết quả cuối cùng của `"-5"` vẫn rơi vào nhánh `raise ValueError("Pin phải là số nguyên từ 0 đến 100")`, nhưng với đầu vào hợp lệ có dấu cộng như `"+20"` hoặc `"+0"` thì bị báo lỗi sai thay vì nhận giá trị `20` hoặc `0`.
* **Dữ liệu thử làm lộ lỗi:**
  `tram.xe_den("51K-123.45", "+20")` và `tram.xe_den("51K-123.45", "-5")`.
* **Cách sửa:**
  Dùng khối `try ... except ValueError:` với `pin = int(pin_text)` (kèm chặn `isinstance(pin_text, bool)` và kiểu `float`), sau đó kiểm tra khoảng giá trị `if pin < 0 or pin > 100:` để xử lý chuẩn xác mọi chuỗi số nguyên có dấu lẫn không dấu.
