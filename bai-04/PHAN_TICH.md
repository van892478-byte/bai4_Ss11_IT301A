# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bài đang đọc | Không có | `Đang đọc: <mã>` (mặc định ban đầu `A100`) | Luôn giữ đúng bài hiện tại sau mọi thao tác |
| 2. Mở bài | `mã bài` (`str`, chuẩn hóa viết hoa, bỏ khoảng trắng) | `Đang đọc: <mã>` (đẩy bài cũ vào `back`, xóa sạch `forward`) | Bẫy 1: mở bài mới sau khi quay lại xóa sạch `forward`. Bẫy 2: đủ 5 bài trong `back` thì bài cũ nhất tự rơi ra, `current` luôn giữ. Bẫy 5: sai dạng $\rightarrow$ `Lỗi: Mã bài phải có dạng A và 3 chữ số`; trùng bài đang đọc $\rightarrow$ `Lỗi: Bạn đang đọc bài <mã>` |
| 3. Quay lại | Không có | `Đang đọc: <mã>` (đẩy `current` vào `forward`, lấy bài mới nhất ở cuối `back`) | Bẫy 3: lấy bài gần nhất trước. Bẫy 5: `back` rỗng $\rightarrow$ `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | Không có | `Đang đọc: <mã>` (đẩy `current` vào `back`, lấy đỉnh `forward`) | Bẫy 3: lấy bài vừa rời đi bằng Quay lại trước. Bẫy 5: `forward` rỗng $\rightarrow$ `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | Menu phụ `1` hoặc `2` (`str`) | Danh sách mã cách nhau bằng `, ` (bài sẽ tới trước đứng trước); rỗng in `(trống)` | Bẫy 4: không làm đổi `back`, `forward`. Bẫy 5: menu phụ sai $\rightarrow$ `Lựa chọn không hợp lệ.` |
| 6. Thoát / menu sai | Lựa chọn menu `1..6` (`str`) | `6`: `Cảm ơn bạn đã đọc VnExpress!` và dừng | Bẫy 5: ngoài `1..6` $\rightarrow$ `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
1. Khởi tạo reader = Reader() (current = "A100", back = deque(maxlen=5), forward = []).
2. Lặp vô hạn:
   a. In menu chính (show_menu) và đọc lựa chọn (1-6).
   b. Chọn 1: in "Đang đọc: <reader.current>".
   c. Chọn 2: đọc mã bài -> gọi visit(reader, ma) trong try/except -> in "Đang đọc: <mã>" hoặc "Lỗi: ...".
   d. Chọn 3: gọi go_back(reader) trong try/except -> in "Đang đọc: <mã>" hoặc "Lỗi: ...".
   e. Chọn 4: gọi go_forward(reader) trong try/except -> in "Đang đọc: <mã>" hoặc "Lỗi: ...".
   f. Chọn 5: in menu phụ; chọn 1 -> history(reader, "back"); chọn 2 -> history(reader, "forward"); khác -> báo không hợp lệ.
   g. Chọn 6: in "Cảm ơn bạn đã đọc VnExpress!" và thoát vòng lặp.
   h. Khác: báo lựa chọn không hợp lệ (1 đến 6).
```

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo `Reader()` | `A100` | `[]` | `[]` |
| Chọn `3` (Quay lại - lỗi) | `A100` | `[]` | `[]` |
| Chọn `2`, nhập `a201` | `A201` | `['A100']` | `[]` |
| Chọn `2`, nhập `A202` | `A202` | `['A100', 'A201']` | `[]` |
| Chọn `2`, nhập `A202` (lỗi trùng) | `A202` | `['A100', 'A201']` | `[]` |

## 4. deque(maxlen) và Big-O

- **Vì sao xóa phần tử đầu `list` (`pop(0)`) mỗi lần đầy là chậm và dễ sai:**
  - Về tốc độ: `list.pop(0)` phải dịch toàn bộ các phần tử phía sau sang trái 1 ô nên tốn $O(n)$ (với `MAX_BACK = 5` thì ít, nhưng nếu tăng giới hạn lịch sử lên lớn sẽ rất chậm).
  - Về logic: khi tự cắt `list` bằng tay (ví dụ xóa sai đầu hoặc cắt nhầm vị trí trước/sau khi thêm), rất dễ xóa nhầm bài vừa đọc thay vì bài cũ nhất.
- **`deque(maxlen=5)` làm gì khi `append` lúc đã đủ:**
  - Khi `len(back) == 5`, gọi `back.append(x)` sẽ **tự động đẩy phần tử ở đầu bên trái** (tức bài cũ nhất) ra ngoài và thêm `x` vào đầu bên phải trong **$O(1)$**, luôn giữ đúng 5 bài quay lại gần nhất; `current` vẫn giữ riêng nên bài đang đọc không bao giờ bị mất.
- **Big-O các thao tác** (với $k = \text{len}(\text{back}) \le 5$, $m = \text{len}(\text{forward})$):
  - `visit(reader, text)`: $O(1)$ cho `back.append` (khi `maxlen=5`), `forward.clear()` tốn $O(m)$ để giải phóng danh sách tiến tới cũ.
  - `go_back(reader)`: $O(1)$ (`forward.append` và `back.pop`).
  - `go_forward(reader)`: $O(1)$ (`back.append` và `forward.pop`).
  - `history(reader, which)`: $O(k)$ với `"back"` (tối đa 5 phần tử, tức $O(1)$ hằng số) và $O(m)$ với `"forward"` để tạo `list` đảo ngược mà không làm đổi dữ liệu gốc.
