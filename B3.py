# Khởi tạo dữ liệu toàn cục
available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def menu():
    print("\n============= SKYBOOKING SYSTEM =============")
    print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
    print("1. Đặt vé máy bay")
    print("2. Hủy vé & Hoàn tiền")
    print("3. Xem tình trạng chuyến bay")
    print("4. Đóng hệ thống")
    print("=============================================")

def calculate_total_cost(quantity, ticket_class):
    """
    Tính toán chi phí cho vé máy bay.
    :param quantity: int, số lượng vé
    :param ticket_class: int, hạng vé (1: Economy, 2: Business)
    :return: float, tổng tiền sau phí dịch vụ
    """
    unit_price = BASE_PRICE if ticket_class == 1 else BASE_PRICE * 1.5
    subtotal = unit_price * quantity
    total_with_fee = subtotal * 1.05
    return total_with_fee

def process_booking(quantity, total_amount):
    """Xử lý cập nhật ghế và doanh thu khi đặt vé."""
    global available_seats, flight_revenue
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
    else:
        available_seats -= quantity
        flight_revenue += total_amount
        print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")

def process_refund(quantity):
    """Xử lý hoàn tiền và cập nhật số ghế."""
    global available_seats, flight_revenue
    # Kiểm tra ghost refund
    if (available_seats + quantity) > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
    else:
        refund_amount = quantity * (BASE_PRICE * 0.8)
        available_seats += quantity
        flight_revenue -= (quantity * BASE_PRICE) # Giả định doanh thu giảm theo giá gốc
        print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount:.1f} (80% giá cơ bản).")
        print(f"Ghế trống hiện tại: {available_seats}")

def display_flight_status():
    """
    In ra báo cáo tình trạng chuyến bay hiện tại.
    Hiển thị sức chứa, số ghế đã đặt, còn lại và doanh thu.
    """
    print(f"\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {50 - available_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        menu()
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case '1':
                while True:
                    try:
                        while True:
                            qty = int(input("Nhập số lượng vé: "))
                            if qty < 0:
                                print("Số lượng vé không hợp lệ!")
                            else:
                                break

                        while True:
                            flight_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                            if flight_class not in [1, 2]:
                                print("Hạng vé không hợp lệ!")
                            else:
                                break                    
                        
                        total = calculate_total_cost(qty, flight_class)
                        print(f"-> Xác nhận đặt chỗ:\nSố lượng: {qty} | Hạng: {'Business' if flight_class == 2 else 'Economy'}")
                        print(f"Tạm tính: ${total/1.05:.1f}\nPhí dịch vụ (5%): ${total*0.05:.1f}\nTổng thanh toán: ${total:.1f}")
                        process_booking(qty, total)
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ, vui lòng nhập lại.")
            
            case '2':
                while True:
                    try:
                        qty = int(input("Nhập số lượng vé muốn hủy: "))
                        if qty <= 0: 
                            print("Số lượng không hợp lệ!")
                        else:
                            process_refund(qty)
                            break
                    except ValueError:
                        print("Dữ liệu không hợp lệ.")
                    
            case '3':
                display_flight_status()
                
            case '4':
                print("Cảm ơn quý khách. Kết thúc phiên làm việc!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()