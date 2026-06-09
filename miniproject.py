def hien_thi_don_hang(orders):
    """Hiển thị danh sách đơn hàng dạng bảng căn lề."""
    if not orders:
        print("Hệ thông hiện chưa có đơn hàng nào!")
        return

    print(f"\n{'— DANH SÁCH ĐƠN HÀNG ĐẠI LÝ —':^65}")
    print(f"{'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<20} | {'GIÁ TRỊ (VND)':>13} | {'TRẠNG THÁI'}")
    print("-" * 65)
    for order in orders:
        print(f"{order['id']:<10} | {order['name']:<20} | {order['price']:>13,} | {order['status']}")
    print("-" * 65)


def them_don_hang(orders):
    """Thu thập, validate và thêm đơn hàng mới vào danh sách."""
    print("\n— TẠO MỚI ĐƠN HÀNG —")

    # Nhập mã đơn hàng
    while True:
        ma = input("Nhập mã đơn hàng: ").strip()
        if ma:
            break
        print("Mã đơn hàng không được để trống. Vui lòng nhập lại.")

    # Kiểm tra trùng mã
    for order in orders:
        if order['id'].upper() == ma.upper():
            print(f"[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return

    # Nhập tên đại lý
    while True:
        ten = input("Nhập tên đại lý: ").strip()
        if ten:
            break
        print("Tên đại lý không được để trống. Vui lòng nhập lại.")

    # Nhập giá trị đơn hàng
    while True:
        try:
            gia_tri = int(input("Nhập giá trị đơn hàng (VND): ").strip())
            if gia_tri > 0:
                break
            print("Giá trị đơn hàng phải lớn hơn 0. Vui lòng nhập lại.")
        except ValueError:
            print("Giá trị đơn hàng phải là số nguyên. Vui lòng nhập lại.")

    orders.append({'id': ma, 'name': ten, 'price': gia_tri, 'status': 'Unpaid'})
    print(f"[Thành công]: Đơn hàng {ma} đã được tạo thành công!")


def cap_nhat_trang_thai(orders):
    """Tìm kiếm đơn hàng theo mã và cập nhật trạng thái thanh toán."""
    print("\n— CẬP NHẬT TRẠNG THÁI THANH TOÁN —")

    ma = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in orders:
        if order['id'].upper() == ma.upper():
            print(f"Tìm thấy đơn hàng của: {order['name']} (Giá trị: {order['price']:,})")
            if order['status'] == 'Unpaid':
                order['status'] = 'Paid'
                print(f"[Thành công]: Đơn hàng {ma} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
            else:
                print(f"[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
            return

    print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã [{ma}]! (ERR-03)")


def tinh_doanh_thu(orders):
    """Tính tổng doanh thu và chiết khấu. Trả về tuple (tong, phan_tram, tien_chiet_khau)."""
    tong = sum(o['price'] for o in orders if o['status'] == 'Paid')
    phan_tram = 5 if tong >= 100_000_000 else 0
    tien_chiet_khau = int(tong * phan_tram / 100)
    return (tong, phan_tram, tien_chiet_khau)


def hien_thi_menu():
    """In ra giao diện menu chính."""
    print("\n" + "=" * 45)
    print(f"{'QUẢN LÝ ĐƠN HÀNG - AGENT ORDER':^45}")
    print("=" * 45)
    print("  1. Xem danh sách đơn hàng hiện có")
    print("  2. Tạo mới đơn hàng đại lý")
    print("  3. Cập nhật trạng thái thanh toán")
    print("  4. Tính tổng doanh thu & Chiết khấu")
    print("  5. Thoát chương trình")
    print("=" * 45)


def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu',  'price': 15000000, 'status': 'Unpaid'}
    ]

    while True:
        hien_thi_menu()
        try:
            lua_chon = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("Vui lòng nhập số từ 1 đến 5!")
            continue

        if lua_chon == 1:
            hien_thi_don_hang(orders)
        elif lua_chon == 2:
            them_don_hang(orders)
        elif lua_chon == 3:
            cap_nhat_trang_thai(orders)
        elif lua_chon == 4:
            print("\n— BÁO CÁO TÀI CHÍNH DOANH NGHIỆP —")
            tong, phan_tram, tien_chiet_khau = tinh_doanh_thu(orders)
            print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {tong:,} VND")
            print(f"+ Tỷ lệ chiết khấu áp dụng: {phan_tram}%")
            print(f"+ Số tiền chiết khấu đại lý nhận lại: {tien_chiet_khau:,} VND")
        elif lua_chon == 5:
            print("Cảm ơn bạn đã sử dụng phần mềm!")
            print("[Chương trình kết thúc]")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")


main()