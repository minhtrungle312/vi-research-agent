# Văn phong luận văn — quy tắc và mẫu đã duyệt

*Tệp ghi lại cách viết đã thống nhất, để mọi lần sửa về sau theo cùng một chuẩn.
Mỗi mục quy tắc đều có mẫu thật trong luận văn, không phải quy tắc chung chung.
Cập nhật 24/11/2026.*

## 1. Bảy quy tắc

1. **Không dùng nhãn thả trước câu.** Mỗi đoạn văn xuôi mở bằng một câu đủ chủ ngữ và vị ngữ.
   Nhãn dẫn nhập chỉ được dùng trong danh sách gạch đầu dòng ("Đối tượng:", "Quy mô:").
2. **Nói mục đích trước, chi tiết sau.** Câu đầu cho biết đang đo gì và để làm gì.
3. **Câu ngắn, mỗi câu một ý.** Không chồng ba mệnh đề bằng dấu chấm phẩy.
4. **Liệt kê phải được đánh dấu rõ** ("một là…, hai là…", hoặc gạch đầu dòng).
   Không thả danh sách vào giữa câu sau dấu phẩy.
5. **Mỗi con số phải có gốc.** Ví dụ viết "284 × 3 = 852 lượt" thay vì chỉ "852 lượt".
6. **Không từ kể chuyện** ("hoá ra", "thật ra là"), **không gạch dài (—)**,
   **không dấu vết quy trình** (nhắc người hướng dẫn, nhắc bản nháp, câu hướng dẫn người đọc).
7. **Giữ thuật ngữ chuẩn của ngành**, giải thích ngắn ở lần xuất hiện đầu tiên.

8. **Dấu hai chấm chỉ dùng khi liệt kê nhiều ý, hoặc ở nhãn tên và cặp song ngữ** (ví dụ
   "VnCoreNLP: Vu và cộng sự, 2018"). Mọi chỗ khác thay bằng **dấu phẩy kèm từ nối** (theo đó,
   nghĩa là, tức là, với, rằng, vì), **không tách thành câu mới**. Từ nối là phần bắt buộc: dấu
   phẩy trần giữa hai mệnh đề độc lập là lỗi dấu phẩy nối hai câu (xem mục 2.9).
   Ví dụ đã áp: "xác nhận vấn đề có thật**, với** 85,6% số cặp là phụ thuộc"; "Đường này cho một
   yêu cầu định lượng**, theo đó** EEC chỉ bắt đầu tốt hơn…"; "Bốn công trình dẫn về một kết luận
   chung**, rằng** độ tin cậy…".
