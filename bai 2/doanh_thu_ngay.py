def build_prefix(revenue):
    # Mảng cộng dồn dài len(revenue) + 1: prefix[0] = 0, prefix[k] = tổng doanh thu k ngày đầu.
    prefix = [0]
    for amount in revenue:
        prefix.append(prefix[-1] + amount)
    return prefix


def period_total(prefix, first_day, last_day):
    # Ngày d ở vị trí d - 1; đoạn [first_day - 1:last_day] gồm cả hai đầu.
    return prefix[last_day] - prefix[first_day - 1]


def answer_all(revenue, queries):
    # Dựng mảng cộng dồn một lần, rồi trả lời mỗi khoảng bằng một phép trừ.
    prefix = build_prefix(revenue)
    lines = []
    for first_day, last_day in queries:
        lines.append(f"Ngày {first_day} đến {last_day}: {period_total(prefix, first_day, last_day)} triệu đồng")
    return lines


if __name__ == "__main__":
    revenue = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63]
    for line in answer_all(revenue, [(1, 10), (3, 5), (7, 7), (1, 1), (10, 10)]):
        print(line)
