def display_orders(orders):
    print("\n--- DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ---")

    if len(orders) == 0:
        print("[Lỗi]: Hệ thống hiện chưa có đơn hàng nào!")
        return

    print(f"{'MÃ ĐH':<10}{'TÊN ĐẠI LÝ':<30}{'GIÁ TRỊ (VND)':<20}{'TRẠNG THÁI'}")

    for order in orders:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<30}"
            f"{order['price']:<20,}"
            f"{order['status']}"
        )


def add_order(orders):
    print("\n--- TẠO MỚI ĐƠN HÀNG ---")

    order_id = input("Nhập mã đơn hàng: ").strip().upper()

    for order in orders:
        if order["id"] == order_id:
            print(f"[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return

    name = input("Nhập tên đại lý: ").strip()

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng (VND): "))
            if price <= 0:
                print("Giá trị đơn hàng phải lớn hơn 0!")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    orders.append({
        "id": order_id,
        "name": name,
        "price": price,
        "status": "Unpaid"
    })

    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")


def update_payment_status(orders):
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()

    for order in orders:
        if order["id"] == order_id:

            if order["status"] == "Paid":
                print(f"[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
                return

            order["status"] = "Paid"
            print(
                f"[Thành công]: Đơn hàng {order_id} đã được cập nhật sang trạng thái Paid!"
            )
            return

    print(f"[Lỗi]: Không tìm thấy mã đơn hàng trong hệ thống! (ERR-03)")


def calculate_revenue(orders):
    total_revenue = 0

    for order in orders:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    if total_revenue >= 100_000_000:
        discount_percent = 5
        discount_amount = total_revenue * 5 / 100
    else:
        discount_percent = 0
        discount_amount = 0

    return total_revenue, discount_percent, discount_amount


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        }
    ]

    while True:
        print("\n============= QUẢN LÝ ĐƠN HÀNG =============")
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        print("============================================")

        try:
            choice = int(input("Mời chọn chức năng (1-5): "))

            match choice:
                case 1:
                    display_orders(orders)

                case 2:
                    add_order(orders)

                case 3:
                    update_payment_status(orders)

                case 4:
                    total_revenue, discount_percent, discount_amount = calculate_revenue(orders)

                    print("\n--- BÁO CÁO TỔNG DOANH THU ---")
                    print(f"Tổng doanh thu thực tế: {total_revenue:,.0f} VND")
                    print(f"Tỷ lệ chiết khấu áp dụng: {discount_percent}%")
                    print(f"Tiền chiết khấu nhận được: {discount_amount:,.0f} VND")

                case 5:
                    print("\nCảm ơn đã sử dụng hệ thống!")
                    print("Chương trình kết thúc!")
                    break

                case _:
                    print("Vui lòng chọn từ 1 đến 5!")

        except ValueError:
            print("Lỗi: Vui lòng nhập đúng số từ 1 đến 5!")


main()