"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""


def count_overtakes_v1(arrivals):
    """Số cặp (i < j) mà chuyến i (xuất bến trước) đến nơi muộn hơn chuyến j; không sửa arrivals."""
    overtakes = 0
    for i in range(len(arrivals)):
        for j in range(i + 1, len(arrivals)):
            if arrivals[i] > arrivals[j]:
                overtakes += 1
    return overtakes



def count_overtakes_v2(arrivals):
    """Như count_overtakes_v1 nhưng làm theo cách khác; không sửa arrivals."""
    def sort_and_count(values):
        if len(values) <= 1:
            return values.copy(), 0
        mid = len(values) // 2
        left, left_overtakes = sort_and_count(values[:mid])
        right, right_overtakes = sort_and_count(values[mid:])
        merged = []
        i = 0
        j = 0
        split_overtakes = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                split_overtakes += len(left) - i
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, left_overtakes + right_overtakes + split_overtakes,
    _, overtakes = sort_and_count(arrivals)
    return overtakes


def overtake_report(arrivals):
    """Dòng báo cáo cho list giờ đến theo thứ tự xuất bến, dùng giải pháp đã chọn."""
    if not arrivals:
        return "Không có chuyến"
    overtakes = count_overtakes_v2(arrivals)
    if overtakes == 0:
        return "Không có cặp chuyến nào vượt nhau"
    total_pairs = len(arrivals) * (len(arrivals) - 1) // 2
    return f"Số cặp chuyến vượt nhau: {overtakes} trên {total_pairs} cặp"


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