9. **Thuật ngữ phải nối được với hình.** Nếu thân bài gọi tên một thành phần của hình thì phải nói
   rõ nó là phần nào ("Đường đen trong Hình 4.2 là **đường hoà**, nơi sai số của EEC bằng sai số
   của dự đoán hằng số"), không để người đọc tự dò trong chú thích.

10. **Không tự đặt thuật ngữ.** Dùng từ dễ hiểu nhất để gọi đúng thứ đang nói, không cần giải thích
    dài, nhưng từ ngữ phải tự nó hiểu được. Nếu một bước xử lý có tiêu chí thì nêu thẳng tiêu chí
    bằng số thay vì đặt tên cho nó. Thuật ngữ chuẩn của ngành thì giữ, kèm một vế giải nghĩa ngắn
    ở lần đầu xuất hiện.
    Đã sửa theo quy tắc này: "văn bản mỏng" thành "phần văn bản lưu được ngắn hơn 3.000 ký tự";
    "nhát cắt" (8 chỗ) thành "ngưỡng" hoặc "cách chia thang nhãn thành hai nhóm"; thêm vế giải
    nghĩa cho "tín hiệu nguồn gốc" ở mục 2.6 và "độ phủ EEC" ở mục 1.5, hai chỗ dùng trước khi
    định nghĩa.

Quy ước dấu câu kèm theo: mệnh đề chen giữa dùng ngoặc đơn và phải có dấu phẩy sau ngoặc đóng
nếu câu còn tiếp; gạch ngắn (–) chỉ dùng cho khoảng giá trị (D0–D4, Việt–Anh, 2017–2026).

## 2. Mẫu đã duyệt

### 2.1. Nhãn thả trước câu → câu đủ chủ vị (mục 3.1)

Trước:

> *Tách từ.* Không cần chạy: token tách từ chỉ được ghi kèm bằng chứng, không bước nào đọc lại,
> gộp nhận định, phát hiện phụ thuộc và chọn nguồn đều so nội dung bằng BGE-M3…

Sau:

> Trục thứ nhất là tách từ. Luận văn không chạy thí nghiệm cho trục này, vì kết quả tách từ chỉ
> được lưu kèm bằng chứng mà không bước nào trong tác tử đọc lại. Gộp nhận định, phát hiện phụ
> thuộc và chọn nguồn đều so nội dung bằng BGE-M3, mô hình nhúng đa ngữ tự xử lý âm tiết tiếng Việt.

Vì sao: câu cũ thiếu chủ ngữ ("ai không cần chạy"), và lý do bị nén vào mệnh đề phụ.

### 2.2. Liệt kê bị thả vào giữa câu → đánh số rõ (mục 3.1)

Trước: "Tác tử có hai cách xử lý: tải lại trang trực tiếp, và khôi phục chữ â trên chính văn bản…"

Sau: "Tác tử xử lý theo hai cách: **một là** tải lại trang từ địa chỉ gốc để lấy bản văn bản đúng;
**hai là** khôi phục chữ â ngay trên văn bản đã hỏng bằng mô hình đếm từ đơn và cặp từ…"

### 2.3. Con số không có gốc → cho con số một phép tính (mục 3.1)

Trước: "…; 852/852 lượt hoàn tất, không lượt nào hỏng JSON."

Sau: "Tổng cộng **284 × 3 = 852 lượt**, tất cả đều hoàn tất và không lượt nào hỏng JSON."

### 2.4. Nhãn không tự giải thích → nói thẳng thiết kế (mục 3.1)

Trước: "Thí nghiệm ở mức bước: 284 nguồn, mỗi nguồn được bóc tách ba lần…"

Sau: "Thí nghiệm chỉ đo **một bước** của tác tử là bước bóc tách, thay vì chạy cả hệ thống, để
chênh lệch quan sát được quy về chất lượng văn bản đầu vào chứ không lẫn với các bước sau."

### 2.5. Đoạn kết quả: kết luận trước, chứng minh sau (mục 3.1)

Trước: "(2) **Tải lại trực tiếp cho thêm khoảng 15% bằng chứng và giảm tỷ lệ trích dẫn bị loại từ
6,3% xuống 1,1%**, nhưng không nhờ sửa chữ â mà nhờ **nội dung**: bản tải lại chỉ lấy phần bài
chính… Bước bóc tách cắt mỗi nguồn ở 12.000 ký tự. Lấy các câu nằm trong cửa sổ 12.000 ký tự…"

Sau: tách thành hai đoạn. Đoạn một là kết luận kèm con số có gốc ("số bằng chứng mỗi nguồn tăng từ
7,48 lên 8,62, tức thêm khoảng 15%"). Đoạn hai là cơ chế, trong đó thuật ngữ được định nghĩa ngay
trước khi dùng ("Bước bóc tách chỉ nhận tối đa 12.000 ký tự đầu của mỗi nguồn; phần được nhận gọi
là **cửa sổ**").

### 2.6. Kết luận phải nói rõ lấy gì làm căn cứ (mục 3.1)

Trước: "(3) Vì vậy H1 được ủng hộ một phần: truy cập trực tiếp có ích, qua chất lượng nội dung chứ
không qua chính tả…"

Sau: "H1 phát biểu rằng … **Kết quả ủng hộ một nửa phát biểu đó**: truy cập trực tiếp đúng là cho
thêm bằng chứng (+1,14 mỗi nguồn trên nền 7,48), còn phần tiền xử lý chính tả thì không (khôi phục
chữ â cho −0,10, khoảng tin cậy chứa 0)."

Vì sao: "vì vậy" đòi người đọc tự nhớ căn cứ nằm ở đâu; bản mới nhắc lại phát biểu rồi gắn từng vế
với số đo của nó.

### 2.7. Đơn vị phải ghi rõ khi hai chỉ số cùng tên

"trích dẫn bị loại −0,40" đứng cạnh "tỷ lệ trích dẫn bị loại 6,3% xuống 1,1%" làm hai chỉ số khác
đơn vị trông như một. Viết đủ: "**số** trích dẫn bị loại **mỗi nguồn** từ 0,50 xuống 0,10".

### 2.8. Định nghĩa thuật ngữ trước khi dùng nó để báo số (mục 1.1)

Trước: "…85,6% số cặp là phụ thuộc. **Theo ước lượng của EEC** trên toàn bộ tập dev, trung bình 3,27
nguồn của một nhận định chỉ tương đương 1,96 bằng chứng độc lập. **Nói gọn,** EEC đếm lại số nguồn
sau khi gộp những nguồn cùng một gốc thành một…"

Sau: "…85,6% số cặp là phụ thuộc (mục 6.3). **Để đo mức trùng lặp này một cách tự động, luận văn đề
xuất số bằng chứng hiệu dụng EEC, đếm lại số nguồn sau khi gộp những nguồn cùng một gốc thành một**
(định nghĩa đầy đủ ở mục 4.4, ví dụ thật ở Hình 4.1). Ước lượng của EEC trên toàn bộ tập dev cho
thấy một nhận định có trung bình 3,27 nguồn nhưng chỉ tương đương 1,96 bằng chứng độc lập (mục 2.7)."

Vì sao: bản cũ dùng EEC để báo số rồi mới giải thích EEC là gì, người đọc phải đọc ngược. Chữ "Nói
gọn"/"Tóm lại" đặt trước một định nghĩa là sai chức năng, vì câu sau nó không tóm tắt gì.

### 2.9. Hai lỗi ngữ pháp hay gặp khi rút gọn

- **Dấu phẩy nối hai câu độc lập**: "…mô hình ngôn ngữ lớn hiện nay**,** thay vì trả lời một lần,
  tác tử lập kế hoạch…" phải tách thành hai câu bằng dấu chấm.
- **"Theo X … cho thấy Y"**: chọn một trong hai, hoặc "Theo ước lượng của EEC, một nhận định có…",
  hoặc "Ước lượng của EEC … cho thấy một nhận định có…". Dùng cả hai là thừa chủ ngữ.

### 2.10. Tổng quan tài liệu: giải nghĩa thay vì nén thành thuật ngữ (mục 2.2)

Trước: "Bovens và Hartmann (2003) chỉ ra mức tăng xác suất hậu nghiệm khi nhiều nhân chứng cùng
khẳng định phụ thuộc mạnh vào giả định độc lập giữa họ; Fitelson (2001) làm rõ điều kiện hình thức
của bằng chứng độc lập. Kish (1965) đưa ra hiệu ứng thiết kế và cỡ mẫu hiệu dụng cho mẫu có tương
quan nội cụm…"

Sau: mở bằng câu nêu hai câu hỏi mà phần nền tảng trả lời, rồi nhóm công trình theo từng câu hỏi,
mỗi công trình được nói bằng lời thường trước khi dùng thuật ngữ. Ví dụ Kish: "khi mẫu được lấy
theo cụm và các quan sát trong cùng cụm giống nhau, n quan sát không đáng giá bằng n quan sát độc
lập; ông định nghĩa cỡ mẫu hiệu dụng là n chia cho 1 + (n − 1)·ρ".

Dài hơn khoảng 90 từ, đổi lại người đọc không cần biết trước "xác suất hậu nghiệm" hay "hiệu ứng
thiết kế". Mọi trích dẫn tác giả và năm giữ nguyên.

### 2.11. Câu kết của một mục tổng quan không được gọi tên chỉ số của chính luận văn

Trước: "Bốn truyền thống hội tụ ở một kết luận: cần một **đại lượng số bằng chứng hiệu dụng** khác
với số nguồn quan sát được."

Sau: "Bốn công trình dẫn về một kết luận: độ tin cậy của một nhận định không đo được bằng số nguồn
quan sát được, mà cần một cách đếm biết chiết khấu phần phụ thuộc giữa các nguồn."

Vì sao: bốn công trình kia không dẫn tới EEC, chúng chỉ dẫn tới nhu cầu có một cách đếm như vậy;
EEC là đề xuất của luận văn, giới thiệu ở chương 4. Ngoài ra "đại lượng số bằng chứng hiệu dụng"
là hai danh từ chồng nhau.

**Giữ nguyên chữ "hiệu dụng"** làm tên chỉ số (EEC = Effective Evidence Count), vì nó khớp với
"cỡ mẫu hiệu dụng" của Kish và với Danh mục từ viết tắt. Không thay bằng "độc lập" (sai nghĩa:
EEC là số thực đã chiết khấu, không phải số bằng chứng độc lập), cũng không thay bằng "có ý nghĩa"
hay "có giá trị" (mơ hồ, mang tính đánh giá).

### 2.12. Mục định nghĩa hình thức: nối thuật ngữ với hình, bỏ dấu hai chấm thừa (mục 4.8)

Trước (một đoạn 233 từ, ba dấu hai chấm): "Đường hoà cho một **yêu cầu định lượng**: EEC chỉ bắt
đầu tốt hơn dự đoán hằng số khi… Tại điểm vận hành hiện tại (mục 6.3.1), mô phỏng dự báo… nhất
quán với số đo thật, dù không nên đọc là trùng khớp: khoảng tin cậy thực đo rộng, và…"

Sau (bốn đoạn): "**Đường đen trong Hình 4.2 là đường hoà, nơi sai số của EEC bằng sai số của dự
đoán hằng số.** Đường này cho một yêu cầu định lượng. EEC chỉ bắt đầu tốt hơn…" / "**Tại điểm vận
hành hiện tại của hệ thống, tức độ nhạy 0,61 và độ đặc hiệu 0,42** (mục 6.3.1)…" / "Hai số đó nhất
quán với nhau, **dù không nên đọc là trùng khớp.** Khoảng tin cậy của phép đo thật rộng, và…"

Ba thay đổi: định nghĩa thuật ngữ và chỉ rõ nó nằm ở đâu trong hình; đưa giá trị điểm vận hành vào
ngay tại chỗ dùng thay vì bắt lật sang mục khác; bỏ cả ba dấu hai chấm.

### 2.13. Mục mô tả bộ dữ liệu: nói rõ con số là phân bố của cái gì (mục 5.2)

Trước: "**Phân bố gợi ý tự động** cho thấy rủi ro mất cân bằng lớp: 329/399 cặp được gợi ý D2, 48
D1, 13 D4, 8 D0, 1 D3…" Người đọc không biết "gợi ý tự động" là gợi ý của ai, cho cái gì.

Sau: "**Nhãn gợi ý của mô hình suy luận dùng ở lượt gán đầu** lệch mạnh về một mức, với 329 trong
399 cặp được gợi ý D2, 48 cặp D1, 13 cặp D4, 8 cặp D0 và 1 cặp D3… **Mức lệch này báo trước rủi ro
mất cân bằng lớp khi đánh giá**, nên ngoài F1, TN2 báo cáo thêm…"

Hai quy tắc rút ra: (a) tên của một đại lượng phải nối được với chỗ nó sinh ra, ở đây là cột gợi ý
trong phiếu gán nhãn lượt đầu; (b) mỗi số trong dãy phải mang đơn vị của nó ("48 **cặp** D1" thay
vì "48 D1").

### 2.14. Nêu phép đo trước, rồi mới nêu kết quả (mục 5.2)

Trước: "Độ đồng thuận giữa hai người (Cohen κ nhị phân và κ có trọng số bậc hai trên D0–D4; ngưỡng
chấp nhận κ ≥ 0,60): trên 59 cặp test chung, κ nhị phân 0,07 (trùng 69,5%), κ trọng số bậc hai
0,25, **không đạt ngưỡng**; 18 cặp vênh nhị phân đã được thống nhất."

Sau: "Độ đồng thuận giữa hai người **gắn nhãn** được đo bằng hệ số Cohen κ, cả dạng nhị phân (phụ
thuộc hay độc lập) lẫn dạng có trọng số bậc hai trên thang D0–D4, với ngưỡng chấp nhận κ ≥ 0,60.
Trên 59 cặp test mà cả hai cùng gán, κ nhị phân **là** 0,07 và hai người trùng nhau ở 69,5% số cặp,
κ có trọng số bậc hai **là** 0,25, **đều không đạt ngưỡng**. 18 cặp vênh ở mức nhị phân sau đó
được hai người thống nhất lại."

Ba thay đổi: tách phần định nghĩa phép đo ra khỏi phần kết quả thay vì nhét vào ngoặc; thêm hệ từ
"là" trước mỗi giá trị; nói rõ "hai người gắn nhãn" chứ không chỉ "hai người".

### 2.15. Giọng kết luận: trang trọng nhưng không làm nhẹ nghĩa (mục 7.1)

Trước: "H4 do tiêu chí bão hoà chỉ nhìn lại vòng vừa qua, trong khi lợi ích của vòng sau **phụ thuộc
vào thứ chưa tìm thấy**. … chứ không ở chỗ **chứng minh EEC là thước đo tốt**."

Sau: "…trong khi lợi ích của vòng sau lại **nằm ở phần chưa quan sát được**. … chứ **chưa nằm ở
việc xác lập EEC như một thước đo đã được kiểm chứng**."

Nguyên tắc khi làm cho câu trang trọng hơn: chỉ đổi cách diễn đạt, không đổi độ mạnh của kết luận.
Ở đây "chưa" đúng hơn "không" vì mô phỏng đã chỉ ra ngưỡng cần đạt, tức hướng đi không sai, chỉ là
chưa tới; còn "xác lập … đã được kiểm chứng" giữ nguyên điều còn thiếu thay vì giấu nó đi.

### 2.16. Không để thuật ngữ nội bộ đứng trần (mục 6.3.2)

Trước: "**Toàn văn của 201 nguồn có văn bản mỏng** được tải lại trước khi đo." Người đọc không biết
"văn bản mỏng" là gì, cũng không biết vì sao phải tải lại.

Sau: "Ba tín hiệu này **đo trên toàn văn**, trong khi tác tử chỉ lưu phần văn bản mà API tìm kiếm
trả về. Vì vậy 201 nguồn trong phiếu gán nhãn **có phần văn bản lưu được ngắn hơn 3.000 ký tự** đã
được tải lại trước khi đo."

Quy tắc: nếu một bước xử lý có tiêu chí chọn thì nêu thẳng tiêu chí đó bằng số, đừng đặt tên nội bộ
cho nó. Tiêu chí 3.000 ký tự lấy từ `scripts/tai_lai_toan_van.py --toi-thieu` (mặc định 3000), khớp
với 201 tệp trong `data/toan_van` (155 ok, 35 lỗi HTTP, 6 robots, 4 PDF, 1 đứt kết nối).

### 2.17. "Số nhỏ" phải nói rõ nhỏ so với cái gì và vì vậy kết luận được gì (mục 6.10)

Trước: "Tỷ lệ câu lệch số tăng từ 0,6% lên 1,0% **nhưng số đếm nhỏ (8 câu, mục 6.8)**."

Sau: "Tỷ lệ câu lệch số tăng từ 0,6% lên 1,0%, nhưng mức tăng này **chỉ dựa trên 8 câu bị cờ trong
827 câu thân bài nên chưa đủ để kết luận có khác biệt thật** (mục 6.8)."

Quy tắc: khi viện cớ "số đếm nhỏ" để hạ nhẹ một chênh lệch thì phải nêu mẫu số và nói thẳng hệ quả
đọc hiểu, nếu không người đọc không biết nên tin con số đó tới đâu.

### 2.18. Liệt kê nhiều việc thì đánh số, đừng xâu bằng dấu phẩy (mục 6.9)

Trước (một câu 79 từ): "…82 thuật ngữ … được phân loại và duyệt, sửa nghĩa 26 mục (…), bỏ khỏi
prompt 22 mục đa nghĩa, thêm hoặc sửa 20 cụm cố định (…)."

Sau: "…được đem ra phân loại và duyệt lại, **kết quả là ba việc. Một là** sửa nghĩa 26 mục… **Hai
là** bỏ khỏi prompt 22 mục đa nghĩa. **Ba là** thêm hoặc sửa 20 cụm cố định…"

### 2.19. Mục định nghĩa hình thức: tách ví dụ phản chứng ra đoạn riêng (mục 4.4)

Trước: "**Vì sao theo cụm.** Kish định nghĩa… Ví dụ một tin được 10 trang đăng lại cộng 3 nguồn độc
lập (N = 13, 4 cụm): dạng toàn cục cho EEC ≈ 1,64, thấp hơn cả 2… Các tiên đề biên của công thức
(mọi nguồn độc lập cho EEC = N; mọi nguồn cùng một cụm cho EEC → 1; …) được kiểm bằng test đơn vị."

Sau: ba đoạn. Một là lý do chọn cách tính, hai là **ví dụ phản chứng thành đoạn riêng** vì nó là
chỗ thuyết phục nhất của mục, ba là bốn tiên đề biên **đánh số** ("Một là… bốn là…") thay cho chuỗi
dấu chấm phẩy 44 từ trong ngoặc.

Quy tắc: ở chương định nghĩa, ví dụ bằng số là phần mang sức thuyết phục, không phải chi tiết phụ,
nên không nhét vào giữa câu hoặc vào trong ngoặc.

### 2.20. Lượt áp quy tắc cho toàn bài (26/11/2026)

70 đoạn được viết lại trong một lượt theo mười quy tắc ở trên, mỗi đoạn qua phép kiểm tự động
(tập con số, tham chiếu mục/bảng/hình, tên tệp, trích dẫn tác giả phải giống hệt trước và sau).
Kết quả trên toàn bài: không mất và không thêm một con số, một tham chiếu, một tên tệp hay một
trích dẫn nào; 271 hàng bảng giống hệt; câu từ 45 từ trở lên giảm 42 xuống 16; câu có dấu hai chấm
giảm 95 xuống 41; tổng số từ tăng 3,5% do tách câu và thêm từ nối.

20 đoạn KHÔNG được áp vì bản viết lại không qua được phép kiểm (bỏ sót con số, hoặc dài gấp đôi do
mô hình thêm ý). Danh sách ở `TIEN_DO_CAI_THIEN.md`; những đoạn này giữ nguyên bản cũ.

## 3. Phạm vi mẫu hiện có

| Giọng viết | Chương | Số đoạn văn xuôi | Đã có mẫu duyệt |
|---|---|---|---|
| Đặt vấn đề | 1 | 6 | **có (mục 1.1)** |
| Tổng quan tài liệu | 2 | 9 | **có (mục 2.2)** |
| Mô tả phương pháp | 3 | 17 | **có (4 mẫu)** |
| Diễn giải kết quả có số | 3, 6 | 58 | **có (3 mẫu ở 3.1; cần thêm 1 mẫu ở chương 6)** |
| Định nghĩa hình thức | 4 | 21 | **có (mục 4.8)** |
| Bộ dữ liệu, bộ đánh giá | 5 | 8 | **có (mục 5.2)** |
| Kết quả nhiều số | 6 | 58 | chưa |
| Kết luận | 7 | 13 | **có (mục 7.1)** |

## 4. Khi nào coi là đủ dữ liệu để sửa hàng loạt

Hai điều kiện cùng đạt:

1. Mỗi giọng viết ở bảng trên có **ít nhất một đoạn mẫu được duyệt**, riêng giọng kết quả nhiều số
   (chương 6, 58 đoạn) cần **hai mẫu**: một đoạn mô tả bảng và một đoạn diễn giải kết quả.
2. **Ba lượt liên tiếp** người dùng duyệt bản đề xuất mà không sửa thêm chữ nào.

Điều kiện 2 là phần quan trọng: nó cho biết quy tắc đã đủ để đoán đúng, chứ không phải chỉ đủ để
mô tả cái đã làm.

## 5. Phép kiểm bắt buộc khi viết lại

Mỗi đoạn viết lại phải qua phép so tự động giữa bản trước và bản sau:

- Tập các **con số và phần trăm** giống hệt nhau.
- Tập các **tham chiếu mục, bảng, hình** giống hệt nhau.
- Tập các **tên tệp, tên hàm, tên tham số** giống hệt nhau.
- Tập các **trích dẫn tác giả** giống hệt nhau.

Lệch một phần tử là dừng lại và báo, không tự quyết.

## 6. Việc còn tồn (chưa làm)

- **Rà dấu hai chấm toàn bài.** Sau khi sửa các đoạn viết trong phiên 25/11/2026 còn **130 câu có
  dấu hai chấm**, trong đó khoảng 45 câu chỉ có một ý theo sau. Phải đọc tay từng câu rồi chỉ đổi chỗ chắc chắn, vì ngoại lệ ở quy tắc 8 vẫn hợp lệ.
  Chưa chạy hàng loạt.
