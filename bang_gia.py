"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    text = text.strip()
    try:
        price = int(text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    key = name.strip().lower()
    for i, item in enumerate(items):
        if item[0].strip().lower() == key:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()
    if not name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, name) >= 0:
        raise ValueError("Mặt hàng đã có: %s" % name)
    price = check_price(price_text)
    items.append([name, price])
    return name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    idx = find_index(items, name)
    if idx < 0:
        raise ValueError("Không có mặt hàng %s" % name.strip())
    old_price = items[idx][1]
    new_price = check_price(price_text)
    items[idx][1] = new_price
    return (items[idx][0], old_price, new_price)


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    rows = [item[:] for item in items]  # bản chép từng cặp, không sửa bảng gốc
    n = len(rows)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if rows[j][1] < rows[min_idx][1] or (
                rows[j][1] == rows[min_idx][1] and rows[j][0] < rows[min_idx][0]
            ):
                min_idx = j
        rows[i], rows[min_idx] = rows[min_idx], rows[i]
    return rows


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    n = len(items)
    try:
        k = int(k_text.strip())
    except ValueError:
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % n)
    if k < 1 or k > n:
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % n)
    sorted_rows = sort_by_price(items)
    return [row[:] for row in sorted_rows[:k]]
