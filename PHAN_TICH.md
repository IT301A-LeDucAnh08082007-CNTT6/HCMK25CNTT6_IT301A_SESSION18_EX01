
# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------- | ----------------------- | ---------------------------- | --------------------------- |
| 1. Xem bảng giá | Danh sách `[tên, giá]` | Các dòng `"<stt>. <tên> - <giá> đ/kg"` tăng dần theo giá, cùng giá thì theo tên | (không có) |
| 2. Thêm mặt hàng | `name` (chuỗi), `price_text` (chuỗi) | `"Đã thêm <tên>"`, mặt hàng được thêm vào cuối bảng gốc | `Lỗi: Tên mặt hàng không được để trống`<br>`Lỗi: Mặt hàng đã có: <tên>`<br>`Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 3. Đổi giá | `name` (chuỗi), `price_text` (chuỗi) | `"Đã đổi giá <tên>: <giá cũ> -> <giá mới>"` | `Lỗi: Không có mặt hàng <tên>`<br>`Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 4. Xem k món rẻ nhất | `k_text` (chuỗi) | Bảng k món rẻ nhất theo thứ tự tăng dần | `Lỗi: Số mặt hàng phải từ 1 đến <n>` |
| 5. Thoát | — | `"Đang có <n> mặt hàng. Tạm biệt!"` rồi kết thúc | (không có) |
| Menu chính sai | lựa chọn không phải 1-5 | Menu được in lại | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Lưu ý tên mặt hàng không phân biệt hoa thường và bỏ khoảng trắng hai đầu, nên `hành lá` trùng `Hành lá`, `Cà chua` trùng `cà chua`. Giá hợp lệ là số nguyên từ 1000 đến 500000; thập phân, âm, chữ, rỗng, ngoài khoảng đều báo lỗi và không đổi bảng.

## 2. Luồng chương trình

```
items = make_items()                     # 5 mặt hàng mẫu, thứ tự nhập hàng
lặp vô hạn:
    in menu chính
    choice = đọc lựa chọn (1-5)
    nếu choice == "1":
        rows = sort_by_price(items)      #Selection sort trên bản chép
        in từng dòng rows
    nếu choice == "2":
        name = đọc "Tên mặt hàng: "
        price_text = đọc "Giá (đồng/kg): "
        try:
            add_item(items, name, price_text)   # kiểm tra trống, trùng, giá hợp lệ
            in "Đã thêm <tên>"
        ngoại lệ ValueError:
            in "Lỗi: <thông báo>"
    nếu choice == "3":
        name = đọc "Tên mặt hàng: "
        price_text = đọc "Giá mới (đồng/kg): "
        try:
            (tên, giá cũ, giá mới) = update_price(items, name, price_text)
            in "Đã đổi giá <tên>: <giá cũ> -> <giá mới>"
        ngoại lệ ValueError:
            in "Lỗi: <thông báo>"
    nếu choice == "4":
        k_text = đọc "Số món rẻ nhất muốn xem (1-n): "
        try:
            rows = cheapest(items, k_text)     # kiểm tra k từ 1 đến n, lấy k đầu của bảng đã xếp
            in từng dòng rows
        ngoại lệ ValueError:
            in "Lỗi: <thông báo>"
    nếu choice == "5":
        in "Đang có <n> mặt hàng. Tạm biệt!"
        thoát vòng lặp
    khác:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

Hàm nghiệp vụ (`check_price`, `find_index`, `add_item`, `update_price`, `sort_by_price`, `cheapest`) không gọi `input()`/`print()`, chỉ xử lý dữ liệu và ném `ValueError` khi cần. Các thông báo in ở `main()`.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Giải thuật (từng bước)

`sorted_rows = bản chép sâu của items (mỗi cặp [tên, giá] được chép riêng)`
```
n = độ dài sorted_rows
lặp i từ 0 đến n-2:
    min_idx = i
    lặp j từ i+1 đến n-1:
        nếu sorted_rows[j].giá < sorted_rows[min_idx].giá
           hoặc (giá bằng nhau và sorted_rows[j].tên < sorted_rows[min_idx].tên):
            min_idx = j
    hoán đổi sorted_rows[i] và sorted_rows[min_idx]
trả về sorted_rows
```

### Lưu đồ (mô tả văn bản)

```
Bắt đầu
  │
  ▼
Tạo bản chép sâu sorted_rows từ items
  │
  ▼
