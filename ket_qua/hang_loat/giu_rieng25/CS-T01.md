# Sau khi NIST công bố các tiêu chuẩn mật mã hậu lượng tử FIPS 203, 204 và 205 (tháng 8/2024), lộ trình chuyển đổi được các cơ quan chính phủ và ngành tài chính đặt ra đến đâu, và Việt Nam đã có hướng dẫn nào?

*Tạo lúc 2026-11-11 21:23 UTC*

## Tóm tắt

Tháng 8/2024, NIST công bố ba tiêu chuẩn mật mã hậu lượng tử đầu tiên FIPS 203, 204, 205 (ML-KEM, ML-DSA, SLH-DSA) sau tám năm phát triển, giải quyết bao gói khóa và chữ ký số; tháng 3/2025 NIST chọn thêm HQC dự phòng và đang phát triển FIPS 206 dựa trên FALCON. Các cơ quan khuyến nghị triển khai lai giữa thuật toán cổ điển và hậu lượng tử trong giai đoạn chuyển đổi. Tại Mỹ, các mốc thời hạn được đưa ra: cơ quan dân sự liên bang thí điểm năm 2027, chuyển đổi thiết lập khóa năm 2030, chữ ký số năm 2031, ngừng RSA/ECC khoảng 2030 và cấm sau 2035; đối với hệ thống an ninh quốc gia theo CNSA 2.0 và NSM-10, các nguồn nêu thời hạn hoàn tất khác nhau, dao động từ khoảng 2030-2033 đến 2035, kèm lộ trình chi tiết theo từng loại thiết bị/ứng dụng từ 2025 đến 2033. Ngành tài chính (FS-ISAC) nhấn mạnh cần phối hợp toàn cầu, hành động tập thể và lộ trình theo mô hình CNSA 2.0, với năm 2030 là cảnh báo và 2035 là hạn chót, đồng thời nêu bật sự phụ thuộc lẫn nhau phức tạp trong hệ sinh thái tài chính. Tại Việt Nam, Ban Cơ yếu Chính phủ theo nguyên tắc 'thận trọng, đồng bộ', đã công bố dự thảo tiêu chuẩn quốc gia về mật mã hậu lượng tử (gồm HB-PQSign) vào tháng 10/2026 để lấy ý kiến, cùng các kế hoạch chuyển đổi do SpecterAI và HPT đề xuất, nhưng không nêu mốc thời gian cụ thể như các khu vực khác. Về mối đe dọa lượng tử, thuật toán Shor có thể phá vỡ RSA, Diffie-Hellman, DSA/ECDSA; đa số chuyên gia dự đoán máy tính lượng tử đủ khả năng phá mã (CRQC) xuất hiện trong khoảng 2030-2040, với xác suất ước tính tăng dần theo các khảo sát gần đây, dù tính đến 2026 vẫn chưa có CRQC nào tồn tại và công nghệ phần cứng còn cách mục tiêu nhiều thế hệ. Tại châu Âu, Nhóm Hợp tác NIS và ENISA đã đưa ra lộ trình phối hợp EU với các mốc: cuối 2026 bắt đầu chiến lược quốc gia và thí điểm, cuối 2030 hoàn tất chuyển đổi cho rủi ro cao và hạ tầng trọng yếu, cuối 2035 hoàn tất cho các hệ thống còn lại; Estonia đã công bố lộ trình quốc gia theo ba giai đoạn. Nhìn chung, các nguồn thống nhất rằng quá trình chuyển đổi cần chủ động, theo giai đoạn và phối hợp để tránh rủi ro Thu thập ngay-giải mã sau, nhưng chưa thống nhất về mốc thời gian hoàn tất cụ thể, đặc biệt đối với hệ thống an ninh quốc gia Mỹ và lộ trình chi tiết của ngành tài chính cũng như Việt Nam.

## Summary

In August 2024, NIST released the first three post-quantum cryptography standards, FIPS 203, 204, and 205 (ML-KEM, ML-DSA, SLH-DSA), the result of an eight-year effort addressing key encapsulation and digital signatures; in March 2025 NIST selected HQC as a backup algorithm and is developing FIPS 206 based on FALCON. Hybrid deployment combining classical and post-quantum algorithms is recommended during the transition. In the US, deadlines include federal civilian agency pilots by 2027, key establishment transition by 2030, and digital signatures by 2031, with RSA/ECC deprecated around 2030 and banned after 2035; for national security systems under CNSA 2.0 and NSM-10, sources differ on completion timelines, ranging from roughly 2030-2033 to 2035, with detailed phase-in schedules by device/application type from 2025 to 2033. The financial sector (FS-ISAC) stresses the need for global coordination, collective action, and a roadmap modeled on CNSA 2.0, with 2030 as a wake-up call and 2035 as the deadline, highlighting complex interdependencies within the financial ecosystem. In Vietnam, the Government Cipher Committee follows a 'cautious, synchronized' principle, having published draft national post-quantum cryptography standards (including HB-PQSign) in October 2026 for expert feedback, alongside transition plans proposed by SpecterAI and HPT, though without specific timelines comparable to other regions. Regarding the quantum threat, Shor's algorithm can break RSA, Diffie-Hellman, and DSA/ECDSA; most experts predict a cryptographically relevant quantum computer (CRQC) capable of breaking RSA-2048 and ECC will emerge between 2030 and 2040, with probability estimates rising in recent surveys, though as of 2026 no CRQC exists yet and hardware remains generations away from this goal. In Europe, the NIS Cooperation Group and ENISA issued a coordinated EU roadmap with milestones: national strategies and pilots by end of 2026, completed transition for high-risk cases and critical infrastructure by end of 2030, and migration of remaining systems by end of 2035; Estonia has published its own three-phase national roadmap. Overall, sources agree that migration should be proactive, phased, and coordinated to mitigate harvest-now-decrypt-later risks, but they are not aligned on specific completion timelines, particularly for US national security systems and the detailed roadmaps of the financial sector and Vietnam.

## Độ tin cậy tổng thể

Báo cáo trình bày **37/195 nhận định** thu được — mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có trong log lần chạy.

| Mức xác nhận | Số nhận định |
|---|---|
| Từ 3 nguồn độc lập trở lên | 3 |
| Khoảng 2 nguồn độc lập (dưới 3) | 9 |
| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 3 |
| Chỉ một nguồn | 22 |

Được xác nhận rộng nhất: #33 (≈4.0 nguồn độc lập), #15 (≈3.0 nguồn độc lập), #37 (≈3.0 nguồn độc lập).

"Chỉ một nguồn" không có nghĩa là sai — nghĩa là chưa có nguồn thứ hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp.

## Nhận định và bằng chứng

### Tiêu chuẩn mật mã hậu lượng tử FIPS 203, 204, 205 của NIST

#### 1. Nhận định

Vào tháng 8 năm 2024, NIST đã chính thức công bố ba tiêu chuẩn mật mã hậu lượng tử đầu tiên là FIPS 203, FIPS 204 và FIPS 205, đánh dấu kết quả của một nỗ lực toàn cầu kéo dài tám năm. [1≡2≡3]

*EN:* In August 2024, NIST officially released the first three post-quantum cryptography standards — FIPS 203, FIPS 204, and FIPS 205 — marking the culmination of an eight-year global effort. [1≡2≡3]

Độ tin cậy của nhận định: 3 nguồn — ⚠ cả 3 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 2. Nhận định

NIST đã hoàn thiện ba tiêu chuẩn mật mã hậu lượng tử đầu tiên này vào tháng 8 năm 2024, theo một nguồn khác cũng ghi nhận các tiêu chuẩn được công bố trong năm 2024. [4][5]

*EN:* NIST finalized these first three post-quantum cryptography standards in August 2024, with another source likewise noting the standards were published in 2024. [4][5]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 3. Nhận định

Ba tiêu chuẩn mới này giải quyết hai chức năng mật mã cơ bản bị máy tính lượng tử đe dọa: bao gói khóa (trao đổi khóa an toàn) và chữ ký số (xác thực và toàn vẹn). [1]

