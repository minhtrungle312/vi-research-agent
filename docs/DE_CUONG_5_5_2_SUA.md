# Đề xuất thay thế mục 5.5.2 (và các chỗ liên quan) trong đề cương

Văn bản dưới đây viết để dán thẳng vào đề cương, thay mục 5.5.2 hiện tại.
Ký hiệu giữ theo §5.5.1: S(c) là tập **nguồn** ủng hộ nhận định c, N = |S(c)|,
w_ij ∈ [0, 1] là trọng số phụ thuộc giữa hai nguồn (từ noisy-OR).

---

## 5.5.2. Số bằng chứng hiệu dụng (EEC)

**Đơn vị đếm.** Phần tử của S(c) là nguồn, không phải trích dẫn. Nếu một nguồn
đóng góp nhiều đoạn trích cho cùng nhận định, các đoạn đó được gộp làm một
phần tử. Trọng số giữa hai nguồn là trọng số lớn nhất giữa các cặp đoạn trích
của chúng.

**Tách cụm nguồn gốc.** Gọi G_θ(c) là đồ thị trên S(c) chỉ giữ các cạnh có
w_ij ≥ θ. Mỗi thành phần liên thông C_1, …, C_m của G_θ(c) được coi là một cụm
nguồn gốc. Ngưỡng θ được hiệu chuẩn trên tập dev của bộ cặp có nhãn (mục
6.2.2), cùng quy trình với các hệ số α_k.

**Định nghĩa chính.** Áp hệ số thiết kế của Kish (1965) riêng cho từng cụm, rồi
cộng lại:

  EEC(c) = Σ_{j=1..m}  n_j / (1 + (n_j − 1)·ρ̄_j)

trong đó n_j = |C_j| và ρ̄_j là trung bình w trên mọi cặp nguồn **bên trong**
C_j (cặp không có cạnh trong G_θ tính là 0). Với cụm chỉ có một nguồn thì số
hạng tương ứng bằng 1.

**Lý do không lấy trung bình trên toàn bộ tập.** Hệ số thiết kế của Kish được
định nghĩa qua tương quan *nội cụm*. Nếu tính ρ̄ trên mọi cặp của S(c), các cặp
độc lập giữa hai cụm sẽ bị trộn chung với các cặp trùng lặp trong một cụm lớn.
Khi kích thước các cụm lệch nhau, đây chính là tình huống điển hình của tin
tiếng Việt bị đăng lại hàng loạt, và EEC khi đó rơi xuống dưới số cụm độc lập
thực tế. Ví dụ: một tin được 10 trang đăng lại, cộng với 3 nguồn độc lập
(N = 13, bốn nguồn gốc). Dạng toàn cục cho EEC ≈ 1,64, còn định nghĩa trên cho
đúng 4.

Định nghĩa trên thoả ba tính chất mà một đại lượng "số nhân chứng độc lập" cần
có. Dạng toàn cục vi phạm cả ba:

| Tính chất | Định nghĩa theo cụm | Dạng toàn cục |
|---|---|---|
| Thêm một nguồn độc lập làm EEC tăng đúng 1 | +1,000 | +0,244 |
| Thêm một bản đăng lại của nguồn đã có không làm EEC tăng | 0,000 | −0,060 |
| Cộng tính: EEC(A ∪ B) = EEC(A) + EEC(B) khi A, B độc lập | 0,000 | −1,557 |

*(Số liệu trên cấu hình 10 + 1 + 1 + 1.)*

Trong một thử nghiệm mô phỏng đã biết trước số nguồn gốc (7.200 mẫu, trong đó
có kịch bản dựng từ các cụm trùng lặp gán nhãn tay), dạng toàn cục đánh giá
thấp ở cả 18 tổ hợp kịch bản × mức nhiễu. Định nghĩa theo cụm có sai số nhỏ
hơn dạng toàn cục ở cả 18 tổ hợp. Nó không phải lúc nào cũng tốt nhất: EEC_cc
tốt hơn khi đồ thị gần như sạch, còn Vendi tốt hơn ở vài mức có cạnh dương
giả. Tuy vậy, trên kịch bản dựng từ nhãn thật, nó là biến thể duy nhất giữ sai
số trung bình ≤ 2 ở mọi mức nhiễu. [Số liệu chính thức sẽ được báo cáo trên tập
test ở TN2, không lấy từ mô phỏng.]

**Vai trò của θ.** Ngưỡng θ là điều kiện cần của định nghĩa, không chỉ là chi
tiết cài đặt. Trọng số noisy-OR với σ̃_sem liên tục gần như luôn dương giữa hai
nguồn cùng chủ đề. Nếu không có ngưỡng, G(c) gần như luôn liên thông, chỉ còn
một cụm, và công thức suy biến đúng về dạng toàn cục.

**Biến thể dùng trong thí nghiệm cắt bỏ** (mục 6.3):

- EEC_glob = N / (1 + (N − 1)·ρ̄), với ρ̄ lấy trên mọi cặp của S(c). Đây là
  dạng Kish toàn cục, giữ lại để lượng hoá mức đánh giá thấp nêu trên.
- EEC_cc = m, tức số thành phần liên thông của G_θ(c). Biến thể này chính xác
  khi đồ thị sạch nhưng nhạy với cạnh dương giả: một cạnh sai đủ để gộp hai
  cụm thành một.
- EEC_spec = Vendi Score bậc 1 trên ma trận tương đồng. Lưu ý: đại lượng này
  là số Hill theo tần suất, nên cũng đánh giá thấp khi các cụm lệch kích thước
  (10 + 1 + 1 + 1 → 2,21).

---

## Các chỗ khác phải sửa theo

- **§5.5.3 (EIR):** EIR = EEC / N, với N là số **nguồn** (không phải số trích
  dẫn). Bổ sung một câu nói rõ điều này.
- **§5.5.5 (hiệu chuẩn):** thêm θ vào danh sách tham số hiệu chuẩn trên dev,
  cùng α_k và τ_s.
- **§5.4 và §8.1 ("EEC là chặn trên"):** sửa thành "chặn trên trong giới hạn
  tỷ lệ cạnh dương giả đo được ở TN2". Lý do: cạnh dương giả gộp hai cụm độc
  lập làm một, khiến EEC giảm dưới giá trị thật; và việc chọn β > 1 là cố ý
  chấp nhận thêm cạnh dương giả.
- **§6.3 (cắt bỏ):** thay mục "ba biến thể EEC" bằng danh sách ở trên; thêm
  "độ nhạy theo θ".
