# Đề xuất và phân tích giải pháp: số cặp chuyến vượt nhau

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `count_overtakes_v1` | `list[str]` giờ `HH:MM` theo thứ tự xuất bến | Số cặp `i < j` có `arrivals[i] > arrivals[j]` | Rỗng/1 chuyến: `0`; giờ bằng nhau không tính; không sửa list |
| `count_overtakes_v2` | Cùng đầu vào | Cùng số nguyên như V1 | Cùng kết quả bẫy; không sửa list |
| `overtake_report` | Cùng đầu vào | Ví dụ: `Số cặp chuyến vượt nhau: 6 trên 15 cặp` | Rỗng: `Không có chuyến`; 0 cặp: `Không có cặp chuyến nào vượt nhau` |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

Vét cạn, duyệt trực tiếp mọi cặp chuyến theo thứ tự xuất bến. Với ví dụ sáu chuyến, các cặp vượt là `(2,3)`, `(2,6)`, `(3,6)`, `(4,5)`, `(4,6)`, `(5,6)` (đánh số từ 1): tổng 6.

**Các bước:** B1 đặt đếm bằng 0. B2 với từng `i`, duyệt `j=i+1..n-1`. B3 nếu giờ `i > j`, tăng đếm. B4 trả đếm. So sánh đúng `n(n−1)/2` cặp; thời gian `O(n²)`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

Merge sort đếm nghịch thế trong lúc trộn hai nửa đã tăng dần. Khi phần tử bên phải nhỏ hơn `left[i]`, nó nhỏ hơn mọi phần tử còn lại bên trái, nên cộng `len(left)-i`; khi bằng nhau lấy bên trái trước để không tính cặp đồng giờ.

**Các bước:** B1 chia list đôi đến list 0/1 phần tử. B2 đếm đệ quy từng nửa. B3 trộn hai list tăng dần; nếu lấy phần tử phải vì nó nhỏ hơn, cộng số phần tử trái còn lại. B4 cộng đếm hai nửa và lúc trộn. Thời gian `O(n log n)`, bộ nhớ phụ `O(n)`.

## 4. Số phép so sánh và số đo

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 8.700 | 72.727 | 3.719 |
| 2.000 | 1.999.000 | 19.397 | 231.507 | 8.318 |
| 4.000 | 7.998.000 | 42.799 | 858.743 | 19.557 |

V1 so sánh mọi cặp: `n(n−1)/2`. V2 có `C(n)=C(floor(n/2))+C(ceil(n/2))+C_trộn`, với `C_trộn ≤ n−1`, nên `C(n)=O(n log n)`; số chính xác phụ thuộc dữ liệu. Bộ đếm V2 tăng mỗi lần so sánh hai đầu mảng trong bước trộn. Dữ liệu là giờ ngẫu nhiên, `random.Random(17013)`, giờ 0–23/phút 0–59; mỗi cỡ lấy tiền tố của cùng list 4.000 phần tử. Thời gian là mẫu nhanh nhất trong 3 lần `timeit.repeat(number=1)`.

Phiên bản Python, máy đo: **Python 3.12.10**, Windows 10. Với 20.000 chuyến (`seed=9` như test), `overtake_report` đo nhanh nhất **117.565 ms** trong 3 lần (đều dưới 2 giây).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n²)` | `O(n log n)` |
| Bộ nhớ phụ (Big-O) | `O(1)` | `O(n)` |
| Kết quả đo | 4.000 chuyến: 858.743 ms | 4.000 chuyến: 19.557 ms; 20.000 chuyến: 117.565 ms |
| Dễ đọc, dễ bảo trì | Rất trực tiếp, dễ kiểm tra | Đệ quy và đếm lúc trộn phức tạp hơn |
| Phù hợp bối cảnh | Tốt để kiểm tra nhanh vài chục chuyến; không hợp báo cáo tháng | Phù hợp cả báo cáo 20.000 chuyến và tuyến nhỏ |

## 6. Lựa chọn và lý do

`overtake_report` dùng V2: nhanh hơn rõ rệt khi dữ liệu lớn, đạt ngưỡng 2 giây và vẫn không sửa đầu vào. V1 giữ vai trò cách đơn giản để đối chiếu kết quả.

## 7. Chạy tay ví dụ sáu chuyến

V1: chuyến 2 vượt 3, 6; chuyến 3 vượt 6; chuyến 4 vượt 5, 6; chuyến 5 vượt 6. Tổng `2+1+2+1=6`.

V2 (mỗi dòng là một lần trộn; số trong ngoặc là cặp vượt phát sinh ở lần trộn đó):

| Hai nửa đã xếp | Kết quả trộn | Cặp mới |
|---|---|---:|
| `[12:05]` + `[11:55]` | `[11:55,12:05]` | 1 |
| `[11:40]` + `[11:55,12:05]` | `[11:40,11:55,12:05]` | 0 |
| `[12:05]` + `[11:50]` | `[11:50,12:05]` | 1 |
| `[12:30]` + `[11:50,12:05]` | `[11:50,12:05,12:30]` | 2 |
| `[11:40,11:55,12:05]` + `[11:50,12:05,12:30]` | `[11:40,11:50,11:55,12:05,12:05,12:30]` | 2 |

Tổng V2: `1+0+1+2+2=6`; hai giờ `12:05` bằng nhau nên không bị tính là vượt nhau.