*EN:* The three finalized standards address the two fundamental cryptographic functions that quantum computers threaten: key encapsulation (secure key exchange) and digital signatures (authentication and integrity). [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 4. Nhận định

FIPS 203 sử dụng thuật toán ML-KEM dựa trên CRYSTALS-Kyber cho chức năng bao gói khóa; FIPS 204 dùng ML-DSA dựa trên CRYSTALS-Dilithium cho chữ ký số; FIPS 205 dùng SLH-DSA dựa trên SPHINCS+ cho chữ ký số. [1]

*EN:* FIPS 203 uses the ML-KEM algorithm based on CRYSTALS-Kyber for key encapsulation; FIPS 204 uses ML-DSA based on CRYSTALS-Dilithium for digital signatures; FIPS 205 uses SLH-DSA based on SPHINCS+ for digital signatures. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 5. Nhận định

NIST và các cơ quan khác khuyến nghị triển khai theo phương thức lai, kết hợp cả thuật toán cổ điển và hậu lượng tử trong giai đoạn chuyển đổi, nhằm đảm bảo khả năng kháng lượng tử đồng thời duy trì tính tương thích và đề phòng các điểm yếu tiềm ẩn của thuật toán hậu lượng tử. [1]

*EN:* NIST and other agencies recommend hybrid implementations that combine classical and post-quantum algorithms during the transition period, providing quantum resistance while maintaining compatibility and guarding against potential PQC algorithm weaknesses. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 6. Nhận định

Vào tháng 3 năm 2025, NIST đã chọn HQC làm thuật toán thiết lập khóa dự phòng và đang phát triển tiêu chuẩn cho nó, đồng thời tiêu chuẩn chữ ký dựa trên FALCON (FIPS 206) cũng đang được tiến hành. [1]

*EN:* In March 2025, NIST selected HQC as a backup key-establishment algorithm and is developing a standard for it, while a FALCON-based signature standard (FIPS 206) is also in progress. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Lộ trình chuyển đổi mật mã hậu lượng tử của cơ quan liên bang Mỹ

#### 7. Nhận định

Một sắc lệnh hành pháp vào tháng 6 năm 2026 đặt ra các thời hạn cho cơ quan dân sự liên bang Mỹ: thí điểm chuyển đổi của Bộ Thương mại vào năm 2027, thiết lập khóa vào năm 2030 và chữ ký số vào năm 2031. [1][6]

*EN:* A June 2026 executive order sets federal civilian deadlines for US agencies: a Commerce migration pilot by 2027, key establishment by 2030, and digital signatures by 2031. [1][6]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 8. Nhận định

Hướng dẫn của NIST chỉ ra việc ngừng sử dụng các thuật toán dễ bị tổn thương (RSA, ECC) vào khoảng năm 2030, và các hệ thống dân sự liên bang có giá trị cao phải hoàn tất việc chuyển đổi thiết lập khóa vào thời điểm đó; lộ trình chuyển đổi của NIST còn đề xuất rằng các thuật toán khóa công khai dễ bị tổn thương trước lượng tử, bao gồm RSA và ECDSA, bị ngừng sử dụng sau năm 2030 và bị cấm sau năm 2035. [1][7]

*EN:* NIST guidance points to deprecating vulnerable algorithms (RSA, ECC) around 2030, and federal civilian high-value systems must complete key-establishment migration by that date; NIST's transition roadmap also proposes that quantum-vulnerable public-key algorithms, including RSA and ECDSA, are deprecated after 2030 and disallowed after 2035. [1][7]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 9. Nhận định

Hai bên nêu mốc thời hạn hoàn tất chuyển đổi PQC/QR algorithms cho các hệ thống an ninh quốc gia (NSS) theo NSA CNSA 2.0 khác nhau: một nguồn cho rằng các hệ thống an ninh quốc gia của Mỹ đặt mục tiêu hoàn tất chuyển đổi sang mật mã hậu lượng tử vào năm 2035, trong khi nguồn khác nêu lộ trình CNSA 2.0 là áp dụng theo giai đoạn nhắm tới hoàn tất chuyển đổi toàn diện vào khoảng năm 2030 đến 2033. [1][8]

*EN:* Sources diverge on the deadline for completing PQC/QR algorithm migration for National Security Systems (NSS) under NSA CNSA 2.0: one source states that US national security systems target full migration to post-quantum cryptography by 2035, while another states the CNSA 2.0 roadmap involves phased adoption targeting full migration by 2030 to 2033. [1][8]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 10. Nhận định

Theo Chỉ thị An ninh Quốc gia NSM-10, Hoa Kỳ đặt mục tiêu ưu tiên chuyển đổi kịp thời và công bằng các hệ thống mật mã sang mật mã kháng lượng tử, nhằm giảm thiểu rủi ro lượng tử ở mức khả thi nhất vào năm 2035. [2≡9]

*EN:* Under National Security Memorandum NSM-10, the United States must prioritize the timely and equitable transition of cryptographic systems to quantum-resistant cryptography, with the goal of mitigating as much of the quantum risk as is feasible by 2035. [2≡9]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 11. Nhận định

Trong vòng một năm kể từ khi công bố bản ghi nhớ, CISA phối hợp với NSA và NIST sẽ công bố chiến lược về công cụ tự động hóa và hỗ trợ đánh giá tiến độ áp dụng mật mã hậu lượng tử (PQC) của các cơ quan, theo bản ghi nhớ OMB. [9≡10]

*EN:* Within one year of the publication of the memorandum, CISA, in coordination with NSA and NIST, will release a strategy on automated tooling and support for the assessment of agency progress towards adoption of PQC, according to the OMB memorandum. [9≡10]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 12. Nhận định

Lộ trình CNSA 2.0 của NSA quy định đến năm 2030 thiết bị cũ không hỗ trợ CNSA 2.0 phải hoàn tất chuyển đổi và thiết bị mạng phải chuyển sang sử dụng độc quyền các thuật toán CNSA 2.0; đến năm 2031 việc dùng CNSA 2.0 trở thành bắt buộc trên các hạng mục được quy định trừ khi có ngoại lệ rõ ràng; đến năm 2033 hệ điều hành, ứng dụng tùy chỉnh và dịch vụ đám mây phải đạt mức sử dụng độc quyền CNSA 2.0; và đến năm 2035 đạt khả năng kháng lượng tử toàn diện cho mọi Hệ thống An ninh Quốc gia, phù hợp với NSM-10. [11]

*EN:* The NSA's CNSA 2.0 roadmap specifies that by 2030, legacy equipment unable to support CNSA 2.0 must complete transition and networking equipment must move to exclusive use of CNSA 2.0 algorithms; by 2031, CNSA 2.0 use becomes mandatory across covered categories unless explicitly excepted; by 2033, operating systems, custom applications, and cloud services must reach exclusive use of CNSA 2.0; and by 2035, full quantum resistance is required across all National Security Systems, in alignment with NSM-10. [11]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 13. Nhận định

Theo lộ trình chi tiết hơn, các loại thiết bị và ứng dụng khác nhau có thời hạn riêng để hỗ trợ và ưu tiên rồi sau đó sử dụng độc quyền CNSA 2.0: ký phần mềm và firmware hỗ trợ và ưu tiên CNSA 2.0 vào năm 2025 và dùng độc quyền vào năm 2030; trình duyệt web, máy chủ và dịch vụ đám mây hỗ trợ và ưu tiên vào năm 2025, dùng độc quyền vào năm 2033; thiết bị mạng truyền thống hỗ trợ và ưu tiên vào năm 2026, dùng độc quyền vào năm 2030; hệ điều hành hỗ trợ và ưu tiên vào năm 2027, dùng độc quyền vào năm 2033; thiết bị chuyên dụng hỗ trợ và ưu tiên vào năm 2030, dùng độc quyền vào năm 2033; và ứng dụng tùy chỉnh cùng thiết bị cũ phải cập nhật hoặc thay thế vào năm 2033. [12]

*EN:* According to a more detailed roadmap, different equipment and application categories have specific deadlines to support and prefer, then exclusively use, CNSA 2.0: software and firmware signing should support and prefer CNSA 2.0 by 2025 and exclusively use it by 2030; web browsers/servers and cloud services should support and prefer by 2025 and exclusively use by 2033; traditional networking equipment should support and prefer by 2026 and exclusively use by 2030; operating systems should support and prefer by 2027 and exclusively use by 2033; niche equipment should support and prefer by 2030 and exclusively use by 2033; and custom applications and legacy equipment should be updated or replaced by 2033. [12]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Hướng dẫn chuyển đổi mật mã hậu lượng tử của Ban Cơ yếu Chính phủ

#### 14. Nhận định

Theo Thiếu tướng Hồ Văn Hương, lộ trình chuyển đổi mật mã kháng lượng tử tại Việt Nam được xây dựng theo nguyên tắc «thận trọng, đồng bộ». [15]

*EN:* According to Major General Ho Van Huong, the quantum-resistant cryptography migration roadmap in Vietnam is built on the principle of «caution, synchronization». [15]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 15. Nhận định

Ngày 17/10/2026, tại Hà Nội, Ban Cơ yếu Chính phủ tổ chức Hội thảo «Công bố 03 dự thảo tiêu chuẩn quốc gia về mật mã hậu lượng tử», công bố công khai 3 dự thảo tiêu chuẩn quốc gia về mật mã hậu lượng tử để lấy ý kiến phản biện của các chuyên gia. [16≡18][17]

*EN:* On October 17, 2026, in Hanoi, the Government Information Security Committee held the seminar «Announcement of 03 draft national standards on post-quantum cryptography», publicly releasing 3 draft national standards on post-quantum cryptography to gather expert critique. [16≡18][17]

Độ tin cậy của nhận định: 4 nguồn (câu trên trích 3), tương đương 3.0 nguồn độc lập.

#### 16. Nhận định

Những kết quả nghiên cứu, làm chủ các thuật toán mật mã hậu lượng tử đã khẳng định năng lực làm chủ công nghệ lõi về mật mã của Ban Cơ yếu Chính phủ. [19]

*EN:* The research results and mastery of post-quantum cryptographic algorithms have affirmed the competence of the Government Information Security Committee in mastering core cryptographic technology. [19]

Độ tin cậy của nhận định: 4 nguồn (câu trên trích 1), tương đương 3.0 nguồn độc lập.

#### 17. Nhận định

Ba dự thảo gồm: thuật toán chữ ký số hậu lượng tử dựa trên hàm băm HB-PQSign do Việt Nam nghiên cứu, phát triển và làm chủ công nghệ lõi; cùng các nội dung khác. [20]

*EN:* The three drafts include: the hash-based post-quantum digital signature algorithm HB-PQSign, researched, developed and mastered in core technology by Vietnam; along with other content. [20]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 18. Nhận định

SpecterAI và HPT đã đưa ra các kế hoạch chuyển đổi mật mã hậu lượng tử (PQC) cho Việt Nam. [21]

*EN:* SpecterAI and HPT set out PQC migration plans for Vietnam. [21]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 19. Nhận định

Các chuyên gia đánh giá điện toán lượng tử có thể làm suy giảm độ an toàn của nhiều thuật toán bảo mật, nên Việt Nam cần chuẩn bị lộ trình. [22]

*EN:* Experts assess that quantum computing could degrade the security of many cryptographic algorithms, so Vietnam needs to prepare a roadmap. [22]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 20. Nhận định

Ban Cơ yếu Chính phủ phối hợp cùng Viện Nghiên cứu cao cấp về Toán tổ chức Hội thảo giới thiệu về thuật toán chữ ký số hậu lượng tử VN-PQSign. [23]

*EN:* The Government Information Security Committee coordinated with the Vietnam Institute for Advanced Study in Mathematics to hold a seminar introducing the post-quantum digital signature algorithm VN-PQSign. [23]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Kế hoạch chuyển đổi mật mã hậu lượng tử ngành tài chính ngân hàng

#### 21. Nhận định

FS-ISAC nhấn mạnh rằng hệ sinh thái dịch vụ tài chính cần hướng tới một ngày kết thúc chung và việc phối hợp toàn cầu là cần thiết để thiết lập các mốc thời gian nhất quán trong toàn ngành. [13]

*EN:* FS-ISAC emphasizes that the financial services ecosystem should be working towards a common end-date, and global coordination is necessary to establish consistent timelines across the industry. [13]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 22. Nhận định

FS-ISAC chỉ ra rằng các tổ chức tài chính phụ thuộc vào nhiều bên thứ ba như cơ sở hạ tầng thị trường tài chính, hệ thống khu vực công, hạ tầng viễn thông, nhà cung cấp công nghệ và các cơ quan tiêu chuẩn, nên không thể tự mình hoàn tất chuyển đổi mật mã hậu lượng tử, bởi không tổ chức nào hoạt động đơn lẻ và có nhiều phụ thuộc quan trọng trong hệ sinh thái tài chính đòi hỏi hành động tập thể và trình tự cẩn trọng. [13]

*EN:* FS-ISAC points out that financial institutions depend on multiple third parties—such as financial market infrastructure, public sector systems, telecommunication infrastructure, technology vendors, and standards agencies—so they cannot complete the post-quantum cryptography transition alone, emphasizing that no institution operates in isolation and outlining critical dependencies in the financial ecosystem that make collective action and careful sequencing necessary. [13]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 23. Nhận định

Lộ trình chuyển đổi mật mã hậu lượng tử của ngành tài chính đặt năm 2030 như một lời cảnh báo thức tỉnh và năm 2035 là hạn chót. [13]

*EN:* The financial sector’s post-quantum cryptography migration roadmap sets 2030 as a wake-up call and 2035 as a deadline. [13]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 24. Nhận định

Sách trắng khuyến nghị áp dụng kế hoạch hành động toàn cầu dựa theo mô hình sáng kiến CNSA 2.0 của NSA để tạo sự rõ ràng, đặt kỳ vọng và thúc đẩy sự sẵn sàng của nhà cung cấp. [14]

*EN:* The white paper recommends adopting a global action plan modeled after initiatives like the NSA’s CNSA 2.0 to provide clarity, set expectations, and accelerate vendor readiness. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 25. Nhận định

Tiến sĩ Michele Mosca, đồng sáng lập và giáo sư tại Institute for Quantum Computing, Đại học Waterloo, Chủ tịch CFDIR Quantum-Readiness Working Group và CEO của evolutionQ, nhận định rằng sự phụ thuộc lẫn nhau trong hệ thống tài chính, từ mạng lưới thanh toán đến các nhà cung cấp dịch vụ đám mây, đòi hỏi quá trình chuyển đổi phải mang tính hợp tác và theo từng giai đoạn để giảm thiểu rủi ro di chuyển. [14]

*EN:* Dr. Michele Mosca, co-founder and professor at the Institute for Quantum Computing, University of Waterloo, Chair of the CFDIR Quantum-Readiness Working Group, and CEO of evolutionQ, stated that the interdependencies across the financial system—from payment networks to cloud service providers—mean that a collaborative and phased transition is necessary to mitigate migration risks. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 26. Nhận định

Ông Jaime Gómez García của Banco Santander, QSFF, cho biết có sự đồng thuận giữa các công ty tài chính rằng sự sẵn sàng lượng tử bắt đầu bằng các kế hoạch hành động được điều chỉnh theo ngành. [14]

*EN:* Jaime Gómez García of Banco Santander, QSFF, said there is a consensus among financial firms that quantum readiness starts with industry-aligned action plans. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Hướng dẫn chuyển đổi mật mã hậu lượng tử của ETSI và ENISA

#### 27. Nhận định

Nhóm Hợp tác NIS đã công bố Lộ trình Chuyển đổi sang Mật mã Hậu Lượng tử (PQC) vào tháng 6 năm 2025, và các quốc gia thành viên EU đang xây dựng lộ trình PQC quốc gia của mình cũng như xác định các hành động hỗ trợ triển khai. [30]

*EN:* The NIS Cooperation Group published the Roadmap for the Transition to PQC in June 2025, and EU Member States are already working on putting forward their national PQC Roadmap and identify actions to support its implementation. [30]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 28. Nhận định

Estonia đã công bố Lộ trình PQC Quốc gia gồm ba giai đoạn: kiểm kê mật mã các hệ thống hiện có, lập kế hoạch chuyển đổi chi tiết với mốc thời gian và ưu tiên rõ ràng, và triển khai các kế hoạch này trên hạ tầng số của Estonia. [30]

*EN:* Estonia has already made available its National PQC Roadmap, which consists of three phases: conducting a cryptographic inventory of existing systems, creating detailed transition plans with clear timelines and priorities, and implementing these plans across Estonia's digital infrastructure. [30]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 29. Nhận định

ENISA tổ chức chuỗi hội thảo trực tuyến nhằm hỗ trợ nỗ lực quốc gia, thúc đẩy tiến bộ ở cấp EU, thu hút các bên liên quan thảo luận về trao đổi thực tiễn tốt và hỗ trợ các yếu tố kỹ thuật của quá trình chuyển đổi. [30]

*EN:* In support of these national efforts, ENISA is organising a series of webinars, aiming to promote national advancements at EU level, engage stakeholders into discussions on how to exchange good practices and how to support technical elements of the transition. [30]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 30. Nhận định

Lộ trình triển khai phối hợp của EU đặt ra ba mốc: cuối năm 2026 bắt đầu chiến lược quốc gia, kiểm kê mật mã và các dự án thí điểm cho trường hợp rủi ro cao và trung bình; cuối năm 2030 hoàn tất chuyển đổi cho các trường hợp rủi ro cao và hạ tầng trọng yếu; cuối năm 2035 hoàn tất di chuyển cho các hệ thống còn lại trong mức khả thi thực tế. [4]

*EN:* The EU coordinated implementation roadmap sets three milestones: by the end of 2026, member states start national strategies, cryptographic inventories, and pilots for high- and medium-risk use cases; by the end of 2030, high-risk use cases and critical infrastructure must be transitioned; by the end of 2035, the migration completes for as many remaining systems as practically feasible. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 31. Nhận định

Lộ trình EU yêu cầu các quốc gia thành viên công bố chiến lược PQC quốc gia, khởi động kiểm kê mật mã, lập bản đồ phụ thuộc và khởi động dự án thí điểm cho các trường hợp rủi ro cao và trung bình trước cuối năm 2026; hạ tầng trọng yếu dự kiến đã chuyển đổi sang mật mã hậu lượng tử cho trường hợp rủi ro cao trước cuối năm 2030; và việc di chuyển cho trường hợp rủi ro trung bình dự kiến hoàn tất trước cuối năm 2035, với triển khai PQC lai hoặc chuẩn hoá đầy đủ trên càng nhiều hệ thống càng khả thi về kỹ thuật và kinh tế. [11]

*EN:* The EU roadmap expects Member States to publish national PQC strategies, initiate cryptographic inventories, dependency maps, and launch pilot projects for high- and medium-risk use cases by the end of 2026; critical infrastructures are expected to have transitioned to post-quantum cryptography for high-risk use cases by the end of 2030; and migration of medium-risk use cases is expected to be completed, with hybrid or fully standardized PQC deployed across as many systems as technically and economically feasible, by the end of 2035. [11]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Dự báo thời điểm xuất hiện máy tính lượng tử đe dọa mật mã (CRQC)

#### 32. Nhận định

Thuật toán Shor cho phép máy tính lượng tử giải bài toán phân tích nhân tử và logarit rời rạc trong thời gian đa thức, qua đó phá vỡ trực tiếp RSA, Diffie-Hellman, DSA/ECDSA và mật mã đường cong elliptic vốn dựa vào độ khó của các bài toán này. [2][24]

*EN:* Shor's algorithm allows quantum computers to solve factorization and discrete logarithm problems in polynomial time, thereby directly breaking RSA, Diffie-Hellman, DSA/ECDSA, and elliptic-curve cryptography, which rely on the difficulty of these problems. [2][24]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 33. Nhận định

Phần lớn chuyên gia dự đoán máy tính lượng tử có khả năng phá vỡ mã hóa (CRQC) có thể phá RSA-2048 và ECC sẽ xuất hiện trong khoảng từ 2030 đến 2040, với một số dự báo lạc quan sớm nhất là 2027-2030 và bảo thủ hơn là sau 2035-2040; một khảo sát gần đây cho thấy xác suất xuất hiện CRQC trong 10 năm tới là 28-49% và trong 15 năm tới là 51-70%, mức cao nhất trong bảy năm lịch sử của báo cáo. [6][25][26][27]

*EN:* Most experts estimate that cryptographically relevant quantum computers (CRQCs) capable of breaking RSA-2048 and ECC will emerge between 2030 and 2040, with some optimistic predictions suggesting as early as 2027-2030 and more conservative estimates extending to 2035-2040 or beyond; a recent survey found the probability of a CRQC emerging within 10 years to be 28-49% and within 15 years to be 51-70%, the highest 10-year estimate in the report's seven-year history. [6][25][26][27]

Độ tin cậy của nhận định: 4 nguồn, tương đương 4.0 nguồn độc lập.

#### 34. Nhận định

Khảo sát thường niên năm 2024 của Global Risk Institute đối với các chuyên gia lượng tử cho thấy xác suất xuất hiện CRQC vào năm 2030 là khoảng 25% và vào năm 2035 là khoảng 50%, trong khi khảo sát năm 2025 ghi nhận mức ước tính 10 năm cao nhất trong lịch sử chuỗi khảo sát, phản ánh tiến bộ gần đây về phần cứng và thuật toán. [6][8]

*EN:* The Global Risk Institute's 2024 annual survey of quantum experts showed approximately 25% probability of CRQC by 2030 and approximately 50% by 2035, while the 2025 survey reported its highest 10-year estimates in the series' history, reflecting recent hardware and algorithmic progress. [6][8]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 35. Nhận định

Để phá vỡ mã hóa RSA-2048 ước tính cần khoảng 4.000 qubit logic, tương đương hàng triệu qubit vật lý do chi phí sửa lỗi, trong khi cần hàng nghìn qubit logic đã sửa lỗi chạy mạch sâu và các máy tốt nhất hiện nay chỉ đạt vài chục qubit logic. [6][28]

*EN:* Breaking RSA-2048 encryption is estimated to require around 4,000 logical qubits, translating to millions of physical qubits due to error correction overhead, while thousands of error-corrected logical qubits running deep circuits are needed, and the best machines today field only dozens of logical qubits. [6][28]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 36. Nhận định

Tính đến năm 2026, chưa tồn tại máy tính lượng tử nào đủ khả năng phá vỡ mật mã (CRQC), và các máy tính lượng tử lớn nhất vẫn còn cách nhiều thế hệ so với mục tiêu này, trong khi nhiều chuyên gia đánh giá xác suất đáng kể nằm trong khoảng 2030 đến 2035. [8][28]

*EN:* As of 2026, no cryptographically relevant quantum computer (CRQC) exists, and the largest quantum computers are still many generations short of one, with expert estimates commonly placing meaningful probability in the 2030 to 2035 window. [8][28]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 37. Nhận định

Khi đi vào hoạt động, CRQC được dự kiến sẽ có khả năng phá vỡ một số thuật toán mật mã khóa công khai đang được sử dụng rộng rãi để bảo vệ dữ liệu và hệ thống thông tin liên bang; ngoài ra dữ liệu mã hóa hiện tại có thể bị ghi lại ngay bây giờ và giải mã sau này bởi những đối tượng vận hành CRQC trong tương lai, do đó CRQC được định nghĩa là máy tính lượng tử có khả năng tấn công các hệ thống mật mã thực tế mà máy tính cổ điển không thể thực hiện khả thi. [9][10][29]

*EN:* Once operational, a CRQC is expected to be able to compromise certain widely used public-key cryptographic algorithms used to secure Federal data and information systems; additionally, currently encrypted data can be recorded now and later decrypted by operators of a future CRQC, and a CRQC is defined as a quantum computer capable of actually attacking real-world cryptographic systems that would be infeasible to attack with a classical computer. [9][10][29]

Độ tin cậy của nhận định: 3 nguồn, tương đương 3.0 nguồn độc lập.

### Thông tin liên quan khác

#### 38. Nhận định

Các trích dẫn chỉ cho biết việc nâng cấp hệ thống mật mã lên mật mã an toàn lượng tử rất phức tạp, đòi hỏi tạo và áp dụng phần cứng, phần mềm mới, phát triển tiêu chuẩn, cập nhật hệ thống cũ, đồng thời duy trì hạ tầng đang hoạt động và quản lý dữ liệu nhạy cảm quá khứ lẫn hiện tại, nên quá trình chuyển đổi cần là một phần tích hợp của quản lý vòng đời công nghệ chủ động thay vì ứng phó khủng hoảng vội vã. [31]

*EN:* The citations only indicate that upgrading cryptosystems to quantum-safe cryptography is complex, requiring the creation and adoption of new hardware and software, the development of standards, and the update of older systems, while maintaining a working cryptographic infrastructure and managing past and present sensitive data, so the transition must be an integral part of proactive technology lifecycle management rather than rushed crisis management. [31]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 39. Nhận định

Các báo cáo nhấn mạnh tầm quan trọng của việc hiện đại hóa mật mã một cách chủ động để tránh triển khai vội vã và bảo vệ trước các rủi ro dài hạn như tấn công Thu thập ngay, giải mã sau, đồng thời khuyến cáo các tổ chức cần hành động ngay lập tức để giải quyết rủi ro an ninh mạng đáng kể này do lộ trình đe dọa bị đẩy nhanh, nhưng không nêu rõ lộ trình cụ thể của cơ quan chính phủ hay ngành tài chính, cũng như không đề cập hướng dẫn của Việt Nam. [25][26]

*EN:* The reports emphasize the importance of proactive cryptographic modernization to avoid rushed implementations and protect against long-term risks such as Harvest Now, Decrypt Later attacks, and recommend that organizations take immediate action to address this significant cyber risk given the accelerated threat timeline, but they do not specify any concrete roadmap from government agencies or the finance industry, nor do they mention any guidance from Vietnam. [25][26]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

## Các điểm nguồn không thống nhất

- **mốc thời gian khác nhau** — Hai bên nêu mốc thời hạn hoàn tất chuyển đổi PQC/QR algorithms cho các hệ thống an ninh quốc gia (NSS) theo NSA CNSA 2.0 khác nhau: bên A là giai đoạn 2030 đến 2033, bên B là năm 2035.
  - [8]: NSA CNSA 2.0 | Phased adoption of PQC for national security systems, targeting full migration by 2030 to 2033
  - [12]: NSA expects the transition to QR algorithms for NSS to be complete by 2035 in line with NSM-10.

## Thông tin đã thay đổi theo thời gian

_Các nguồn dưới đây khác nhau vì một bên là thông tin cũ hơn (dự kiến, dự thảo, dự báo trước đó). Nên dùng thông tin mới hơn và kiểm lại ngày._

- Bên A dự kiến quá trình chuẩn hóa của NIST kết thúc sớm nhất vào năm 2022/2023, trong khi bên B thông tin thực tế các tiêu chuẩn đầu tiên được ban hành vào tháng 8 năm 2024.
  - https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2 (cũ hơn): In response to the NSA announcement, NIST started a process in November 2016, at the end of which a selection of quantum computer resistant cryptographic methods should be available1. However, this process will not be completed until 2022/23 at the earliest.
  - [1] (mới hơn): In August 2024, the National Institute of Standards and Technology (NIST) officially released the first three post-quantum cryptography (PQC) standards, marking a historic milestone in the evolution of digital security. These standards (FIPS 203, FIPS 204, and FIPS 205) represent the culmination of an eight-year global effort to develop cryptographic algorithms that can withstand attacks from quantum computers.

## Chưa trả lời được

Các nhánh sau đã được lập kế hoạch và tìm kiếm nhưng không thu được bằng chứng nào đủ để đưa ra nhận định:

- Nghiên cứu mật mã hậu lượng tử tại doanh nghiệp công nghệ Việt Nam

## Nhận định khác chưa đưa vào thân bài

155 nhận định dưới đây có bằng chứng nhưng không được viết thành câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần kiểm thêm, không phải kết luận.

**Tiêu chuẩn mật mã hậu lượng tử FIPS 203, 204, 205 của NIST**

- NIST đã hoàn thiện ba tiêu chuẩn mật mã hậu lượng tử vào ngày 13 tháng 8 năm 2024, bao gồm FIPS 203 (ML-KEM) cho thiết lập khóa, FIPS 204 (ML-DSA) cho chữ ký số mục đích chung, và FIPS 205 (SLH-DSA) làm phương án dự phòng dựa trên hàm băm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Bộ trưởng Thương mại Hoa Kỳ đã phê duyệt các tiêu chuẩn mật mã hậu lượng tử này vào ngày 13 tháng 8 năm 2024 và chúng có hiệu lực từ ngày hôm sau, kết thúc quá trình đánh giá công khai kéo dài tám năm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Các hệ thống dân sự thường sử dụng mặc định ML-KEM-768 và ML-DSA-65, trong khi môi trường CNSA 2.0 yêu cầu ML-KEM-1024 và ML-DSA-87; SLH-DSA chỉ được dùng trong các trường hợp hẹp cần đa dạng thuật toán hơn là hiệu năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Tiêu chuẩn thứ tư FN-DSA (FALCON) vẫn ở dạng dự thảo dưới tên FIPS 206 cho đến giữa năm 2026, và NIST cũng đã chọn HQC vào năm 2025 làm cơ chế KEM dự phòng độc lập về cấu trúc so với ML-KEM. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Tính đến năm 2026, mức độ hoàn thiện triển khai khác nhau rõ rệt giữa các thuật toán và nền tảng; khoảng cách về độ chín muồi này chứ không phải sở thích thuật toán mới là yếu tố quyết định thứ tự chuyển đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- NIST khuyến nghị ngừng sử dụng các thuật toán dễ bị tấn công vào năm 2030 và hoàn tất quá trình chuyển đổi sang mật mã hậu lượng tử vào năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Các tiêu chuẩn PQC của NIST sẽ trở thành bắt buộc đối với nhiều hệ thống liên bang vào năm 2025. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Quá trình di chuyển hạ tầng mật mã rất phức tạp và tốn thời gian, bao gồm 1-2 năm để kiểm kê, 6-12 tháng lập kế hoạch và 3-7 năm triển khai đối với các tổ chức lớn. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Các tiêu chuẩn NIST FIPS 203, 204 và 205 (gồm ML-KEM, ML-DSA, SLH-DSA) đã được hoàn thiện vào tháng 8 năm 2024 và sẵn sàng để triển khai. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Theo dự thảo NIST IR 8547, RSA và ECC sẽ bị ngừng khuyến nghị sử dụng sau năm 2030 và bị cấm sử dụng sau năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Để chuẩn bị cho mối đe dọa lượng tử, các tổ chức nên kiểm kê và phân loại tài sản dễ bị tổn thương về mật mã, bắt đầu triển khai kết hợp các thuật toán hậu lượng tử đã được NIST phê duyệt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Bản ghi nhớ M-23-02 cung cấp hướng dẫn chuyển tiếp cho các cơ quan trong giai đoạn trước khi các tiêu chuẩn PQC được NIST hoàn thiện, sau đó OMB sẽ ban hành hướng dẫn bổ sung. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf)
- NIST công bố FIPS 203 (ML-KEM, thiết lập khóa), FIPS 204 (ML-DSA, chữ ký dựa trên lattice) và FIPS 205 (SLH-DSA, chữ ký dựa trên hàm băm) vào tháng 8 năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- NIST đang nỗ lực công bố bộ tiêu chuẩn mật mã hậu lượng tử (PQC) đầu tiên, dự kiến phát hành vào năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hsdl.org/document/881410)
- Các cơ quan quản lý bao gồm NIST, Canada và Liên minh Châu Âu đang tiến tới bắt buộc áp dụng mật mã hậu lượng tử (PQC) trên các hệ thống trọng yếu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025)
- Các tiêu chuẩn mật mã an toàn lượng tử hiện đã có sẵn, nhưng quá trình chuyển đổi sang các hệ thống này vẫn phức tạp và cần được tiếp cận một cách chiến lược. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025)
- ML-KEM là tiêu chuẩn NIST FIPS 203, được thiết kế cho việc thiết lập khóa trong các giao thức truyền thông. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- ML-DSA là tiêu chuẩn NIST FIPS 204, được thiết kế để thay thế chữ ký số RSA/ECDSA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- NIST đã chọn HQC làm cơ chế đóng gói khóa hậu lượng tử dự phòng vào tháng 3 năm 2025, dựa trên mã sửa lỗi thay vì toán học mạng tinh thể. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Khung PQFIF đề xuất cách tiếp cận theo giai đoạn trong đó cả thuật toán cổ điển và thuật toán hậu lượng tử do NIST chuẩn hóa (như ML-KEM, ML-DSA) hoạt động đồng thời để đảm bảo tương thích ngược. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Theo hướng dẫn của NIST, đến năm 2030 các thuật toán cung cấp mức bảo mật 112-bit như RSA-2048 và ECC P-256 sẽ bị coi là lỗi thời và không còn phù hợp cho triển khai mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact)
- Vào thời điểm tài liệu được ban hành (tháng 9/2022), NIST mới chỉ công bố lựa chọn chuẩn hóa mật mã hậu lượng tử nhưng chưa có tiêu chuẩn cuối cùng hay triển khai đạt chứng nhận FIPS. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Các thuật toán CRYSTALS-Kyber (thiết lập khóa) và CRYSTALS-Dilithium (chữ ký số) được chọn làm thuật toán khóa công khai kháng lượng tử trong CNSA 2.0, yêu cầu tham số Level V cho mọi cấp độ phân loại. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Việc áp dụng CNSA 2.0 sẽ thực tế loại bỏ việc sử dụng RSA, Diffie-Hellman (DH) và mật mã đường cong elliptic (ECDH và ECDSA) khi có hiệu lực bắt buộc. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Chiến lược chuyển đổi mật mã hậu lượng tử nên phù hợp với hướng dẫn từ các cơ quan có thẩm quyền được công nhận như Trung tâm An ninh Mạng Canada, Viện Tiêu chuẩn và Công nghệ Quốc gia (NIST) và Nhóm Chuyên gia An ninh mạng G7. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- NIST đã khởi động quy trình tiêu chuẩn hóa mật mã hậu lượng tử từ tháng 11 năm 2016, dự kiến sớm nhất hoàn thành vào năm 2022/2023 để đưa ra danh sách các phương pháp mật mã kháng máy tính lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Hoa Kỳ đã hoàn thiện các tiêu chuẩn mật mã hậu lượng tử vào năm 2024 và việc chuyển đổi sang các tiêu chuẩn này là biện pháp phòng vệ thực tế chống lại mối đe dọa lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Rủi ro đối với an ninh mạng có thể được quản lý tốt thông qua việc chuyển đổi sang các giao thức mật mã an toàn lượng tử mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Vào giữa tháng 8 năm 2024, NIST đã công bố phê duyệt ba thuật toán an toàn lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Ngày 13 tháng 8 năm 2024, NIST công bố ba tiêu chuẩn cuối cùng: FIPS 203 là tiêu chuẩn mã hóa chung, còn FIPS 204 và 205 là tiêu chuẩn chữ ký số để xác thực người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)

