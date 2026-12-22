"""Chương trình menu dòng lệnh bảng giá Bách Hóa Xanh. Chạy: python main.py"""
from bang_gia import make_items, add_item, update_price, sort_by_price, cheapest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm mặt hàng")
    print("3. Đổi giá")
    print("4. Xem k món rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. Hành lá - 8000 đ/kg"."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ/kg" % (k, name, price))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_items()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            # Chức năng 1: xem bảng giá tăng dần (trên bản chép, không sửa bảng gốc)
            rows = sort_by_price(items)
            show_rows(rows)
        elif choice == "2":
            # Chức năng 2: thêm mặt hàng mới
            try:
                name = input("Tên mặt hàng: ")
                price_text = input("Giá (đồng/kg): ")
                added = add_item(items, name, price_text)
                print("Đã thêm %s" % added)
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "3":
            # Chức năng 3: đổi giá mặt hàng đã có
            try:
                name = input("Tên mặt hàng: ")
                price_text = input("Giá mới (đồng/kg): ")
                old_name, old_price, new_price = update_price(items, name, price_text)
                print("Đã đổi giá %s: %d -> %d" % (old_name, old_price, new_price))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "4":
            # Chức năng 4: xem k món rẻ nhất
            try:
                k_text = input("Số món rẻ nhất muốn xem (1-%d): " % len(items))
                rows = cheapest(items, k_text)
                show_rows(rows)
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "5":
            # Chức năng 5: thoát
            print("Đang có %d mặt hàng. Tạm biệt!" % len(items))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
