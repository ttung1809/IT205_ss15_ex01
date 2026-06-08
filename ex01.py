inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """Cộng thêm số lượng sản phẩm vào kho."""
    global inventory_stock

    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def calculate_final_price(quantity, price):
    """
    Tính tổng tiền cuối cùng của đơn hàng.
    quantity: số lượng sản phẩm
    price: đơn giá sản phẩm
    return: tổng tiền sau giảm giá và VAT
    """
    subtotal = quantity * price
    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.1

    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Giảm giá (10%): ${discount:.1f}")
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")

    return final_total


def process_sale(quantity, price):
    """Kiểm tra kho, xử lý bán hàng, trừ kho và cộng doanh thu."""
    global inventory_stock, total_revenue

    if quantity <= 0 or price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return

    final_total = calculate_final_price(quantity, price)

    inventory_stock -= quantity
    total_revenue += final_total

    print("Đã bán thành công!")


def print_report():
    """
    In báo cáo kinh doanh hiện tại.
    Bao gồm tồn kho còn lại và tổng doanh thu.
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")


def main():
    while True:
        print(" TECHSTORE MANAGEMENT SYSTEM ".center(50, "="))
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=" * 50)

        try:
            choice = int(input("Chọn chức năng (1-4): "))
        except ValueError:
            print("Vui lòng nhập số.")
            continue

        if choice == 1:
            print("--- NHẬP HÀNG ---")
            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                add_stock(amount)
            except ValueError:
                print("Vui lòng nhập số.")

        elif choice == 2:
            print("--- BÁN HÀNG ---")
            try:
                quantity = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))
                process_sale(quantity, price)
            except ValueError:
                print("Vui lòng nhập số.")

        elif choice == 3:
            print_report()

        elif choice == 4:
            print("Đã thoát chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()