**Lộ trình chuyển đổi mật mã hậu lượng tử của cơ quan liên bang Mỹ**

- Các thiết kế lai ghép thuật toán cổ điển với ML-KEM hoặc ML-DSA giúp bảo vệ trước mắt nhưng vẫn phải loại bỏ thành phần cổ điển trước mốc thời gian đề xuất năm 2035 của NIST về việc cấm các thuật toán khóa công khai dễ bị tấn công bởi máy tính lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Đối với Hệ thống An ninh Quốc gia và ngành công nghiệp quốc phòng, các bộ tham số bắt buộc theo CNSA 2.0 là ML-KEM-1024 và ML-DSA-87, còn SLH-DSA không nằm trong bộ tiêu chuẩn này. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Bản dự thảo ban đầu của NIST IR 8547 về chuyển đổi sang tiêu chuẩn PQC đề xuất lộ trình: các thuật toán có độ an toàn 112-bit sẽ bị phản đối sau năm 2030 và cấm sử dụng sau năm 2035; các thuật toán có độ an toàn từ 128-bit trở lên sẽ bị cấm sử dụng sau năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- Dự án Chuyển đổi sang Mật mã Hậu Lượng tử của NCCoE được thiết kế để hỗ trợ và cung cấp thông tin cho các sáng kiến PQC của Chính phủ Hoa Kỳ, bao gồm NSM-10 của Nhà Trắng và M-23-02. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- NSM-8 yêu cầu tất cả các cơ quan liên bang đánh giá việc sử dụng mật mã dễ bị tổn thương trong các hệ thống mật và xây dựng lộ trình chuyển đổi sang mật mã kháng lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf)
- Bản ghi nhớ OMB M-23-02 cung cấp hướng dẫn mới để khởi động quá trình chuyển đổi sang mật mã hậu lượng tử trên toàn chính phủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf)
- Đạo luật Chuẩn bị An ninh mạng Máy tính Lượng tử (HR 7535) đã luật hóa NSM-10 và NSM-8 thành luật. — EEC 1.0 ⚠, 1 nguồn: [1](https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf)
- NIST sẽ tiếp tục làm việc với các tổ chức tiêu chuẩn quốc tế về các thuật toán kháng lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf)
- Kế hoạch chuyển đổi PQC đầu tiên của NSA (CNSA 2.0) công bố năm 2022 đã tạo hiệu ứng lan tỏa, khiến các nhà cung cấp như trình duyệt và thư viện phần mềm bắt đầu tích hợp hỗ trợ PQC gần như ngay lập tức trong giai đoạn 2022-2023. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/quantum-policy/fs-isac-pqc-migration)
- NSA yêu cầu các hệ thống an ninh quốc gia phải áp dụng mật mã hậu lượng tử vào năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Yêu cầu của Bộ thuật toán An ninh Quốc gia Thương mại 2.0 (CNSA 2.0) của NSA sẽ có hiệu lực vào năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Các hạn chót của chính phủ liên bang và từng ngành đang ngày càng tập trung vào khung thời gian từ 2030 đến 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Bản ghi nhớ M-23-02 của OMB ban hành ngày 18/11/2022 nhằm hướng dẫn các cơ quan liên bang tuân thủ Bản ghi nhớ An ninh Quốc gia 10 (NSM-10) về việc thúc đẩy vai trò lãnh đạo của Mỹ trong điện toán lượng tử đồng thời giảm thiểu rủi ro cho các hệ thống mật mã dễ bị tổn thương. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf)
- Trong vòng 30 ngày kể từ khi công bố bản ghi nhớ này, các cơ quan phải chỉ định người phụ trách kiểm kê và di chuyển mật mã cho tổ chức của mình. — EEC 1.0 ⚠, 2 nguồn: [1](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf), [2](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- Chậm nhất 30 ngày sau mỗi lần nộp bản kiểm kê hệ thống mật mã hàng năm, các cơ quan phải nộp cho ONCD và OMB bản đánh giá kinh phí cần thiết để di chuyển các hệ thống đã kiểm kê sang mật mã hậu lượng tử trong năm tài chính tiếp theo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf)
- Mỹ đặt mục tiêu chuyển đổi liên bang vào năm 2035 trong Bản ghi nhớ An ninh Quốc gia 10 (NSM-10) vào tháng 5 năm 2022 và củng cố bằng Đạo luật Chuẩn bị An ninh mạng Máy tính Lượng tử vào tháng 12 cùng năm. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- Sắc lệnh hành pháp 14412 yêu cầu các cơ quan liên bang chuyển đổi Tài sản Giá trị Cao và hệ thống tác động cao sang thuật toán hậu lượng tử được NIST phê duyệt cho thiết lập khóa trước ngày 31/12/2030 và cho chữ ký số trước ngày 31/12/2031. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- Bản ghi nhớ OMB M-26-15 yêu cầu mỗi cơ quan chỉ định người phụ trách chuyển đổi PQC vào cuối tháng 7 năm 2026 và nộp kế hoạch chuyển đổi đầy đủ cho OMB vào cuối tháng 10, với lộ trình phân giai đoạn đến năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- Chiến lược PQC của Bộ Chiến tranh (Bộ Quốc phòng) yêu cầu mọi hệ thống phải hỗ trợ PQC hoặc bị loại bỏ vào cuối năm 2030, và sử dụng PQC vào cuối năm 2031. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- Hội đồng FAR phải công bố quy tắc đề xuất vào tháng 12 năm 2026 yêu cầu nhà thầu tuân thủ NIST FIPS bao gồm tiêu chuẩn hậu lượng tử trước ngày 31/12/2030, áp dụng cho cả nhà thầu phụ và nhà cung cấp. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- CISA, NSA và NIST đã tạo một tài liệu tóm tắt nhằm khuyến khích các tổ chức, đặc biệt là những tổ chức hỗ trợ Hạ tầng trọng yếu, lập kế hoạch sớm cho việc chuyển đổi sang các tiêu chuẩn mật mã hậu lượng tử bằng cách xây dựng Lộ trình Sẵn sàng Lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hsdl.org/document/881410)
- Các cơ quan liên bang được yêu cầu nộp bản kiểm kê ưu tiên các hệ thống thông tin chứa mật mã dễ bị tấn công bởi máy tính lượng tử cho ONCD và CISA trước ngày 4/5/2023 và hàng năm sau đó cho đến năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- Các cơ quan liên bang được khuyến khích thử nghiệm PQC chưa chuẩn hóa trong môi trường thực tế cùng với các thuật toán hiện đang được phê duyệt, nhằm đảm bảo PQC hoạt động được trước khi NIST hoàn thiện tiêu chuẩn. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- Trong vòng 30 ngày sau khi công bố bản ghi nhớ, OMB và ONCD sẽ thành lập nhóm công tác về di chuyển mật mã gồm NIST, CISA, NSA, FedRAMP PMO và đại diện các cơ quan, do Giám đốc an ninh thông tin liên bang chủ trì. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- NSA yêu cầu từ năm 2027, các hệ thống và mua sắm mới phải hỗ trợ mật mã kháng lượng tử, với việc ký phần mềm và firmware bắt buộc sử dụng riêng thuật toán CNSA 2.0 từ ngày 1/1/2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact)
- NSA chỉ định ML-KEM-1024 cho thiết lập khóa và ML-DSA-87 cho chữ ký số, cùng AES-256 và SHA-384/512 cho mật mã đối xứng và hàm băm trong bộ tiêu chuẩn CNSA 2.0. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact)
- NSA kỳ vọng quá trình chuyển đổi sang thuật toán kháng lượng tử cho Hệ thống An ninh Quốc gia (NSS) sẽ hoàn tất vào năm 2035, phù hợp với NSM-10. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Chủ sở hữu và người vận hành NSS phải báo cáo tiến độ cập nhật CNSA 1.0 và CNSA 2.0 theo trách nhiệm quy định tại NSM-8 và NSM-10. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Tháng 8 năm 2015, Cơ quan An ninh Quốc gia Mỹ (NSA) đã cảnh báo về mối đe dọa từ máy tính lượng tử và khởi xướng việc chuyển đổi sang các thuật toán kháng máy tính lượng tử, viện dẫn những tiến bộ vật lý và công nghệ có thể tạo ra máy tính lượng tử có ý nghĩa mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Kể từ khi Đạo luật Preparedness Act được thông qua, Văn phòng Quản lý và Ngân sách Hoa Kỳ (OMB) đã xây dựng và ban hành hướng dẫn cho các cơ quan hành chính về việc chuyển đổi công nghệ thông tin sang mật mã hậu lượng tử, bao gồm yêu cầu mỗi cơ quan lập danh mục kiểm kê các hệ thống CNTT dễ bị giải mã bởi máy tính lượng tử và báo cáo cho OMB. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Việc NIST công bố các tiêu chuẩn mật mã hậu lượng tử cuối cùng khởi động thời hạn một năm để OMB ban hành thêm hướng dẫn giúp các cơ quan chuẩn bị chuyển đổi dữ liệu sang các tiêu chuẩn mới có khả năng chống lại lượng tử, đồng thời OMB phải báo cáo tiến độ chuyển đổi cho Quốc hội. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Các cơ quan liên bang được kỳ vọng sẽ nhanh chóng bắt đầu chuyển đổi sang mật mã hậu lượng tử ngay sau khi OMB ban hành hướng dẫn tiếp theo, và các nhà thầu CNTT liên bang đã bắt đầu chuẩn bị tích hợp mật mã hậu lượng tử vào sản phẩm của họ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)

