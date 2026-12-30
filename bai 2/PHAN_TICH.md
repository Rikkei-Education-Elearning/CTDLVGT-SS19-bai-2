# Phân tích bài 2: Doanh thu theo khoảng ngày

## Chỉ số của mảng cộng dồn

Với doanh thu `[42, 38, 51, 60, 75, 80, 47, 39, 55, 63]`, mảng cộng dồn là:

```text
[0, 42, 80, 131, 191, 266, 346, 393, 432, 487, 550]
```

Mã cũ tính ngày 3 đến 5 bằng `prefix[5] - prefix[3] = 266 - 131 = 135`; phép trừ này cộng `revenue[3:5]`, tức doanh thu ngày 4 và 5 (60 + 75), bỏ ngày 3.

Ngày 3 đến hết ngày 5 tương ứng `revenue[2:5]`, nên `lo = 2`, `hi = 5`. Tổng quát, ngày `first_day` ở chỉ số `first_day - 1`, còn cận phải loại trừ là `last_day`; do đó tổng là:

```text
prefix[last_day] - prefix[first_day - 1]
```

Khoảng một ngày ra 0 trong mã cũ vì `prefix[d] - prefix[d]` bằng 0. Sau khi sửa, `period_total(prefix, 1, 1)` là `prefix[1] - prefix[0] = 42 - 0 = 42`.

## Biên mảng và hiệu năng

Với `1 <= first_day <= last_day <= n`, chỉ số `first_day - 1` nằm trong `[0, n - 1]`, còn `last_day` nằm trong `[1, n]`. Prefix có chỉ số từ 0 đến n nên cả hai đều an toàn. Khi `first_day = 1`, công thức dùng `prefix[0]`, đúng bằng 0.

Dòng dựng `prefix` bên trong vòng lặp truy vấn cũ khiến nó chạy lại cho mỗi câu hỏi. Với 20.000 ngày và 20.000 câu hỏi, xấp xỉ 400 triệu phép cộng để dựng prefix nhiều lần. Sau sửa, dựng một lần cần 20.000 phép cộng; 20.000 câu hỏi thêm 20.000 phép trừ.

Nếu doanh thu thay đổi sau lúc dựng prefix, prefix cũ không cập nhật và câu trả lời dùng nó sẽ sai; cần dựng lại cấu trúc cộng dồn (hoặc dùng cấu trúc phù hợp với cập nhật).

Trước sửa, `answer_all` có độ phức tạp `O(nq)` thời gian và `O(n)` bộ nhớ tạm cho prefix được dựng lại; sau sửa là `O(n + q)` thời gian và `O(n + q)` bộ nhớ tính cả prefix và danh sách dòng kết quả (`O(n)` bộ nhớ phụ ngoài kết quả).

## Năm trường hợp kiểm tra

Với dữ liệu mẫu, kết quả mong đợi và kết quả chạy sau sửa:

| Truy vấn | Cộng tay | Kết quả chạy |
|---|---:|---|
| Ngày 1 đến 1 | 42 | `Ngày 1 đến 1: 42 triệu đồng` |
| Ngày 10 đến 10 | 63 | `Ngày 10 đến 10: 63 triệu đồng` |
| Ngày 1 đến 10 | 550 | `Ngày 1 đến 10: 550 triệu đồng` |
| Ngày 3 đến 4 | 51 + 60 = 111 | `Ngày 3 đến 4: 111 triệu đồng` |
| Danh sách truy vấn rỗng | Không có dòng | `[]` |

Kịch bản chạy thử chính in:

```text
Ngày 1 đến 10: 550 triệu đồng
Ngày 3 đến 5: 186 triệu đồng
Ngày 7 đến 7: 47 triệu đồng
Ngày 1 đến 1: 42 triệu đồng
Ngày 10 đến 10: 63 triệu đồng
```
