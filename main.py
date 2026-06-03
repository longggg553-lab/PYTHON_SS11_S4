product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(
                        f"{index}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Tồn kho: {product['quantity']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Trạng thái: {status}"
                    )
        case "2":
            product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            quantity_buy = input("Nhập số lượng khách mua: ")
            if not quantity_buy.isdigit() or int(quantity_buy) <= 0:
                print("Số lượng mua không hợp lệ")
            else:
                quantity_buy = int(quantity_buy)
                found = False
                for product in product_list:
                    if product["product_id"] == product_id:
                        found = True
                        if quantity_buy > product["quantity"]:
                            print("Số lượng trong kho không đủ để bán")
                        else:
                            product["quantity"] -= quantity_buy
                            product["sold"] += quantity_buy

                            total = quantity_buy * product["price"]

                            print("Bán hàng thành công")
                            print(f"Khách cần thanh toán: {total}")
                        break
                if not found:
                    print("Không tìm thấy sản phẩm cần bán")
        case "3":
            product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            quantity_add = input("Nhập số lượng nhập thêm: ")
            if not quantity_add.isdigit() or int(quantity_add) <= 0:
                print("Số lượng nhập kho không hợp lệ")
            else:
                quantity_add = int(quantity_add)
                found = False
                for product in product_list:
                    if product["product_id"] == product_id:
                        product["quantity"] += quantity_add
                        found = True
                        print("Nhập kho thành công")
                        break
                if not found:
                    print("Không tìm thấy sản phẩm cần nhập kho")
        case "4":
            total_revenue = 0
            best_seller = ""
            max_sold = 0
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for index, product in enumerate(product_list, start=1):
                revenue = product["price"] * product["sold"]
                total_revenue += revenue
                print(
                    f"{index}. {product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                )
                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller = product["product_name"]
            if total_revenue == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print(f"\nTổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller}")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")