**Kế hoạch chuyển đổi mật mã hậu lượng tử ngành tài chính ngân hàng**

- Các yếu tố gây trì hoãn tiến độ chuyển đổi bao gồm đánh giá thấp tác động, hiểu sai mức độ phức tạp của việc di chuyển, và coi mối đe dọa lượng tử chỉ là rủi ro dài hạn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/newsroom/fs-isac-urges-global-coordination-for-migration-to-post-quantum-cryptography-in-financial-services)
- FS-ISAC đã công bố một sách trắng cung cấp thông tin cho các cơ quan quản lý, giám sát và tổ chức tài chính về tầm quan trọng của việc thiết lập lộ trình chuyển đổi toàn cầu sang mật mã hậu lượng tử (PQC) trong ngành tài chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/the-timeline-for-post-quantum-cryptographic-migration)
- Sách trắng về chuyển đổi mật mã hậu lượng tử được viết bởi nhóm chuyên gia từ nhiều tổ chức và quốc gia, bao gồm Nhóm công tác Mật mã Hậu Lượng tử của FS-ISAC, Nhóm công tác Sẵn sàng Lượng tử (QRWG) thuộc Diễn đàn Canada về Khả năng Phục hồi Hạ tầng Số (CFDIR), và Diễn đàn Tài chính An toàn Lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/the-timeline-for-post-quantum-cryptographic-migration)
- Sách trắng của FS-ISAC hướng tới thúc đẩy sự đồng thuận trong ngành tài chính về nhu cầu hành động phối hợp giữa các bên liên quan chính, thống nhất các bước cần thiết để phát triển sự phối hợp đó, và tạo điều kiện hợp tác bằng cách xác định các mối phụ thuộc lẫn nhau cũng như sự phức tạp của quá trình chuyển đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/the-timeline-for-post-quantum-cryptographic-migration)
- Các ngành dịch vụ tài chính, y tế và hạ tầng trọng yếu có thể phải đối mặt với các quy định bắt buộc về mật mã hậu lượng tử sớm hơn các mốc chung. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Báo cáo đồng hành năm 2025 tổng hợp nhận định từ các lãnh đạo ngành tài chính về mức độ sẵn sàng chuyển đổi sang mật mã an toàn lượng tử và các yếu tố ảnh hưởng đến lộ trình này. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Báo cáo dựa trên phỏng vấn chủ yếu với các lãnh đạo tổ chức tài chính, cùng một số đại diện từ cơ quan quản lý, viễn thông và an ninh thông tin tại Canada và toàn cầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Tất cả những người được phỏng vấn đều nhận thức được mối đe dọa lượng tử và cho biết ban lãnh đạo tổ chức của họ đã nắm rõ vấn đề này, đây là thay đổi đáng kể so với báo cáo năm trước. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Tất cả người tham gia khảo sát đều đồng ý rằng các chỉ thị hoặc hành động rõ ràng từ cơ quan quản lý sẽ kích hoạt hành động ngay lập tức từ các tổ chức tài chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Có sự bất đồng về thời điểm cơ quan quản lý sẽ hành động, với các ước tính dao động từ một đến năm năm. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Đạo luật DORA của Liên minh Châu Âu yêu cầu các tổ chức tài chính xác định và giảm thiểu rủi ro ICT, bao gồm các điều khoản cụ thể về khả năng phục hồi mật mã và giám sát các tiến bộ trong mối đe dọa điện toán lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Nền tảng mật mã của hầu hết các tài sản số (ví dụ ECDSA cho Bitcoin và Ethereum) dễ bị tấn công bởi lượng tử, đe dọa trực tiếp đến tính toàn vẹn thị trường, tài sản nhà đầu tư và sự ổn định vận hành của các bên lưu ký và sàn giao dịch. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Chiến lược HNDL là mối đe dọa nghiêm trọng khi các đối thủ chủ động thu thập dữ liệu tài chính được mã hóa ngay từ hôm nay với ý định giải mã trong tương lai bằng máy tính lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Các ngành như tài chính, y tế, viễn thông và năng lượng có thể đối mặt áp lực pháp lý và vận hành ngày càng tăng trong việc áp dụng mật mã hậu lượng tử, do các nhà cung cấp chuỗi cung ứng cũng phải chứng minh sự sẵn sàng với tiêu chuẩn này. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact)
- Trong ngành tài chính, các nền tảng phức tạp và sự phụ thuộc lớn vào bên thứ ba làm tăng mức độ phơi nhiễm rủi ro mật mã; trì hoãn hành động sẽ làm tăng chi phí, gián đoạn vận hành và mất niềm tin. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Các chuyên gia, tổ chức thiết lập tiêu chuẩn và hiệp hội ngành trên nhiều khu vực pháp lý đều nhấn mạnh việc chuẩn bị sớm và thực thi theo giai đoạn, với khuyến nghị chung là đạt trạng thái sẵn sàng lượng tử trên toàn hệ thống vào năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Cơ quan Giám sát Tài chính Canada (OSFI) đã chia lộ trình chuyển đổi mật mã hậu lượng tử thành các giai đoạn bao gồm: xây dựng năng lực nhận thức, kiểm kê tài sản mật mã, đánh giá rủi ro và lập kế hoạch, thực thi chuyển đổi, cùng kiểm thử và xác thực. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Khi đánh giá rủi ro để lập kế hoạch chuyển đổi PQC, các tổ chức tài chính cần xem xét tác động tiềm ẩn lên công nghệ và an ninh mạng, bao gồm cả nguy cơ bị tấn công theo kiểu "thu thập ngay, giải mã sau". — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Nhóm chuyên gia mạng G7 trong lộ trình tháng 1 năm 2026 cho ngành tài chính lưu ý rằng các tổ chức tài chính thường phụ thuộc nhiều vào sản phẩm công nghệ, nhà cung cấp và bên thứ ba, đồng thời việc tiếp cận lộ trình chi tiết của nhà cung cấp là quan trọng để lập kế hoạch chuyển đổi hiệu quả. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- Ngân hàng Thanh toán Quốc tế (BIS) khuyến nghị phát triển một danh mục kiểm kê mật mã toàn diện và sử dụng khám phá tự động trên cả môi trường tại chỗ và đám mây. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- Sách trắng do HKMA hỗ trợ khuyến nghị các ngân hàng nên tham gia sớm với các nhà cung cấp quan trọng và đưa kế hoạch cũng như cam kết sẵn sàng hậu lượng tử của họ vào các quyết định ký hợp đồng. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- Hướng dẫn của FS-ISAC cho ngành tài chính khuyến nghị đánh giá các sản phẩm của bên thứ ba bằng cách xác định xem việc áp dụng PQC có yêu cầu thay đổi phần cứng hay kiến trúc không, sản phẩm sẽ hỗ trợ khả năng linh hoạt mật mã như thế nào và nhà cung cấp sẽ đưa ra hướng dẫn chuyển đổi gì. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- FS-ISAC coi khả năng linh hoạt mật mã (crypto-agility) là một chiến lược dài hạn gắn liền với tính liên tục kinh doanh, nhằm đảm bảo tổ chức vẫn có thể hoạt động nếu mật mã hiện tại bị suy yếu hoặc phá vỡ. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- FS-ISAC khuyến nghị xác thực các giải pháp kháng lượng tử trong môi trường được kiểm soát, đo lường tác động hiệu suất, chạy kiểm tra hồi quy và bắt đầu chuyển đổi từ các hệ thống không quan trọng trước khi chuyển sang các khu vực quan trọng hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- Các doanh nghiệp nắm giữ dữ liệu mã hóa có giá trị lâu dài cần đánh giá tốc độ triển khai mã hóa hậu lượng tử, vì rủi ro trách nhiệm pháp lý và thiệt hại uy tín gần như chắc chắn sẽ tăng lên khi các tiêu chuẩn NIST đã có sẵn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Quy định DORA áp dụng cho các thực thể tài chính EU như ngân hàng, công ty bảo hiểm, công ty đầu tư, nhà cung cấp dịch vụ thanh toán/tiền mã hóa và hạ tầng thị trường, có hiệu lực ràng buộc từ ngày 17 tháng 1 năm 2025. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Tiêu chuẩn kỹ thuật quy định (RTS) của DORA yêu cầu dữ liệu truyền tải phải được mã hóa và phải có kế hoạch bằng văn bản để cập nhật mật mã khi ngành phân tích mật mã phát triển. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)

