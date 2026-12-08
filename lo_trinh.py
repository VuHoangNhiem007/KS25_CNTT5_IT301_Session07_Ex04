
"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Kiểm tra tên điểm dừng."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos, trả về số điểm phải dịch."""

    # Kiểm tra vị trí
    if pos < 1 or pos > len(route) + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {len(route) + 1}")

    # Kiểm tra tên
    name = check_name(name)

    # Thêm một ô trống vào cuối
    route.append("")

    count = 0

    # Dịch các điểm từ cuối về vị trí cần chèn
    for i in range(len(route) - 1, pos - 1, -1):
        route[i] = route[i - 1]
        count += 1

    # Đưa tên vào vị trí cần chèn
    route[pos - 1] = name

    return count


def remove_stop(route, pos):
    """Xóa điểm dừng và trả về tên điểm đã xóa, số điểm phải dịch."""

    # Kiểm tra vị trí
    if pos < 1 or pos > len(route):
        raise ValueError(f"Vị trí phải từ 1 đến {len(route)}")

    # Lấy tên điểm cần xóa
    name = route[pos - 1]
    count = 0

    # Dịch các điểm phía sau sang trái
    for i in range(pos - 1, len(route) - 1):
        route[i] = route[i + 1]
        count += 1

    # Bỏ ô cuối cùng
    route.pop()

    return name, count


def reverse_range(route, i, j):
    """Đảo đoạn từ i đến j bằng hai chỉ số."""

    count = 0

    while i < j:
        route[i], route[j] = route[j], route[i]

        i += 1
        j -= 1
        count += 1

    return count


def reverse_route(route):
    """Đảo ngược toàn bộ lộ trình."""

    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình bằng ba lần đảo đoạn."""

    # Kiểm tra vị trí
    if k < 1 or k > len(route):
        raise ValueError(f"Vị trí phải từ 1 đến {len(route)}")

    # Ba lần đảo đoạn
    count = 0

    count += reverse_range(route, 0, k - 2)
    count += reverse_range(route, k - 1, len(route) - 1)
    count += reverse_range(route, 0, len(route) - 1)

    return count