i = 0
  │
  ├─ i < n-1? ──否──► Trả về sorted_rows (kết thúc)
  │  Có
  ▼
min_idx = i; j = i+1
  │
  ├─ j < n? ──否──┐
  │  Có           │
  ▼               │
so sánh (sorted_rows[j], sorted_rows[min_idx]) │
  │                                           │
  ├─ j nhỏ hơn hơn? ──否──► j = j+1, quay lại │
  │  Có                                          │
  ▼                                              │
min_idx = j                                       │
  │                                               │
  └────────────────── j = j+1, quay lại kiểm tra  │
                                                  │
min_idx đã確定 → hoán đổi sorted_rows[i], sorted_rows[min_idx]
  │
  ▼
i = i + 1, quay lại kiểm tra i < n-1
```

### Chạy tay trên 5 mặt hàng mẫu

`make_items()` ban đầu (thứ tự nhập, bảng gốc):
`[["Cải ngọt",18000], ["Cà chua",25000], ["Hành lá",8000], ["Khoai tây",32000], ["Cà rốt",22000]]`

Sắp xếp theo (giá tăng dần, cùng giá thì theo tên):

| Bước i | Mặt hàng chọn làm min (min_idx) | List sau mỗi lượt hoán đổi |
|--------|--------------------------------|----------------------------|
| Ban đầu | — | `[Cải ngọt 18000, Cà chua 25000, Hành lá 8000, Khoai tây 32000, Cà rốt 22000]` |
| i = 0 | Hành lá (8000), tại index 2 | `[Hành lá 8000, Cà chua 25000, Cải ngọt 18000, Khoai tây 32000, Cà rốt 22000]` |
| i = 1 | Cải ngọt (18000), tại index 2 | `[Hành lá 8000, Cải ngọt 18000, Cà chua 25000, Khoai tây 32000, Cà rốt 22000]` |
| i = 2 | Cà rốt (22000), tại index 4 | `[Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Khoai tây 32000, Cà chua 25000]` |
| i = 3 | Cà chua (25000), tại index 4 | `[Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Cà chua 25000, Khoai tây 32000]` |
| i = 4 | (chỉ còn 1 phần tử) | hoàn thành |

Kết quả cuối: `Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Cà chua 25000, Khoai tây 32000`. Bảng gốc `items` không đổi (vẫn theo thứ tự nhập).

## 4. Số phép so sánh

Với n mặt hàng, Selection sort thực hiện:

- Lượt i=0 so sánh n-1 lần
- Lượt i=1 so sánh n-2 lần
- …
- Lượt i=n-2 so sánh 1 lần

Tổng: `(n-1) + (n-2) + ... + 1 = n(n-1)/2` phép so sánh.

Với 5 mặt hàng: `5×4/2 = 10` phép so sánh. Với 2.000 mặt hàng: `2.000×1.999/2 = 1.999.000` phép so sánh, chạy trong ít giây (đáp ứng bẫy 5: dưới 3 giây, không dùng `sort()`/`sorted()`).

**Vì sao Selection sort tốn như nhau dù bảng đã gần xếp xong:** Vì thuật toán không có cờ dừng sớm; ở mỗi lượt i nó vẫn quét toàn bộ phần chưa xếp (từ i đến n-1) để tìm phần tử nhỏ nhất, dù phần đó đã có thứ tự. Do đó số phép so sánh chỉ phụ thuộc vào n, không phụ thuộc vào trạng thái ban đầu của bảng.

## 5. Chép từng cặp

`items` là list các tham chiếu đến các cặp con `[tên, giá]`. Nếu chỉ chép danh sách ngoài (`items[:]` hay `list(items)`), bản chép và gốc **chia sẻ cùng các đối tượng cặp con**. Sau khi lấy bảng xếp rồi, hàm `update_price` thay đổi giá bằng cách gán `items[idx][1] = new_price` — điều này tác động trực tiếp vào đối tượng cặp con, và bảng đã xếp (nếu dùng shallow copy) cũng bị thay đổi theo, sai yêu cầu "không sửa bảng gốc" và sai kết quả xem bảng sau này.

Do đó `sort_by_price` phải chép từng cáp: `rows = [item[:] for item in items]`, tạo ra các cặp con mới, độc lập. Sau này đổi giá trên bảng gốc không ảnh hưởng bảng đã xếp.