**Hướng dẫn chuyển đổi mật mã hậu lượng tử của Ban Cơ yếu Chính phủ**

- Ban Cơ yếu Chính phủ đã xây dựng Đề án "Phát triển hệ thống mật mã kháng lượng tử giai đoạn 2026-2035" và trình Thủ tướng phê duyệt. — EEC 1.0 ⚠, 1 nguồn: [1](https://bcy.gov.vn/phat-trien-khoa-hoc-cong-nghe-doi-moi-sang-tao-va-chuyen-doi-so/de-an-phat-trien-he-thong-mat-ma-khang-luong-tu-giai-doan-2026-2035-929229)

**Dự báo thời điểm xuất hiện máy tính lượng tử đe dọa mật mã (CRQC)**

- Máy tính lượng tử đe dọa an ninh của các hệ mật khóa công khai đang được triển khai rộng rãi hiện nay, bao gồm chữ ký ECDSA, RSA và thiết lập khóa Diffie-Hellman, RSA. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- FS-ISAC sử dụng Định lý Mosca để minh họa rủi ro: nếu thời gian cần bảo vệ dữ liệu cộng với thời gian chuyển đổi mật mã vượt quá thời gian đến khi máy tính lượng tử mạnh xuất hiện thì dữ liệu sẽ gặp nguy hiểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/quantum-policy/fs-isac-pqc-migration)
- Chưa ai biết chính xác khi nào máy tính lượng tử có ý nghĩa về mặt mật mã sẽ được chế tạo, nhưng các ước tính đang thu hẹp dần, do đó FS-ISAC khuyến nghị thời điểm an toàn để bắt đầu chuyển đổi là ngay bây giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/quantum-policy/fs-isac-pqc-migration)
- Theo định lý Mosca, nếu thời gian cần bảo vệ dữ liệu cộng với thời gian chuyển đổi lớn hơn thời gian còn lại trước khi máy tính lượng tử xuất hiện, tổ chức cần bắt đầu di chuyển ngay lập tức. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Kẻ tấn công đang thu thập dữ liệu mã hóa ngay từ bây giờ với kỳ vọng sẽ giải mã được khi máy tính lượng tử ra đời, khiến dữ liệu nhạy cảm có vòng đời trên 10 năm đã gặp rủi ro. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Ước tính tài nguyên cần thiết để phá vỡ RSA-2048 đã giảm mạnh từ khoảng 20 triệu qubit nhiễu (năm 2019) xuống dưới 1 triệu qubit nhiễu (ước tính năm 2025). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Máy tính lượng tử có liên quan đến mật mã (CRQC) cần hàng nghìn qubit logic chịu lỗi, được hỗ trợ bởi hàng triệu qubit vật lý, để chạy thuật toán Shor nhằm phá vỡ các hệ thống khóa công khai phổ biến như RSA và ECC. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Các thiết bị lượng tử hiện tại vẫn ở kỷ nguyên NISQ và chưa thể đe dọa mật mã cổ điển, nhưng lộ trình ngành dự báo CRQC sẽ xuất hiện trong một đến hai thập kỷ tới, tạo ra rủi ro "thu thập bây giờ, giải mã sau" cho dữ liệu bị đánh cắp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Kể từ những năm 1980, các ước tính hàng năm luôn cho rằng CRQC còn cách khoảng 15 năm nữa mới xuất hiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Bất đẳng thức Mosca chỉ ra rằng dữ liệu an toàn chừng nào tổng thời gian bảo mật yêu cầu của dữ liệu cộng với thời gian chuyển đổi nhỏ hơn thời gian phát triển được CRQC. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Các thiết bị lượng tử hiện tại thuộc kỷ nguyên NISQ chỉ có từ vài chục đến vài trăm qubit với tỷ lệ lỗi cao, chưa có khả năng chịu lỗi nên không thể phá vỡ RSA hay các hệ mật mã khác; trong khi đó một CRQC sẽ có hàng nghìn qubit hiệu dụng đã được sửa lỗi và tỷ lệ lỗi thấp. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/post-quantum/crqc)
- RSA, Diffie-Hellman và ECC — được sử dụng rộng rãi trong SSL/TLS, VPN, SSH, tiền mã hóa — sẽ không còn an toàn khi một CRQC có thể chạy thuật toán Shor trên các khóa có kích thước thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/post-quantum/crqc)
- Thuật toán Grover cung cấp tốc độ tăng bậc hai cho tấn công vét cạn, làm giảm một nửa độ dài khóa hiệu dụng của mật mã đối xứng; ví dụ AES-128 chỉ còn mức an ninh khoảng 64-bit trước CRQC (không an toàn), trong khi AES-256 giảm xuống khoảng 128-bit (vẫn an toàn). — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/post-quantum/crqc)
- Sự xuất hiện của CRQC chủ yếu đe dọa mật mã khóa công khai nên trọng tâm là thay thế các thuật toán này, trong khi mật mã đối xứng chỉ cần điều chỉnh nhỏ như chuyển sang AES-256, SHA-384/512 thay vì thay thế hoàn toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/post-quantum/crqc)
- Báo cáo khảo sát 32 chuyên gia toàn cầu từ giới học thuật và công nghiệp để đánh giá rủi ro mạng do phân tích mật mã lượng tử gây ra, nhằm cung cấp góc nhìn về thời điểm xuất hiện mối đe dọa lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.quintessencelabs.com/hubfs/PDFs/Global-Risk-Institute-Quantum-Threat-Timeline-Report-2024.pdf)
- Theo bất đẳng thức Mosca, nếu mốc thời gian đe dọa lượng tử ngắn hơn tổng thời gian bảo mật dữ liệu cộng với thời gian di chuyển hệ thống, các tổ chức có thể không kịp bảo vệ tài sản khỏi các cuộc tấn công bằng lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.quintessencelabs.com/hubfs/PDFs/Global-Risk-Institute-Quantum-Threat-Timeline-Report-2024.pdf)
- Báo cáo Đánh giá Mối đe dọa Lượng tử 2025 dựa trên đánh giá của 26 chuyên gia điện toán lượng tử toàn cầu về tốc độ phát triển lượng tử và tác động tiềm tàng đối với các hệ thống mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025)
- Lộ trình mối đe dọa lượng tử đang bị rút ngắn nhờ những tiến bộ đáng kể gần đây trong sửa lỗi lượng tử và lưu trữ qubit logic. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025)
- Báo cáo Quantum Threat Timeline 2024 của GRI và evolutionQ, tổng hợp ý kiến từ 32 chuyên gia toàn cầu, cho thấy mối đe dọa từ máy tính lượng tử đối với an ninh mạng có thể đến gần hơn so với dự đoán trước đây. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/2024-quantum-threat-timeline-report)
- Trong tương lai, máy tính lượng tử sẽ đủ mạnh để phá vỡ các giao thức mã hóa tiêu chuẩn, gây ra rủi ro bảo mật đáng kể cho các tổ chức không cập nhật hệ thống mật mã để chống lại tấn công lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/2024-quantum-threat-timeline-report)
- Các chuyên gia cho rằng lộ trình đe dọa từ máy tính lượng tử đã được đẩy nhanh so với các báo cáo trước đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b)
- Máy tính lượng tử cuối cùng sẽ đủ mạnh và ổn định để phá vỡ các thuật toán mật mã đang làm nền tảng cho các giao thức an ninh mạng hiện tại. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b)
- Các chuyên gia ước tính xác suất xuất hiện máy tính lượng tử có khả năng phá vỡ RSA 2048 vào năm 2034 nằm trong khoảng 17-34%, dù vẫn còn nhiều bất định. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Các ước tính của chuyên gia về thời điểm phát triển máy tính lượng tử có ý nghĩa mật mã khác nhau đáng kể, với các khoảng xác suất thay vì ngày cụ thể đại diện cho sự đồng thuận khoa học hiện tại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Nhu cầu bảo vệ chống lại máy tính lượng tử có khả năng phân tích mật mã (CRQC) đã được ghi nhận rõ, bắt đầu từ giữa thập niên 1990 khi Peter Shor phát hiện CRQC sẽ phá vỡ các hệ thống khóa công khai đang được sử dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Tiến bộ liên tục trong nghiên cứu điện toán lượng tử từ giới học thuật, công nghiệp và một số chính phủ cho thấy tầm nhìn về điện toán lượng tử cuối cùng sẽ trở thành hiện thực, do đó cần lên kế hoạch chuyển đổi sang thuật toán kháng lượng tử ngay từ bây giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Máy tính lượng tử có khả năng phá mã (CRQC) là mối đe dọa thực sự đối với mã hóa bảo vệ hồ sơ tài chính, dữ liệu khách hàng và tài sản quan trọng, tạo ra rủi ro toàn hệ thống cho ngành tài chính do mật mã được nhúng sâu trong hạ tầng số. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Tiến bộ nhanh chóng hướng tới các bộ xử lý lượng tử sửa lỗi và cạnh tranh gay gắt giữa các nhà phát triển siêu dẫn hàng đầu đã làm gia tăng rủi ro lượng tử trong năm qua. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Máy tính lượng tử có khả năng phá mã (CRQC) hiện chưa hoạt động, nhưng việc chuẩn bị chuyển đổi mất nhiều năm do các hệ thống liên kết phức tạp, lộ trình CRQC không chắc chắn và tiêu chuẩn đang thay đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Dù máy tính lượng tử mật mã chưa xuất hiện, vẫn cần hành động ngay đối với các ứng dụng xử lý thông tin có thời gian bảo mật dài và yêu cầu an ninh cao, vì nguy cơ dữ liệu bị thu thập trước và giải mã sau bằng máy tính lượng tử trong tương lai. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Trong khảo sát, một nửa số người trả lời (13/26) đánh giá xác suất CRQC xuất hiện trong 10 năm là khoảng 50% hoặc cao hơn, và 73% (19/26) đánh giá trên 5%. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/security-pqc/quantum-threat-timeline-report-2025)
- Ước tính lạc quan trung bình về việc có CRQC trong 10 năm đã tăng vọt từ 34% năm 2024 lên 49% năm 2025, mức tăng 15 điểm phần trăm chỉ trong một năm. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/security-pqc/quantum-threat-timeline-report-2025)
- Đa số chuyên gia tham gia khảo sát cho rằng các nỗ lực nghiên cứu ngầm (do nhà nước, công ty hoạt động ẩn danh hoặc tác nhân xấu thực hiện) có thể đẩy nhanh mốc thời gian đe dọa lượng tử thêm hai năm hoặc hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/security-pqc/quantum-threat-timeline-report-2025)
- Ước tính chi phí qubit vật lý để phá vỡ RSA-2048 đã giảm từ khoảng 20 triệu xuống dưới 1 triệu nhờ các thuật toán tốt hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Phần lớn các chuyên gia được khảo sát cho rằng có xác suất đáng kể một máy tính lượng tử liên quan đến mật mã sẽ xuất hiện trong vòng một thập kỷ, tập trung vào giai đoạn 2030–2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Mối đe dọa "thu thập ngay, giải mã sau" đang hiện hữu vì đối thủ có thể lưu trữ dữ liệu mã hóa hôm nay và giải mã khi CRQC xuất hiện, khiến các bí mật dài hạn gặp rủi ro ngay lập tức. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Mã hóa đối xứng như AES ít bị ảnh hưởng hơn vì tấn công lượng tử tốt nhất chỉ làm giảm một nửa độ dài khóa, do đó AES-256 vẫn an toàn trước lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Lộ trình của IBM hướng tới máy Starling với khoảng 200 qubit logic vào năm 2029 và các hệ thống sửa lỗi lớn hơn vào đầu những năm 2030, nhưng vẫn chưa đạt mức CRQC vì phá RSA-2048 cần hàng nghìn qubit logic. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- IonQ đặt mục tiêu đạt hàng nghìn qubit logic vào đầu những năm 2030, điều này có thể đưa việc phá mã vào tầm với nếu duy trì được độ trung thực và khả năng kết nối ở quy mô lớn. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Máy tính lượng tử hiện tại chưa đủ độ trưởng thành để sử dụng trong sản xuất cho các bài toán quy mô lớn và chưa được cho là gây ra rủi ro an ninh. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Các phương pháp gần đúng mới không có khả năng làm thay đổi tài nguyên cần thiết cho việc phân tích mật mã áp dụng lên các hệ mật đang được sử dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Các thuật toán phân tích mật mã hiện tại yêu cầu mạch lượng tử có kích thước vượt quá khả năng của máy tính lượng tử hiện tại và tương lai gần, và sẽ cần đến sửa lỗi lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Có kỳ vọng đáng tin cậy rằng máy tính lượng tử sẽ thực hiện được các phép toán có tác động kinh tế trước khi chúng có khả năng thực hiện các phép toán liên quan đến mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Nếu máy tính lượng tử mở rộng quy mô nhanh hơn thời gian các tổ chức có thể chuyển đổi sang hệ thống mật mã hậu lượng tử, thì rủi ro là rất lớn; ngược lại nếu chậm hơn thì rủi ro nhỏ hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Nhiều lộ trình của các công ty dự kiến sửa lỗi lượng tử sẽ khả dụng vào cuối thập kỷ này, nhưng các máy tính lượng tử được hình dung trong các lộ trình đó vẫn chưa hữu ích cho việc phân tích mật mã dựa trên những gì hiện đã biết về tài nguyên cần thiết. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Các chuyên gia đánh giá điện toán lượng tử có thể làm suy giảm độ an toàn của nhiều thuật toán bảo mật. — EEC 1.0 ⚠, 1 nguồn: [1](https://vnexpress.net/viet-nam-chuan-bi-cho-ky-nguyen-mat-ma-hau-luong-tu-5100045.html)
- Nếu các máy tính lượng tử quy mô lớn được chế tạo, chúng sẽ có khả năng phá vỡ nhiều hệ mật khóa công khai đang được sử dụng, gây tổn hại nghiêm trọng đến tính bảo mật và toàn vẹn của truyền thông số. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Dữ liệu hiện tại dù kẻ xấu chưa thể giải mã vẫn có nguy cơ bị giải mã trong tương lai để khai thác thông tin hữu ích, theo chiến thuật mà hacker gọi là 'thu thập bây giờ, giải mã sau'. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Dữ liệu bị chặn trên các liên kết mạng hiện nay có thể được lưu trữ và giải mã ngược lại sau này khi một máy tính lượng tử có liên quan đến mật mã (CRQC) xuất hiện, tạo ra rủi ro 'thu thập ngay, giải mã sau'. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)

