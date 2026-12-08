"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # ĐÃ SỬA: giữ menu hoạt động liên tục và xử lý riêng lỗi dữ liệu từng chức năng.
    prices = make_prices()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            return

        if choice == "1":
            try:
                price_text = input("Giá đóng cửa (đồng): ")
                session_number = add_price(prices, price_text)
                print(f"Đã thêm phiên {session_number}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Không nhận được dữ liệu.")
        elif choice == "2":
            try:
                k_text = input("Số phiên: ").strip()
                if not k_text.isdecimal() or int(k_text) <= 0:
                    raise ValueError("Số phiên phải là số nguyên dương")
                k = int(k_text)
                recent_prices, average = recent_average(prices, k)
                if average is None:
                    print("Không có dữ liệu.")
                else:
                    print(", ".join(money(price) for price in recent_prices))
                    print(f"Trung bình {len(recent_prices)} phiên: {money(average)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Số phiên phải là số nguyên dương")
        elif choice == "3":
            trade = best_trade(prices)
            if trade is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                buy_session, sell_session, profit = trade
                print(
                    f"Mua phiên {buy_session}, bán phiên {sell_session}: "
                    f"lãi {money(profit)} mỗi cổ phiếu."
                )
        elif choice == "4":
            rows = benchmark(SIZES)
            print("n | best_trade (ms) | getsizeof list giá (byte)")
            previous_ms = None
            for size, elapsed_ms, list_size in rows:
                timing = f"{elapsed_ms:.2f}"
                if previous_ms is not None:
                    timing += f" (x{elapsed_ms / previous_ms:.1f})"
                print(f"{size} | {timing} | {list_size}")
                previous_ms = elapsed_ms
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
