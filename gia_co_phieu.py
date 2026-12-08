"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    # ĐÃ SỬA: kiểm tra chuỗi trước khi chuyển kiểu để không nhận số thập phân.
    price_text = text.strip()
    if not price_text.isdecimal():
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")

    price = int(price_text)
    if not 1000 <= price <= 10000000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")

    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    # ĐÃ SỬA: xác thực k và tránh tính trung bình khi danh sách rỗng.
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")

    recent_prices = prices[-k:]
    if not recent_prices:
        return [], None
    return recent_prices, sum(recent_prices) // len(recent_prices)


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    # ĐÃ SỬA: mỗi giá bán được so với giá thấp nhất của các phiên trước đó.
    if len(prices) < 2:
        return None

    lowest_price = prices[0]
    lowest_index = 0
    best = None

    for sell_index in range(1, len(prices)):
        profit = prices[sell_index] - lowest_price
        if profit > 0 and (best is None or profit > best[2]):
            best = (lowest_index + 1, sell_index + 1, profit)

        if prices[sell_index] < lowest_price:
            lowest_price = prices[sell_index]
            lowest_index = sell_index

    return best


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    # ĐÃ SỬA: báo thời gian trung bình mỗi lần gọi và kích thước riêng của list.
    results = []
    for size in sizes:
        prices = make_big_prices(size)
        elapsed_ms = timeit.timeit(lambda: best_trade(prices), number=number) * 1000 / number
        results.append((size, elapsed_ms, sys.getsizeof(prices)))
    return results