**Hướng dẫn chuyển đổi mật mã hậu lượng tử của ETSI và ENISA**

- Hướng dẫn quốc gia của Đức nhắm đến các cơ quan chính phủ liên bang, bang, địa phương cũng như các tổ chức, doanh nghiệp bao gồm cả đơn vị vận hành hạ tầng trọng yếu. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- Lộ trình khuyến nghị các hệ thống có rủi ro cao phải hoàn tất chuyển đổi sang phương pháp an toàn lượng tử chậm nhất vào cuối năm 2030, và toàn bộ quá trình chuyển đổi cần được hoàn thành phần lớn vào năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- Các biện pháp được khuyến nghị bao gồm thiết lập trách nhiệm rõ ràng và thời hạn bắt buộc cho việc chuyển đổi, đánh giá rủi ro lượng tử một cách hệ thống, và sự tham gia sớm của các nhà sản xuất cùng chuỗi cung ứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- Hướng dẫn nhấn mạnh tầm quan trọng của tính linh hoạt mật mã (cryptoagility), cho phép thay thế nhanh chóng và có kiểm soát các quy trình hoặc thiết lập mật mã khi có thông tin mới hoặc tình huống đe dọa thay đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- Trí tuệ nhân tạo đang làm tăng tốc độ nghiên cứu bảo mật và đẩy nhanh các phương thức tấn công vào quy trình mật mã, khiến tính linh hoạt mật mã càng trở nên quan trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- BSI hoan nghênh các hoạt động tiêu chuẩn hóa mật mã hậu lượng tử của NIST, coi đây là yếu tố thúc đẩy đáng kể nghiên cứu về thuật toán kháng lượng tử, và BSI đang theo dõi sát sao các diễn biến này trong mạng lưới quốc tế về mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Theo quan điểm của BSI, câu hỏi "liệu" hay "khi nào" có máy tính lượng tử không còn là trọng tâm, vì mật mã hậu lượng tử sẽ trở thành tiêu chuẩn trong dài hạn; các tổ chức cần bắt đầu xem xét sớm và liên tục việc chuyển đổi sang thuật toán kháng lượng tử trong khuôn khổ quản lý rủi ro. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- BSI khuyến nghị áp dụng nguyên tắc "cryptoagility" (linh hoạt mật mã) làm tiêu chí thiết kế cho sản phẩm mới, giúp dễ dàng thay thế thuật toán khi có tiêu chuẩn mới hoặc khi thuật toán cũ không còn đảm bảo an toàn trước máy tính lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- BSI khuyến nghị sử dụng khóa đối xứng dài 256 bit cho các ứng dụng mới cần bảo vệ dữ liệu dài hạn nhằm giảm thiểu nguy cơ tấn công bằng thuật toán tìm kiếm Grover của máy tính lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Ủy ban Châu Âu đã thông qua Khuyến nghị (EU) 2024/1101 vào ngày 11 tháng 4 năm 2024, yêu cầu các Quốc gia Thành viên phối hợp chuyển đổi sang mật mã hậu lượng tử thay vì tự di chuyển độc lập. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Nhóm Hợp tác NIS đã công bố Lộ trình Triển khai Phối hợp vào tháng 6 năm 2025 với ba mốc thời gian cụ thể hướng tới các Quốc gia Thành viên và các nhà vận hành hạ tầng quan trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Vào tháng 1 năm 2026, Ủy ban Châu Âu đề xuất sửa đổi NIS2 để thêm điều khoản mới yêu cầu các Quốc gia Thành viên đưa chính sách chuyển đổi mật mã hậu lượng tử vào chiến lược an ninh mạng quốc gia. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Đến ngày 31 tháng 12 năm 2026, các Quốc gia Thành viên phải hoàn thành kế hoạch triển khai PQC quốc gia bao gồm nhận diện các bên liên quan, lập bản đồ phụ thuộc mật mã, phân tích rủi ro lượng tử, đánh giá chuỗi cung ứng và kiểm kê mật mã; đồng thời bắt đầu các dự án thí điểm cho các trường hợp sử dụng rủi ro cao và trung bình. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Đến ngày 31 tháng 12 năm 2030, quá trình chuyển đổi PQC phải hoàn tất đối với các trường hợp sử dụng rủi ro cao, và khả năng linh hoạt mật mã (crypto-agility) trở thành yêu cầu mặc định cho các sản phẩm mới theo Đạo luật Phục hồi Không gian mạng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Đến ngày 31 tháng 12 năm 2035, việc di chuyển phải hoàn tất cho các trường hợp sử dụng rủi ro trung bình và cơ bản hoàn tất cho các trường hợp rủi ro thấp ở những nơi khả thi về kỹ thuật và kinh tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Đạo luật Phục hồi Không gian mạng (Cyber Resilience Act) áp dụng cho các nhà sản xuất sản phẩm phần cứng/phần mềm bán tại EU, yêu cầu bảo mật theo thiết kế và khả năng linh hoạt mật mã cho các sản phẩm có vòng đời dài, được triển khai theo từng giai đoạn đến năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)

## Nguồn

1. **NIST Post-Quantum Cryptography Standards: Complete Guide to FIPS 203, 204, 205 | QRAMM** · <https://qramm.org/learn/nist-pqc-standards.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [2], [3] — nhóm này tính là một xác nhận, không phải nhiều.
2. **NIST Post-Quantum Cryptography Update** · <https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [1], [3], [9] — nhóm này tính là một xác nhận, không phải nhiều.
3. **Động thái của Hoa Kỳ về mật mã hậu lượng tử** · <https://antoanthongtin.vn/tin/dong-thai-cua-hoa-ky-ve-mat-ma-hau-luong-tu>
   - chưa phân loại · đăng 2025-08-27 · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [1], [2] — nhóm này tính là một xác nhận, không phải nhiều.
4. **Post-Quantum Cryptography Now Has Deadlines · OpenSSL Corporation** · <https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
5. **Quantum Threat Timeline 2025: Executive Perspectives on Barriers to Action - Global Risk Institute** · <https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
6. **Quantum Computing Threat Timeline: When Will Quantum Computers Break Encryption? | QRAMM** · <https://qramm.org/learn/quantum-threat-timeline.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
7. **Post-Quantum Cryptography for Banks | QuantumGate** · <https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
8. **CRQC Timelines: When Will Quantum Break Encryption?** · <https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
9. **[PDF] M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf** · <https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [2], [10] — nhóm này tính là một xác nhận, không phải nhiều.
10. **White House begins transition to post-quantum cryptography for federal agencies, conducts inventory of cryptographic systems - Industrial Cyber** · <https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [9] — nhóm này tính là một xác nhận, không phải nhiều.
11. **Quantum Security Deadlines are Here - What Happens Next?** · <https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact>
   - chưa phân loại · đăng 2026-05-08 · lấy qua API tìm kiếm · đã lấy được toàn văn
12. **CSA_CNSA_2.0_ALGORITHMS.PDF** · <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
13. **FS-ISAC’s New Roadmap for Post-Quantum Migration in Finance** · <https://postquantum.com/quantum-policy/fs-isac-pqc-migration>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
14. **FS-ISAC Urges Global Coordination for Migration to Post-Quantum Cryptography in Financial Services** · <https://www.fsisac.com/newsroom/fs-isac-urges-global-coordination-for-migration-to-post-quantum-cryptography-in-financial-services>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
15. **Ban Cơ yếu Chính phủ công bố 3 dự thảo tiêu chuẩn quốc ...** · <https://tuoitre.vn/lam-chu-cong-nghe-loi-mat-ma-ban-co-yeu-chinh-phu-cong-bo-3-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-10026101711493724.htm>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
16. **Hội thảo "Công bố 03 dự thảo tiêu chuẩn quốc gia về mật ...** · <https://bcy.gov.vn/tin-tuc-su-kien/hoi-thao-cong-bo-03-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-929349>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [18] — nhóm này tính là một xác nhận, không phải nhiều.
17. **Chặn nguy cơ máy tính lượng tử phá vỡ mật mã, đe dọa bí ...** · <https://thanhnien.vn/chan-nguy-co-may-tinh-luong-tu-pha-vo-mat-ma-de-doa-bi-mat-quoc-gia-185261017175735263.htm>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
18. **Công bố 3 dự thảo tiêu chuẩn quốc gia về mật mã hậu ...** · <https://baochinhphu.vn/cong-bo-3-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-102261017123102369.htm>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [16] — nhóm này tính là một xác nhận, không phải nhiều.
19. **Làm chủ công nghệ lõi mật mã: Ban Cơ yếu Chính phủ ...** · <https://baomoi.com/lam-chu-cong-nghe-loi-mat-ma-ban-co-yeu-chinh-phu-cong-bo-3-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-c56290945.epi>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
20. **Ban Cơ yếu Chính phủ công bố 3 dự thảo tiêu chuẩn quốc ...** · <https://vov1.vov.vn/khoa-hoc-cong-nghe/tin-khoa-hoc-cong-nghe/ban-co-yeu-chinh-phu-cong-bo-3-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-137282.vov>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
21. **Germany Publishes National Post-Quantum Cryptography Migration Guideline** · <https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline>
   - chưa phân loại · đăng 2026-10-16 · lấy qua API tìm kiếm · đã lấy được toàn văn
22. **Việt Nam chuẩn bị cho kỷ nguyên mật mã hậu lượng tử** · <https://vnexpress.net/viet-nam-chuan-bi-cho-ky-nguyen-mat-ma-hau-luong-tu-5100045.html>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
23. **Hội thảo Giới thiệu thuật toán chữ ký số kháng lượng tử VN ...** · <https://bcy.gov.vn/tin-tuc-su-kien/hoi-thao-gioi-thieu-thuat-toan-chu-ky-so-khang-luong-tu-vn-pqsign-cua-ban-co-yeu-chinh-phu-va-le-929103>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
24. **Cryptographically Relevant Quantum Computers (CRQCs)** · <https://postquantum.com/post-quantum/crqc>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
25. **Quantum Threat Timeline Research Report 2025 - Publication** · <https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
26. **Quantum Threat Timeline Report 2025 - Global Risk Institute** · <https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
27. **Quantum Threat Timeline Report 2025: Record Predictions, But Can the Survey Keep Up?** · <https://postquantum.com/security-pqc/quantum-threat-timeline-report-2025>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
28. **Cryptographically Relevant Quantum Computer: Complete 2026 Guide** · <https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
29. **Quantum-Readiness: Migration to Post-Quantum Cryptography · Homeland Security & Defense Library** · <https://www.hsdl.org/document/881410>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
30. **ENISA PQC Webinars - How is Estonia approaching the Post-Quantum Cryptography transition? | ENISA** · <https://www.enisa.europa.eu/events/enisa-pqc-webinars-how-is-estonia-approaching-the-post-quantum-cryptography-transition>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
31. **Quantum Threat TImeline Report 2024** · <https://www.quintessencelabs.com/hubfs/PDFs/Global-Risk-Institute-Quantum-Threat-Timeline-Report-2024.pdf>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn

## Phụ lục — cách đo độ độc lập của bằng chứng

Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói cùng nội dung bằng lời thường.

Trong danh sách trích dẫn, các nguồn nối bằng `≡` thuộc **cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. Ví dụ `[1≡2≡3][4]` = 4 nguồn nhưng chỉ 2 bằng chứng hữu hiệu.

| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `d2e98691` | 3 | 1.14 ⚠ | 0.38 | 0.07 | 1 | `cluster_design_effect` |
| 3 | `58e2dc1d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 4 | `1c679d98` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 7 | `1d55171c` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 8 | `70d8df12` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 9 | `d05d059c` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 5 | `56817284` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 6 | `d4e8852b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d92a2dc6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0ab7a507` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1c28f508` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5f620a3f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `24140672` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1d234f37` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bd337f89` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 10 | `5ea1c7cd` | 2 | 1.02 ⚠ | 0.51 | 0.02 | 1 | `cluster_design_effect` |
| — | `c5ddd329` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `86b42f94` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `92a83e4e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 27 | `631b5370` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `3c196c05` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2e8b1432` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `afd8f976` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3dbb4594` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `220468db` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `438a8249` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 14 | `8ea6fb10` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7dbecd77` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 15 | `d4a97186` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 16 | `eb67e611` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 17 | `98aa8ced` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 18 | `99910eb2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 19 | `db2dd17d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1112f01a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b8284a24` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `38be659c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `abb3e211` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 20 | `6ecda899` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 22 | `9d30f51b` | 4 | 3.01 | 0.75 | 0.67 | 3 | `cluster_design_effect` |
| 28 | `11c6582f` | 4 | 4.00 | 1.00 | 1.00 | 4 | `cluster_design_effect` |
| 29 | `0db5981d` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 30 | `a2a1f935` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `55397d4a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ab239f79` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aced98bd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e5834ba7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6fe8e2f0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `631a9d75` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `70cbb5d0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d291f7c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `12252d90` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3e792fa3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bf30cc6e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 31 | `8bf9fea5` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `e5b50358` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0846e1c1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5580a6b2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `95cb82fb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `557cc46b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `51307768` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f185209d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2befb4c8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `583e3df3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a9c235e8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 33 | `b7cf08fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `92ade6f0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 34 | `6f0f98c4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 35 | `3ff569df` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ed79df09` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 32 | `d97a99c2` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `792757ab` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `8524a4ab` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 11 | `3c5612ee` | 2 | 1.02 ⚠ | 0.51 | 0.02 | 1 | `cluster_design_effect` |
| — | `ad74fb00` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 2 | `b3a75e1c` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `fd940489` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `35621a9e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f50ec0aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9ff7ad87` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `79c4e2cd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bf0496dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 36 | `bf004d49` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `44b9d029` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8aa5fdad` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1587487a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8dc91d79` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 38 | `d6d5dfb1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `941a36ae` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d5f7c504` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8c84f64b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4375d8c9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `93b79954` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 39 | `7d82be93` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2adac529` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5a308ae6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `37b829bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c6b8479c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `42016d53` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `881f9f56` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b56b0fab` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f4cb67f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d3f41bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `37388182` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c15832ff` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `909992bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e3ccfd1b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9415afd2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fc42742d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8beddbf2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `41a9f9aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3a60f4cf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1bec73fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4798d58e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1dc333e0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6a6a5069` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 23 | `ed2a2f7e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2666c890` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ee95715b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 13 | `d5ce32df` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `f324a2e9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `58296d0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 37 | `554fc950` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8524d738` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c8af220d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8e374d7f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bc028dd3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `31a440c9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `819650fa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `326d4e4e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0248bb0f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `448ed8f1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aafd2fe6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `58992f3a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `19727bf4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ee83859e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `92b05db3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bc30186b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `50f479cf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `15e9d0d2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1f84c941` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `926db60e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7080eaec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 24 | `8d27eef7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e2a705ef` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `176e91c6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `43e204be` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `608ddf82` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6580d3dd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `57ee834b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `25a9e5c4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ad1bc6b7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bcc1d7ae` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `444fe45a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c882c131` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `47340d80` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `85f7f54d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `79e1eb80` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `51b716b7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `96dacc5b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e82fef37` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ac5ffb8b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `696b3e30` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d3c6e105` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `84688830` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `121b237c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4f28dcb2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8bf723f1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a2b3dbc0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 25 | `a4f28d1d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `170489a0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `73a65920` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7046bebb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e121450b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9224b9a4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5e047949` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fb759e92` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5f4de20c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `75718949` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bcc559ee` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `716c1502` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `865ed23e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9ca36a2e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `67cfafd1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 26 | `140277e6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a9fa3f23` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1abbc267` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `facd5f4a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bc4fcfbf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `467d58f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5950b7af` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0f1b34bd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d3203a2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `52c1b3d5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f35e7741` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `35837012` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |

Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi trừ phần phụ thuộc; `EIR` = EEC/n. Nhận định có `EEC` < 3 bị đánh dấu ⚠ vì thực tế dựa trên chưa tới 3 nguồn độc lập.

### Phân rã cụm phụ thuộc

Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ thuộc trung bình trong cụm.

- Nhận định 1 (`d2e98691`), 1 cụm / 3 bằng chứng:
  - 3 bằng chứng, w̄ = 0.81, đại diện `00bf80d7` — nối bởi `cross_lingual_equivalence`×2, `near_duplicate_same_language`
- Nhận định 3 (`58e2dc1d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `431c2210`
- Nhận định 4 (`1c679d98`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `97309736`
- Nhận định 7 (`1d55171c`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c9421124`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6ec0e964`
- Nhận định 8 (`70d8df12`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `424703d0`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fd168a43`
- Nhận định 9 (`d05d059c`), 3 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `09029196`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d4487022`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0a670578`
- Nhận định 5 (`56817284`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c767e342`
- Nhận định 6 (`d4e8852b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `86208aa7`
- Nhận định (không có trong báo cáo) (`d92a2dc6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d39c6875`
- Nhận định (không có trong báo cáo) (`0ab7a507`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a613fbca`
- Nhận định (không có trong báo cáo) (`1c28f508`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `37d736a2`
- Nhận định (không có trong báo cáo) (`5f620a3f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `549172be`
- Nhận định (không có trong báo cáo) (`24140672`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e5d6b1b2`
- Nhận định (không có trong báo cáo) (`1d234f37`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `04fea9e3`
- Nhận định (không có trong báo cáo) (`bd337f89`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7ddb4fa9`
- Nhận định 10 (`5ea1c7cd`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.95, đại diện `4bf6e674` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`c5ddd329`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `72b6809b`
- Nhận định (không có trong báo cáo) (`86b42f94`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ee687423`
- Nhận định (không có trong báo cáo) (`92a83e4e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a7b8fc74`
- Nhận định 27 (`631b5370`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e181ba9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `7440f344`
- Nhận định (không có trong báo cáo) (`3c196c05`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b02be3fc`
- Nhận định (không có trong báo cáo) (`2e8b1432`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `09f01c67`
- Nhận định (không có trong báo cáo) (`afd8f976`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `77e8ef58`
- Nhận định (không có trong báo cáo) (`3dbb4594`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `767ac816`
- Nhận định (không có trong báo cáo) (`220468db`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9611fc3`
- Nhận định (không có trong báo cáo) (`438a8249`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `efd3f838`
- Nhận định 14 (`8ea6fb10`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e319776`
- Nhận định (không có trong báo cáo) (`7dbecd77`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e2677f05`
- Nhận định 15 (`d4a97186`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `73806d08`
- Nhận định 16 (`eb67e611`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc37bbb3`
- Nhận định 17 (`98aa8ced`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7fb90d5a`
- Nhận định 18 (`99910eb2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9f76124`
- Nhận định 19 (`db2dd17d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `030a03ac`
- Nhận định (không có trong báo cáo) (`1112f01a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `59c07cad`
- Nhận định (không có trong báo cáo) (`b8284a24`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2d876420`
- Nhận định (không có trong báo cáo) (`38be659c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4251acca`
- Nhận định (không có trong báo cáo) (`abb3e211`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a5cb75b3`
- Nhận định 20 (`6ecda899`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0122913a`
- Nhận định 22 (`9d30f51b`), 3 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7124c9c7`
  - 2 bằng chứng, w̄ = 0.97, đại diện `d20e5a2e` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `111e8c53`
- Nhận định 28 (`11c6582f`), 4 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `22130325`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f37326e2`
  - 1 bằng chứng, w̄ = 0.00, đại diện `8eaaa7fd`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d0f9ec68`
- Nhận định 29 (`0db5981d`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9edece40`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d1821948`
- Nhận định 30 (`a2a1f935`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c02c90f7`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ec1af838`
- Nhận định (không có trong báo cáo) (`55397d4a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `979823a5`
- Nhận định (không có trong báo cáo) (`ab239f79`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5af88d95`
- Nhận định (không có trong báo cáo) (`aced98bd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f5c8cbf`
- Nhận định (không có trong báo cáo) (`e5834ba7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `69a5ebd5`
- Nhận định (không có trong báo cáo) (`6fe8e2f0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f9e7f8f`
- Nhận định (không có trong báo cáo) (`631a9d75`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f56f4a1e`
- Nhận định (không có trong báo cáo) (`70cbb5d0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5aa3fcc9`
- Nhận định (không có trong báo cáo) (`6d291f7c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `127f4218`
- Nhận định (không có trong báo cáo) (`12252d90`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `067bf3e8`
- Nhận định (không có trong báo cáo) (`3e792fa3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7eafe4c3`
- Nhận định (không có trong báo cáo) (`bf30cc6e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b484fb97`
- Nhận định 31 (`8bf9fea5`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `364d48a5`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5303d72c`
- Nhận định (không có trong báo cáo) (`e5b50358`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c540ca08`
- Nhận định (không có trong báo cáo) (`0846e1c1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2250bc3a`
- Nhận định (không có trong báo cáo) (`5580a6b2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f48ab2a4`
- Nhận định (không có trong báo cáo) (`95cb82fb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dd1c2077`
- Nhận định (không có trong báo cáo) (`557cc46b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b9da18b2`
- Nhận định (không có trong báo cáo) (`51307768`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1afbd00a`
- Nhận định (không có trong báo cáo) (`f185209d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9ace3084`
- Nhận định (không có trong báo cáo) (`2befb4c8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2f4f7b03`
- Nhận định (không có trong báo cáo) (`583e3df3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a0019a3`
- Nhận định (không có trong báo cáo) (`a9c235e8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `74881562`
- Nhận định 33 (`b7cf08fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8b589d02`
- Nhận định (không có trong báo cáo) (`92ade6f0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `64595470`
- Nhận định 34 (`6f0f98c4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `19a4ba7c`
- Nhận định 35 (`3ff569df`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `85e1f1db`
- Nhận định (không có trong báo cáo) (`ed79df09`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1dd8203f`
- Nhận định 32 (`d97a99c2`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `211e4e5f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `bfb96c2f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2c0aca58`
- Nhận định (không có trong báo cáo) (`792757ab`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.99, đại diện `b5db744c` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`8524a4ab`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b74578ff`
- Nhận định 11 (`3c5612ee`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.96, đại diện `1c646ded` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`ad74fb00`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6718914b`
- Nhận định 2 (`b3a75e1c`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3c3bb6fd`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d47f9743`
- Nhận định (không có trong báo cáo) (`fd940489`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8d97327a`
- Nhận định (không có trong báo cáo) (`35621a9e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eaf9b4af`
- Nhận định (không có trong báo cáo) (`f50ec0aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e6fdb676`
- Nhận định (không có trong báo cáo) (`9ff7ad87`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d69ffee7`
- Nhận định (không có trong báo cáo) (`79c4e2cd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1fc22077`
- Nhận định (không có trong báo cáo) (`bf0496dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `27039929`
- Nhận định 36 (`bf004d49`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a21edb0`
- Nhận định (không có trong báo cáo) (`44b9d029`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `015f96b9`
- Nhận định (không có trong báo cáo) (`8aa5fdad`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ac66fe04`
- Nhận định (không có trong báo cáo) (`1587487a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `64be5bd7`
- Nhận định (không có trong báo cáo) (`8dc91d79`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d10f2ed0`
- Nhận định 38 (`d6d5dfb1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `41462832`
- Nhận định (không có trong báo cáo) (`941a36ae`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c27e2402`
- Nhận định (không có trong báo cáo) (`d5f7c504`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1bb4e3e6`
- Nhận định (không có trong báo cáo) (`8c84f64b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9d9e603b`
- Nhận định (không có trong báo cáo) (`4375d8c9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3f3a1d62`
- Nhận định (không có trong báo cáo) (`93b79954`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c346addf`
- Nhận định 39 (`7d82be93`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d63075d2`
- Nhận định (không có trong báo cáo) (`2adac529`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d04228d9`
- Nhận định (không có trong báo cáo) (`5a308ae6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bdb7dd53`
- Nhận định (không có trong báo cáo) (`37b829bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a89e66cd`
- Nhận định (không có trong báo cáo) (`c6b8479c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ac3ed11e`
- Nhận định (không có trong báo cáo) (`42016d53`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f2299e7f`
- Nhận định (không có trong báo cáo) (`881f9f56`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cd78845b`
- Nhận định (không có trong báo cáo) (`b56b0fab`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a73648e6`
- Nhận định (không có trong báo cáo) (`7f4cb67f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d5c89e36`
- Nhận định (không có trong báo cáo) (`6d3f41bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7d671675`
- Nhận định (không có trong báo cáo) (`37388182`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `696ff859`
- Nhận định (không có trong báo cáo) (`c15832ff`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e460e516`
- Nhận định (không có trong báo cáo) (`909992bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3489af43`
- Nhận định (không có trong báo cáo) (`e3ccfd1b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2dfefbf6`
- Nhận định (không có trong báo cáo) (`9415afd2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `737dfd7a`
- Nhận định (không có trong báo cáo) (`fc42742d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9eb628c2`
- Nhận định (không có trong báo cáo) (`8beddbf2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e862dd8d`
- Nhận định (không có trong báo cáo) (`41a9f9aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f0afac7`
- Nhận định (không có trong báo cáo) (`3a60f4cf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `86d64f65`
- Nhận định (không có trong báo cáo) (`1bec73fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `45b37770`
- Nhận định (không có trong báo cáo) (`4798d58e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1fcfb538`
- Nhận định (không có trong báo cáo) (`1dc333e0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eee6ad98`
- Nhận định (không có trong báo cáo) (`6a6a5069`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `34249779`
- Nhận định 23 (`ed2a2f7e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b88bd06`
- Nhận định (không có trong báo cáo) (`2666c890`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f4910ef`
- Nhận định (không có trong báo cáo) (`ee95715b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1b3b10d4`
- Nhận định 13 (`d5ce32df`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `84f8dc67`
  - 1 bằng chứng, w̄ = 0.00, đại diện `71cf7234`
- Nhận định (không có trong báo cáo) (`f324a2e9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e7ffc69d`
- Nhận định (không có trong báo cáo) (`58296d0d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2b364a94`
- Nhận định 37 (`554fc950`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9e34dcb`
- Nhận định (không có trong báo cáo) (`8524d738`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fd01e1e4`
- Nhận định (không có trong báo cáo) (`c8af220d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d0cfe439`
- Nhận định (không có trong báo cáo) (`8e374d7f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fb6faded`
- Nhận định (không có trong báo cáo) (`bc028dd3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3babb1a`
- Nhận định (không có trong báo cáo) (`31a440c9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6ad69625`
- Nhận định (không có trong báo cáo) (`819650fa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `62868b47`
- Nhận định (không có trong báo cáo) (`326d4e4e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f96431d`
- Nhận định (không có trong báo cáo) (`0248bb0f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `48f21272`
- Nhận định (không có trong báo cáo) (`448ed8f1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d1567aa0`
- Nhận định (không có trong báo cáo) (`aafd2fe6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `21356ab1`
- Nhận định (không có trong báo cáo) (`58992f3a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1360ac80`
- Nhận định (không có trong báo cáo) (`19727bf4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7dc90022`
- Nhận định (không có trong báo cáo) (`ee83859e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `474ca73c`
- Nhận định (không có trong báo cáo) (`92b05db3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0296eedc`
- Nhận định (không có trong báo cáo) (`bc30186b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b5f78f90`
- Nhận định (không có trong báo cáo) (`50f479cf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `43a0ee4d`
- Nhận định (không có trong báo cáo) (`15e9d0d2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d9b408f6`
- Nhận định (không có trong báo cáo) (`1f84c941`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fc0b6dbe`
- Nhận định (không có trong báo cáo) (`926db60e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1ddf946c`
- Nhận định (không có trong báo cáo) (`7080eaec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2013869d`
- Nhận định 24 (`8d27eef7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e65ecadc`
- Nhận định (không có trong báo cáo) (`e2a705ef`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d52129c4`
- Nhận định (không có trong báo cáo) (`176e91c6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3e46d321`
- Nhận định (không có trong báo cáo) (`43e204be`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9edf7d67`
- Nhận định (không có trong báo cáo) (`608ddf82`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc042b59`
- Nhận định (không có trong báo cáo) (`6580d3dd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b1b20e79`
- Nhận định (không có trong báo cáo) (`57ee834b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3620041c`
- Nhận định (không có trong báo cáo) (`25a9e5c4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3af52af7`
- Nhận định (không có trong báo cáo) (`ad1bc6b7`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4e2e81d9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f75c9fbf`
- Nhận định (không có trong báo cáo) (`bcc1d7ae`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e9c5b83`
- Nhận định (không có trong báo cáo) (`444fe45a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d6e90ad8`
- Nhận định (không có trong báo cáo) (`c882c131`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3f5132e`
- Nhận định (không có trong báo cáo) (`47340d80`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0ff3c1f6`
- Nhận định (không có trong báo cáo) (`85f7f54d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3e1c33ed`
- Nhận định (không có trong báo cáo) (`79e1eb80`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d5729673`
- Nhận định (không có trong báo cáo) (`51b716b7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fa159d2a`
- Nhận định (không có trong báo cáo) (`96dacc5b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fc2d6fa9`
- Nhận định (không có trong báo cáo) (`e82fef37`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0aec466d`
- Nhận định (không có trong báo cáo) (`ac5ffb8b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3a8e6f7`
- Nhận định (không có trong báo cáo) (`696b3e30`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff5195bc`
- Nhận định (không có trong báo cáo) (`d3c6e105`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `89bff5f2`
- Nhận định (không có trong báo cáo) (`84688830`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ebfa93b7`
- Nhận định (không có trong báo cáo) (`121b237c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5aa1b46b`
- Nhận định (không có trong báo cáo) (`4f28dcb2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a118a267`
- Nhận định (không có trong báo cáo) (`8bf723f1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `63f93134`
- Nhận định (không có trong báo cáo) (`a2b3dbc0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5cc510c7`
- Nhận định 25 (`a4f28d1d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2b703e9b`
- Nhận định (không có trong báo cáo) (`170489a0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef719d73`
- Nhận định (không có trong báo cáo) (`73a65920`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b0fba16f`
- Nhận định (không có trong báo cáo) (`7046bebb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `672d19fc`
- Nhận định (không có trong báo cáo) (`e121450b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `896106bc`
- Nhận định (không có trong báo cáo) (`9224b9a4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `79d609ba`
- Nhận định (không có trong báo cáo) (`5e047949`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a055df44`
- Nhận định (không có trong báo cáo) (`fb759e92`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e0dfdc5f`
- Nhận định (không có trong báo cáo) (`5f4de20c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e5c254ca`
- Nhận định (không có trong báo cáo) (`75718949`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `613077fb`
- Nhận định (không có trong báo cáo) (`bcc559ee`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `19d6c6ea`
- Nhận định (không có trong báo cáo) (`716c1502`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6bae469a`
- Nhận định (không có trong báo cáo) (`865ed23e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `986f5315`
- Nhận định (không có trong báo cáo) (`9ca36a2e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ea851789`
- Nhận định (không có trong báo cáo) (`67cfafd1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `782f77d4`
- Nhận định 26 (`140277e6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `490ef14f`
- Nhận định (không có trong báo cáo) (`a9fa3f23`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ececa37d`
- Nhận định (không có trong báo cáo) (`1abbc267`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `28351a2d`
- Nhận định (không có trong báo cáo) (`facd5f4a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc2b6740`
- Nhận định (không có trong báo cáo) (`bc4fcfbf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `96390e14`
- Nhận định (không có trong báo cáo) (`467d58f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3e0622e9`
- Nhận định (không có trong báo cáo) (`5950b7af`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `42a59968`
- Nhận định (không có trong báo cáo) (`0f1b34bd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a7c1501d`
- Nhận định (không có trong báo cáo) (`7d3203a2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `71c4b6a7`
- Nhận định (không có trong báo cáo) (`52c1b3d5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c62e8898`
- Nhận định (không có trong báo cáo) (`f35e7741`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8e29867e`
- Nhận định (không có trong báo cáo) (`35837012`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `41c59dcb`

## Thuật ngữ đã dùng

`lập kế hoạch`, `trích dẫn`, `nhận định`, `an ninh mạng`, `phương thức`, `thường niên`, `thiếu tướng`, `tương thích`, `trung bình`, `chuyển đổi`, `thuật toán`, `trực tuyến`, `viễn thông`, `thanh toán`, `thị trường`, `phản biện`, `công nghệ`, `phân tích`, `phần cứng`, `điện toán`, `tài chính`, `điều hành`, `độc quyền`, `đối tượng`, `nhất quán`, `thực tiễn`, `trọng yếu`, `bắt buộc`, `năng lực`, `cập nhật`, `dao động`, `máy tính`, `phần mềm`, `thay thế`, `thu thập`, `tích hợp`, `vận hành`, `ứng dụng`, `dự phòng`, `khảo sát`, `thí điểm`, `Quy định`, `ngoại lệ`, `thời hạn`, `hội thảo`, `toàn vẹn`, `tiến sĩ`, `đại học`, `ưu tiên`, `bảo mật`, `công cụ`, `dữ liệu`, `làm chủ`, `máy chủ`, `mô hình`, `tiềm ẩn`, `tự động`, `dài hạn`, `dự thảo`, `đề xuất`, `Chỉ thị`, `cơ quan`, `khả thi`, `tiến độ`, `tập thể`, `đòi hỏi`, `đồng bộ`, `dự báo`, `rủi ro`, `yếu tố`, `dân sự`, `Điều`, `Điểm`

