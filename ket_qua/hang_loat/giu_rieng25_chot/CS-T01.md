# Sau khi NIST công bố các tiêu chuẩn mật mã hậu lượng tử FIPS 203, 204 và 205 (tháng 8/2024), lộ trình chuyển đổi được các cơ quan chính phủ và ngành tài chính đặt ra đến đâu, và Việt Nam đã có hướng dẫn nào?

*Tạo lúc 2026-11-15 06:50 UTC*

## Tóm tắt

Tháng 8/2024, NIST công bố ba tiêu chuẩn mật mã hậu lượng tử đầu tiên (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA) sau tám năm nghiên cứu, có hiệu lực từ ngày 14/8/2024; tháng 3/2025 NIST chọn thêm HQC làm thuật toán dự phòng và đang xây dựng FIPS 206 dựa trên FALCON. Các cơ quan khuyến nghị triển khai lai ghép cổ điển-hậu lượng tử trong giai đoạn chuyển đổi. Tại Mỹ, lộ trình liên bang (NSM-10, OMB M-23-02, sắc lệnh hành pháp tháng 6/2026, CNSA 2.0) đặt các mốc chuyển đổi trải từ 2027 đến 2035, tuy các nguồn chưa thống nhất về một số mốc cụ thể (ví dụ thời điểm loại bỏ hoàn toàn thuật toán cũ là 2030 hay sau 2030/2035, và CNSA 2.0 hoàn tất vào 2030-2033 hay 2035). Ở châu Âu, Nhóm Hợp tác NIS và ENISA đưa ra lộ trình phối hợp với các mốc cuối 2026 (chiến lược quốc gia, kiểm kê, thí điểm), cuối 2030 (hạ tầng trọng yếu, rủi ro cao) và cuối 2035 (hoàn tất phần còn lại); một số quốc gia như Estonia đã có lộ trình riêng. Ngành tài chính qua FS-ISAC nhấn mạnh cần ngày kết thúc chung toàn cầu, coi đầu những năm 2030 là giai đoạn quyết định với 2030 là cảnh báo và 2035 là hạn chót, đồng thời EU có quy định DORA về khả năng phục hồi mật mã. Tại Việt Nam, Ban Cơ yếu Chính phủ theo nguyên tắc «thận trọng, đồng bộ», đã công bố ba dự thảo tiêu chuẩn quốc gia về mật mã hậu lượng tử (gồm HB-PQSign) tại hội thảo tháng 10/2026, phối hợp giới thiệu thuật toán VN-PQSign, và xây dựng Đề án phát triển hệ thống mật mã kháng lượng tử giai đoạn 2026-2035 trình Thủ tướng. Về mối đe dọa, máy tính lượng tử có khả năng phá mã (CRQC) dùng thuật toán Shor có thể đe dọa RSA, ECDSA, Diffie-Hellman; các chuyên gia ước tính CRQC xuất hiện khoảng 2030-2040 với xác suất khác nhau tùy khảo sát, trong khi việc chuyển đổi hạ tầng mật mã của tổ chức lớn có thể mất 5-15 năm, và bất đẳng thức Mosca được dùng để đánh giá mức độ cấp bách chuyển đổi dựa trên thời gian lưu trữ dữ liệu, thời gian di chuyển và mốc đe dọa lượng tử.

## Summary

In August 2024 NIST issued its first three post-quantum cryptography standards (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA) after eight years of work, effective August 14, 2024; in March 2025 NIST selected HQC as a backup key-establishment algorithm and is developing FALCON-based FIPS 206. Hybrid classical/post-quantum deployment is recommended during transition. In the US, federal roadmaps (NSM-10, OMB M-23-02, a June 2026 executive order, CNSA 2.0) set migration milestones spanning 2027 to 2035, though sources disagree on some specific dates (e.g., whether vulnerable algorithms are phased out by 2030 or banned only after 2030/2035, and whether CNSA 2.0 completes by 2030-2033 or 2035). In Europe, the NIS Cooperation Group and ENISA issued a coordinated roadmap with milestones at end-2026 (national strategies, inventories, pilots), end-2030 (high-risk/critical infrastructure migrated) and end-2035 (remaining systems migrated as feasible); some member states like Estonia have their own roadmaps. The financial sector, via FS-ISAC, stresses the need for a common global end date, viewing the early 2030s as decisive with 2030 as a warning and 2035 as a deadline, while EU's DORA regulation addresses cryptographic resilience. In Vietnam, the Government Cipher Committee follows a «cautious, synchronized» approach, publishing three draft national post-quantum cryptography standards (including HB-PQSign) at an October 2026 workshop, introducing the VN-PQSign algorithm, and developing a 2026-2035 quantum-resistant cryptography development project for prime ministerial approval. Regarding the threat itself, cryptographically relevant quantum computers (CRQC) using Shor's algorithm could break RSA, ECDSA, and Diffie-Hellman; expert estimates place CRQC emergence around 2030-2040 with varying probability estimates across surveys, while large organizations' cryptographic infrastructure migration may take 5-15 years, and the Mosca inequality is used to assess migration urgency based on data shelf-life, migration time, and the quantum threat timeline.

## Độ tin cậy tổng thể

Báo cáo trình bày **38/195 nhận định** thu được — mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có trong log lần chạy.

| Mức xác nhận | Số nhận định |
|---|---|
| Từ 3 nguồn độc lập trở lên | 4 |
| Khoảng 2 nguồn độc lập (dưới 3) | 7 |
| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 1 |
| Chỉ một nguồn | 26 |

Được xác nhận rộng nhất: #35 (≈5.0 nguồn độc lập), #1 (≈4.1 nguồn độc lập), #16 (≈3.0 nguồn độc lập).

"Chỉ một nguồn" không có nghĩa là sai — nghĩa là chưa có nguồn thứ hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp.

## Nhận định và bằng chứng

### Tiêu chuẩn mật mã hậu lượng tử NIST FIPS 203, 204, 205

#### 1. Nhận định

Vào tháng 8 năm 2024, NIST đã chính thức công bố ba tiêu chuẩn mật mã hậu lượng tử đầu tiên là FIPS 203, FIPS 204 và FIPS 205, đánh dấu kết quả của một nỗ lực toàn cầu kéo dài tám năm; điều này khác với dự kiến trước đó rằng quy trình của NIST (bắt đầu từ tháng 11 năm 2016) sớm nhất sẽ hoàn thành vào năm 2022/23. [1≡3≡4][2][5][6][7]

*EN:* In August 2024, NIST officially released the first three post-quantum cryptography standards — FIPS 203, FIPS 204, and FIPS 205 — marking the culmination of an eight-year global effort; this differs from the earlier expectation that NIST's process (begun in November 2016) would be completed at the earliest by 2022/23. [1≡3≡4][2][5][6][7]

Độ tin cậy của nhận định: 6 nguồn, tương đương 4.1 nguồn độc lập.

#### 2. Nhận định

Tiêu chuẩn FIPS 203 sử dụng thuật toán ML-KEM (dựa trên CRYSTALS-Kyber) cho cơ chế đóng gói khóa, FIPS 204 sử dụng ML-DSA (dựa trên CRYSTALS-Dilithium) cho chữ ký số, và FIPS 205 sử dụng SLH-DSA (dựa trên SPHINCS+) cho chữ ký số. [1]

*EN:* FIPS 203 uses the ML-KEM algorithm (based on CRYSTALS-Kyber) for key encapsulation, FIPS 204 uses ML-DSA (based on CRYSTALS-Dilithium) for digital signatures, and FIPS 205 uses SLH-DSA (based on SPHINCS+) for digital signatures. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 3. Nhận định

Vào tháng 3 năm 2025, NIST đã chọn HQC làm thuật toán dự phòng cho thiết lập khóa với tiêu chuẩn đang được phát triển, đồng thời một tiêu chuẩn chữ ký dựa trên FALCON (FIPS 206) cũng đang trong quá trình xây dựng. [1]

*EN:* In March 2025, NIST selected HQC as a backup key-establishment algorithm, with its standard in development, while a FALCON-based signature standard (FIPS 206) is also in progress. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 4. Nhận định

NIST và các cơ quan khác khuyến nghị triển khai lai ghép kết hợp cả thuật toán cổ điển và hậu lượng tử trong giai đoạn chuyển đổi, nhằm đảm bảo khả năng kháng lượng tử trong khi vẫn duy trì tính tương thích và phòng ngừa các điểm yếu tiềm ẩn của thuật toán hậu lượng tử. [1]

*EN:* NIST and other agencies recommend hybrid implementations combining classical and post-quantum algorithms during the transition period, providing quantum resistance while maintaining compatibility and guarding against potential PQC algorithm weaknesses. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 5. Nhận định

Các tổ chức nên bắt đầu lập kế hoạch chuyển đổi ngay lập tức vì hướng dẫn của NIST chỉ ra việc loại bỏ các thuật toán hiện tại vào năm 2030, trong khi một sắc lệnh hành pháp liên bang tháng 6 năm 2026 đặt thời hạn 2030 cho thiết lập khóa và 2031 cho chữ ký số đối với các hệ thống liên bang dân sự giá trị cao; các tổ chức xử lý dữ liệu nhạy cảm có yêu cầu bảo mật dài hạn nên ưu tiên chuyển đổi sớm hơn. [1]

*EN:* Organizations should begin migration planning immediately, as NIST guidance points to deprecating current algorithms by 2030, while a June 2026 federal executive order sets deadlines of 2030 for key establishment and 2031 for digital signatures for federal civilian high-value systems; organizations handling sensitive data with long-term confidentiality requirements should prioritize earlier migration. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 6. Nhận định

Bộ trưởng Thương mại Hoa Kỳ đã phê duyệt các tiêu chuẩn mật mã hậu lượng tử vào ngày 13 tháng 8 năm 2024 và các tiêu chuẩn này có hiệu lực từ ngày hôm sau. [2]

*EN:* The Secretary of Commerce approved the resulting post-quantum cryptography standards on August 13, 2024, taking effect the following day. [2]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Lộ trình chuyển đổi mật mã hậu lượng tử cơ quan liên bang Mỹ

#### 7. Nhận định

Một sắc lệnh hành pháp vào tháng 6 năm 2026 đặt ra các thời hạn cho hệ thống dân sự liên bang Mỹ: thí điểm chuyển đổi của Bộ Thương mại vào năm 2027, thiết lập khóa vào năm 2030 và chữ ký số vào năm 2031. [1][8]

*EN:* A June 2026 executive order sets federal civilian deadlines for US systems: a Commerce migration pilot by 2027, key establishment by 2030, and digital signatures by 2031. [1][8]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 8. Nhận định

Theo hướng dẫn của NIST, các thuật toán dễ bị tấn công như RSA và ECC sẽ bị loại bỏ dần vào khoảng năm 2030, và các hệ thống giá trị cao của dân sự liên bang phải hoàn tất việc chuyển đổi thiết lập khóa vào thời điểm đó. [1]

*EN:* According to NIST guidance, vulnerable algorithms such as RSA and ECC will be deprecated around 2030, and federal civilian high-value systems must complete key-establishment migration by that date. [1]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 9. Nhận định

Về thời điểm loại bỏ các thuật toán dễ tổn thương, NIST nêu khuyến nghị loại bỏ vào năm 2030 ở một nguồn, trong khi một nguồn khác nêu lộ trình chuyển đổi của NIST đề xuất loại bỏ các thuật toán khóa công khai dễ bị tấn công bởi lượng tử, bao gồm RSA và ECDSA, sau năm 2030 và cấm hoàn toàn sau năm 2035. [8][9]

*EN:* Regarding the timing of deprecating vulnerable algorithms, one source states NIST recommends deprecating vulnerable algorithms by 2030, while another states NIST's transition roadmap proposes that quantum-vulnerable public-key algorithms, including RSA and ECDSA, are deprecated after 2030 and disallowed after 2035. [8][9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 10. Nhận định

Theo CNSA 2.0, các hệ thống an ninh quốc gia của Hoa Kỳ đặt mục tiêu hoàn tất chuyển đổi sang mật mã hậu lượng tử vào năm 2035, tuy nhiên một nguồn khác nêu NSA CNSA 2.0 áp dụng theo giai đoạn cho các hệ thống an ninh quốc gia với mục tiêu hoàn tất chuyển đổi toàn bộ vào năm 2030 đến 2033. [1][8][10]

*EN:* Under CNSA 2.0, U.S. national security systems target full migration to post-quantum cryptography by 2035, though another source states NSA CNSA 2.0 involves phased adoption of PQC for national security systems, targeting full migration by 2030 to 2033. [1][8][10]

Độ tin cậy của nhận định: 3 nguồn, tương đương 3.0 nguồn độc lập.

#### 11. Nhận định

Bản ghi nhớ OMB M-23-02, ban hành ngày 18 tháng 11 năm 2022, cung cấp hướng dẫn mới nhằm khởi động quá trình chuyển đổi sang mật mã hậu lượng tử trên toàn chính phủ, và cung cấp chỉ đạo để các cơ quan tuân thủ Bản ghi nhớ An ninh Quốc gia số 10 (NSM-10) về Thúc đẩy Vai trò Lãnh đạo của Hoa Kỳ trong Điện toán Lượng tử trong khi Giảm thiểu Rủi ro đối với các Hệ thống Mật mã Dễ bị Tổn thương (ngày 4 tháng 5 năm 2022). [11][12]

*EN:* OMB Memorandum M-23-02, issued November 18, 2022, provides new guidance to initiate a governmentwide transition to post-quantum cryptography, and provides direction for agencies to comply with National Security Memorandum 10 (NSM-10), on Promoting United States Leadership in Quantum Computing While Mitigating Risk to Vulnerable Cryptographic Systems (May 4, 2022). [11][12]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 12. Nhận định

Trong vòng 30 ngày kể từ khi công bố bản ghi nhớ, các cơ quan phải chỉ định người phụ trách kiểm kê và chuyển đổi mật mã cho tổ chức của mình, và mỗi cơ quan cần xác định người phụ trách cho OMB thông qua thông tin liên hệ được cung cấp. [12≡13]

*EN:* Within 30 days of the publication of the memorandum, agencies must designate a cryptographic inventory and migration lead for their organization, and each agency should identify its lead to OMB using the contact information provided. [12≡13]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 13. Nhận định

Theo CNSA 2.0, vào năm 2030, thiết bị cũ không hỗ trợ CNSA 2.0 phải hoàn tất chuyển đổi và thiết bị mạng phải chuyển sang sử dụng độc quyền các thuật toán CNSA 2.0; vào năm 2031, việc sử dụng CNSA 2.0 trở thành bắt buộc trên các danh mục được bao phủ trừ khi có ngoại lệ rõ ràng; vào năm 2033, hệ điều hành, ứng dụng tuỳ chỉnh và dịch vụ đám mây phải đạt mức sử dụng độc quyền CNSA 2.0; và vào năm 2035, khả năng kháng lượng tử hoàn toàn được yêu cầu trên tất cả các hệ thống an ninh quốc gia, phù hợp với NSM-10. [14]

*EN:* Under CNSA 2.0, by 2030 legacy equipment unable to support CNSA 2.0 must complete transition and networking equipment must move to exclusive use of CNSA 2.0 algorithms; by 2031 CNSA 2.0 use becomes mandatory across covered categories unless explicitly excepted; by 2033 operating systems, custom applications, and cloud services must reach exclusive use of CNSA 2.0; and by 2035 full quantum resistance is required across all National Security Systems, in alignment with NSM-10. [14]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 14. Nhận định

Theo chi tiết lộ trình CNSA 2.0, trình duyệt web/máy chủ và dịch vụ đám mây cần hỗ trợ và ưu tiên CNSA 2.0 vào năm 2025, và sử dụng độc quyền CNSA 2.0 vào năm 2033; thiết bị mạng truyền thống (như mạng riêng ảo, bộ định tuyến) cần hỗ trợ và ưu tiên CNSA 2.0 vào năm 2026, và sử dụng độc quyền vào năm 2030; hệ điều hành cần hỗ trợ và ưu tiên CNSA 2.0 vào năm 2027, và sử dụng độc quyền vào năm 2033; thiết bị chuyên dụng (như thiết bị giới hạn tài nguyên, hệ thống hạ tầng khóa công khai lớn) cần hỗ trợ và ưu tiên CNSA 2.0 vào năm 2030, và sử dụng độc quyền vào năm 2033; còn các ứng dụng tuỳ chỉnh và thiết bị cũ cần được cập nhật hoặc thay thế vào năm 2033. [15]

*EN:* According to CNSA 2.0 roadmap details, web browsers/servers and cloud services should support and prefer CNSA 2.0 by 2025, and exclusively use CNSA 2.0 by 2033; traditional networking equipment (e.g., virtual private networks, routers) should support and prefer CNSA 2.0 by 2026, and exclusively use it by 2030; operating systems should support and prefer CNSA 2.0 by 2027, and exclusively use it by 2033; niche equipment (e.g., constrained devices, large public-key infrastructure systems) should support and prefer CNSA 2.0 by 2030, and exclusively use it by 2033; and custom applications and legacy equipment should be updated or replaced by 2033. [15]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Hướng dẫn chuyển đổi mật mã hậu lượng tử tại Việt Nam

#### 15. Nhận định

Theo Thiếu tướng Hồ Văn Hương, lộ trình chuyển đổi mật mã kháng lượng tử tại Việt Nam được xây dựng theo nguyên tắc «thận trọng, đồng bộ». [18]

*EN:* According to Major General Ho Van Huong, the roadmap for transitioning to quantum-resistant cryptography in Vietnam was built on the principle of «caution, synchronization». [18]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 16. Nhận định

Ban Cơ yếu Chính phủ đã công bố công khai 3 dự thảo tiêu chuẩn quốc gia về mật mã hậu lượng tử để lấy ý kiến phản biện của các chuyên gia, tại Hội thảo tổ chức ngày 17/10/2026 (có nguồn ghi Sáng 17/10) tại Hà Nội mang tên “Công bố 03 dự thảo tiêu chuẩn quốc gia về mật mã hậu lượng tử”. [19][20≡21]

*EN:* The Government Cipher Committee publicly announced 3 draft national standards on post-quantum cryptography to gather expert critique, at a seminar held on October 17, 2026 (one source notes the morning of October 17) in Hanoi titled “Announcement of 03 Draft National Standards on Post-Quantum Cryptography”. [19][20≡21]

Độ tin cậy của nhận định: 4 nguồn (câu trên trích 3), tương đương 3.0 nguồn độc lập.

#### 17. Nhận định

Những kết quả nghiên cứu, làm chủ các thuật toán mật mã hậu lượng tử đã khẳng định năng lực làm chủ công nghệ lõi về mật mã của Ban Cơ yếu Chính phủ. [22]

*EN:* The research results and mastery of post-quantum cryptographic algorithms have confirmed the Government Cipher Committee’s competence in mastering core cryptographic technology. [22]

Độ tin cậy của nhận định: 4 nguồn (câu trên trích 1), tương đương 3.0 nguồn độc lập.

#### 18. Nhận định

Ba dự thảo gồm: thuật toán chữ ký số hậu lượng tử dựa trên hàm băm HB-PQSign do Việt Nam nghiên cứu, phát triển và làm chủ công nghệ lõi; cùng một Cơ chế [nêu chưa đầy đủ trong trích dẫn]. [23]

*EN:* The three drafts include: the post-quantum digital signature algorithm based on the hash function HB-PQSign, researched, developed, and with core technology mastered by Vietnam; along with a Mechanism [incompletely stated in the quoted evidence]. [23]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 19. Nhận định

Các chuyên gia đánh giá điện toán lượng tử có thể làm suy giảm độ an toàn của nhiều thuật toán bảo mật, nên Việt Nam cần chuẩn bị lộ trình chuyển đổi. [24]

*EN:* Experts assess that quantum computing could degrade the security of many cryptographic algorithms, so Vietnam needs to prepare a transition roadmap. [24]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 20. Nhận định

Ban Cơ yếu Chính phủ đã phối hợp cùng Viện Nghiên cứu cao cấp về Toán tổ chức Hội thảo giới thiệu về thuật toán chữ ký số hậu lượng tử VN-PQSign. [25]

*EN:* The Government Cipher Committee coordinated with the Vietnam Institute for Advanced Study in Mathematics to organize a seminar introducing the post-quantum digital signature algorithm VN-PQSign. [25]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 21. Nhận định

Ban Cơ yếu Chính phủ đã xây dựng Đề án “Phát triển hệ thống mật mã kháng lượng tử giai đoạn 2026-2035” trình Thủ tướng phê duyệt. [26]

*EN:* The Government Cipher Committee has developed the Scheme “Development of a Quantum-Resistant Cryptographic System for the 2026-2035 Period” and submitted it to the Prime Minister for approval. [26]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Kế hoạch chuyển đổi mật mã hậu lượng tử ngành tài chính ngân hàng

#### 22. Nhận định

FS-ISAC nhấn mạnh hệ sinh thái dịch vụ tài chính cần hướng tới một ngày kết thúc chung, và việc thiết lập các mốc thời gian toàn cầu rõ ràng sẽ giúp vượt qua sự trì trệ trong quá trình chuyển đổi hậu lượng tử. [16]

*EN:* FS-ISAC emphasizes that the financial services ecosystem should be working towards a common end-date, and that setting clear global timelines helps overcome stagnation in the post-quantum transition process. [16]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 23. Nhận định

Theo FS-ISAC, không tổ chức nào hoạt động đơn lẻ; các ngân hàng phụ thuộc vào nhiều yếu tố trong hệ sinh thái như hạ tầng thị trường tài chính, hệ thống khu vực công, hạ tầng viễn thông, nhà cung cấp công nghệ và các cơ quan tiêu chuẩn, khiến hành động tập thể và trình tự cẩn trọng trở nên cần thiết. [16]

*EN:* According to FS-ISAC, no institution operates in isolation; banks depend on several factors in the ecosystem such as financial market infrastructure, public sector systems, telecommunication infrastructure, technology providers, and standards agencies, making collective action and careful sequencing necessary. [16]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 24. Nhận định

Lộ trình của FS-ISAC xác định giai đoạn đầu những năm 2030 là thời điểm quyết định cho việc chuyển đổi hậu lượng tử, với năm 2030 là lời cảnh báo và năm 2035 là hạn chót. [16]

*EN:* FS-ISAC's roadmap identifies the early 2030s as the decisive period for the post-quantum transition, with 2030 as a wake-up call and 2035 as a deadline. [16]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 25. Nhận định

Ngành dịch vụ tài chính, cùng với y tế và hạ tầng trọng yếu, có thể phải đối mặt với các quy định bắt buộc về mật mã hậu lượng tử sớm hơn các mốc chung của ngành. [8][14]

*EN:* The financial services industry, along with healthcare and critical infrastructure, may face compulsory post-quantum cryptography mandates earlier than the general industry milestones. [8][14]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 26. Nhận định

Quy định DORA (Digital Operational Resilience Act) của Liên minh Châu Âu yêu cầu các tổ chức tài chính xác định và giảm thiểu rủi ro công nghệ thông tin (ICT), bao gồm các điều khoản cụ thể về khả năng phục hồi mật mã và giám sát các tiến bộ về mối đe dọa máy tính lượng tử. [17]

*EN:* The European Union's DORA (Digital Operational Resilience Act) regulation requires financial institutions to identify and mitigate ICT risks, with specific provisions for cryptographic resilience and monitoring advances in quantum computing threats. [17]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Hướng dẫn chuyển đổi mật mã hậu lượng tử của ETSI, ENISA châu Âu

#### 27. Nhận định

Nhóm Hợp tác NIS đã công bố Lộ trình Chuyển đổi sang Mật mã Hậu Lượng tử (PQC) vào tháng 6 năm 2025. [32]

*EN:* The NIS Cooperation Group published the Roadmap for the Transition to PQC in June 2025. [32]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 28. Nhận định

Các quốc gia thành viên EU đang xây dựng lộ trình PQC quốc gia của mình; Estonia đã công bố Lộ trình PQC Quốc gia gồm ba giai đoạn: kiểm kê mật mã các hệ thống hiện có, lập kế hoạch chuyển đổi chi tiết với mốc thời gian và ưu tiên rõ ràng, và triển khai các kế hoạch này trên hạ tầng số của Estonia. [32]

*EN:* EU Member States are already working on their national PQC Roadmaps; Estonia has already made available its National PQC Roadmap, which consists of three phases: conducting a cryptographic inventory of existing systems, creating detailed transition plans with clear timelines and priorities, and implementing these plans across Estonia's digital infrastructure. [32]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 29. Nhận định

ENISA tổ chức một chuỗi hội thảo trực tuyến nhằm hỗ trợ các nỗ lực quốc gia, thúc đẩy tiến bộ ở cấp EU, thu hút các bên liên quan thảo luận về trao đổi thực hành tốt và hỗ trợ các yếu tố kỹ thuật của quá trình chuyển đổi. [32]

*EN:* ENISA is organising a series of webinars in support of these national efforts, aiming to promote national advancements at EU level, engage stakeholders in discussions on how to exchange good practices and how to support technical elements of the transition. [32]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 30. Nhận định

Lộ trình triển khai phối hợp của EU đặt ra ba mốc: đến cuối 2026 các quốc gia thành viên bắt đầu chiến lược quốc gia, kiểm kê mật mã và thí điểm cho các trường hợp rủi ro cao và trung bình; đến cuối 2030 các trường hợp rủi ro cao và hạ tầng trọng yếu phải được chuyển đổi xong; đến cuối 2035 việc di chuyển hoàn tất cho càng nhiều hệ thống còn lại càng khả thi về mặt thực tiễn. [5]

*EN:* By the end of 2026, member states start national strategies, cryptographic inventories, and pilots for high- and medium-risk use cases. By the end of 2030, high-risk use cases and critical infrastructure must be transitioned. By the end of 2035, the migration completes for as many remaining systems as practically feasible. [5]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 31. Nhận định

Các cơ quan quản lý bao gồm NIST, Canada và Liên minh Châu Âu đang tiến tới bắt buộc áp dụng mật mã hậu lượng tử (PQC) trên các hệ thống trọng yếu. [27]

*EN:* Regulatory bodies are responding accordingly, with NIST, Canada, and the European Union all moving to mandate PQC adoption across critical systems. [27]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 32. Nhận định

Lộ trình EU yêu cầu các quốc gia thành viên công bố chiến lược PQC quốc gia, khởi động kiểm kê mật mã, lập bản đồ phụ thuộc và dự án thí điểm cho các trường hợp rủi ro cao và trung bình vào cuối năm 2026; hạ tầng trọng yếu chuyển đổi cho các trường hợp rủi ro cao vào cuối năm 2030; và hoàn tất chuyển đổi các trường hợp rủi ro trung bình vào cuối năm 2035, với PQC lai hoặc hoàn toàn chuẩn hoá được triển khai trên càng nhiều hệ thống càng khả thi về mặt kỹ thuật và kinh tế. [14]

*EN:* By the end of 2026, Member states are expected to publish national PQC strategies, initiate cryptographic inventories, dependency maps, and launch pilot projects for high- and medium-risk use cases. By the end of 2030, critical infrastructures are expected to have transitioned to post-quantum cryptography for high-risk use cases. By the end of 2035, migration of medium-risk use cases is expected to be completed, with hybrid or fully standardized PQC deployed across as many systems as technically and economically feasible. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Dự báo thời điểm xuất hiện máy tính lượng tử đe dọa mật mã

#### 33. Nhận định

Máy tính lượng tử đe dọa an ninh của các hệ thống mật mã khóa công khai đang được triển khai rộng rãi hiện nay, bao gồm chữ ký ECDSA, RSA và thiết lập khóa Diffie-Hellman, RSA. [3]

*EN:* Quantum computers threaten the security of current, widely-deployed public key cryptosystems, including signatures such as ECDSA and RSA, and key establishment such as Diffie-Hellman and RSA. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 34. Nhận định

Thuật toán Shor cho phép máy tính lượng tử giải quyết bài toán phân tích nhân tử và logarit rời rạc trong thời gian đa thức, làm thay đổi quan niệm về độ khó của các bài toán toán học nền tảng cho mật mã. [3]

*EN:* Shor's algorithm allows quantum computers to solve factorization and discrete logarithm problems in polynomial time, changing what has been believed about the hardness of mathematical problems that underpin cryptography. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 35. Nhận định

Hầu hết các chuyên gia ước tính máy tính lượng tử có khả năng phá vỡ mã hóa (CRQC) sẽ xuất hiện trong khoảng từ 2030 đến 2040, với một số dự đoán lạc quan là 2027-2030 và dự đoán thận trọng kéo dài đến 2035-2040 hoặc muộn hơn. [8]

*EN:* Most experts estimate that cryptographically relevant quantum computers (CRQCs) capable of breaking encryption will emerge between 2030 and 2040, with some optimistic predictions suggesting as early as 2027-2030 and conservative estimates extending to 2035-2040 or beyond. [8]

Độ tin cậy của nhận định: 5 nguồn (câu trên trích 1), tương đương 5.0 nguồn độc lập.

#### 36. Nhận định

Các nguồn ước tính xác suất xuất hiện CRQC có sự khác biệt: một khảo sát ước tính xác suất xuất hiện CRQC trong vòng 10 năm là 28–49% và trong vòng 15 năm là 51–70%, trong khi một nguồn khác ước tính xác suất đạt CRQC phá RSA 2048 vào năm 2034 là 17-34%. [17][27][28][29]

*EN:* Sources differ on the probability of CRQC emergence: one survey estimates the likelihood of a CRQC within 10 years at 28–49% and within 15 years at 51–70%, while another source estimates a 17-34% probability range for a CRQC capable of breaking RSA 2048 by 2034. [17][27][28][29]

Độ tin cậy của nhận định: 5 nguồn (câu trên trích 4), tương đương 5.0 nguồn độc lập.

#### 37. Nhận định

Phần lớn các chuyên gia được khảo sát đặt một xác suất đáng kể cho việc một máy tính lượng tử có khả năng phân tích mật mã sẽ xuất hiện trong vòng một thập kỷ, với trọng số nặng nhất rơi vào khoảng năm 2030 đến 2035. [6]

*EN:* Most surveyed experts put a meaningful probability on a cryptographically relevant quantum computer appearing within a decade, with the heaviest weight around 2030 to 2035. [6]

Độ tin cậy của nhận định: 5 nguồn (câu trên trích 1), tương đương 5.0 nguồn độc lập.

#### 38. Nhận định

Việc chuyển đổi hạ tầng mật mã mất từ 5 đến 15 năm đối với các tổ chức lớn, bao gồm 1-2 năm kiểm kê tài sản mật mã, 6-12 tháng lập kế hoạch chiến lược chuyển đổi và 3-7 năm triển khai đối với các tổ chức lớn. [8]

*EN:* Cryptographic migration takes 5-15 years for large organizations, including 1-2 years to inventory all cryptographic assets, 6-12 months to develop a migration strategy, and 3-7 years for implementation for large organizations. [8]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 39. Nhận định

Khi hoạt động, máy tính lượng tử có khả năng phân tích mật mã (CRQC) được dự kiến sẽ phá vỡ một số thuật toán mật mã đang được sử dụng rộng rãi để bảo vệ dữ liệu và hệ thống thông tin liên bang, đồng thời dữ liệu bị mã hóa hiện tại có thể bị ghi lại ngay bây giờ và giải mã sau này bởi những đối tượng vận hành CRQC trong tương lai. [12]

*EN:* Once operational, a CRQC is expected to be able to compromise certain widely used cryptographic algorithms used to secure Federal data and information systems, and encrypted data can be recorded now and later decrypted by operators of a future CRQC. [12]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 40. Nhận định

CRQC có tiềm năng phá vỡ các hệ thống khóa công khai (đôi khi gọi là mật mã bất đối xứng) đang được sử dụng để bảo vệ các hệ thống thông tin ngày nay. [30]

*EN:* A CRQC would have the potential to break public-key systems (sometimes referred to as asymmetric cryptography) that are used to protect information systems today. [30]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 41. Nhận định

Trong một khảo sát với 32 chuyên gia, hơn một nửa (17/32) cho rằng xác suất CRQC xuất hiện trong vòng 10 năm là trên 5%, và gần một phần ba (10/32) đánh giá xác suất khoảng 50% hoặc cao hơn. [31]

*EN:* In a survey of 32 experts, more than half (17/32) felt it was more than 5% likely within a 10-year timeframe, and almost a third of respondents (10/32) indicated a likelihood of about 50% or more. [31]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 42. Nhận định

Trong một khảo sát khác với 26 người trả lời, một nửa (13/26) đặt xác suất CRQC khoảng 50% hoặc cao hơn, và phần lớn (19/26, tức 73%) đánh giá trên 5%; ở mốc 15 năm, 18/26 người trả lời (69%) đánh giá xác suất từ 50% trở lên, và đến mốc 20 năm, 92% người trả lời đặt xác suất từ 50% trở lên. [29]

*EN:* In another survey of 26 respondents, half (13/26) placed the probability at approximately 50% or higher, and a substantial majority (19/26, or 73%) rated it above 5%; at the 15-year mark, 18 of 26 respondents (69%) assessed the probability at 50% or higher, and by 20 years, 92% of respondents placed the probability at 50% or above. [29]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Thông tin liên quan khác

#### 43. Nhận định

Bằng chứng cho thấy chuyển đổi sang mật mã an toàn lượng tử là nhiệm vụ phức tạp, đòi hỏi tạo và áp dụng phần cứng, phần mềm mới, phát triển tiêu chuẩn và cập nhật hệ thống cũ, nên quá trình này không thể là ứng phó khủng hoảng vội vàng mà phải là một phần của quản lý vòng đời công nghệ chủ động. [31]

*EN:* Evidence shows that the transition to quantum-safe cryptography is a complex task requiring the creation and application of new hardware and software, standards development, and updates to legacy systems, so the process cannot take the form of reactive and rushed crisis management but should instead be an integral part of proactive technology lifecycle management. [31]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 44. Nhận định

Theo bất đẳng thức Mosca, mức độ cấp bách của việc chuyển đổi phụ thuộc vào ba yếu tố: thời gian lưu trữ dữ liệu (shelf-life), thời gian di chuyển hệ thống (migration time) và mốc thời gian đe dọa lượng tử (quantum threat timeline, QTT); nếu QTT ngắn hơn tổng thời gian lưu trữ và di chuyển cộng lại, tổ chức có thể thất bại trong việc bảo vệ tài sản khỏi các cuộc xâm phạm có sự hỗ trợ của lượng tử. [31]

*EN:* According to the Mosca inequality, the urgency of the transition depends on three factors: data shelf-life, system migration time, and the quantum threat timeline (QTT); if the QTT is less than the combined duration of shelf-life and migration times, organizations might fail to shield their assets from quantum-enabled breaches. [31]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

## Các điểm nguồn không thống nhất

- **số liệu lệch nhau** — A ước tính xác suất xuất hiện CRQC trong vòng 10 năm là 28–49%, trong khi B ước tính xác suất đạt CRQC phá RSA 2048 vào năm 2034 là 17-34%.
  - [27]: A recent survey reveals a meaningful shift in expected timelines, with the likelihood of a cryptographically-relevant quantum computer (CRQC) capable of breaking today's encryption now estimated at 28–49% within 10 years, and 51–70% within 15 years.
  - [17]: CRQC (Cryptographically Relevant Quantum Computer) : Quantum computers capable of breaking currently used cryptographic algorithms. Expert estimates suggest a 17-34% probability range for a CRQC capable of breaking RSA 2048 by 2034, though significant uncertainty remains.

- **mốc thời gian khác nhau** — A nêu mục tiêu hoàn thành chuyển đổi toàn bộ theo CNSA 2.0 là vào 2030 đến 2033, trong khi B nêu NSA dự kiến hoàn tất chuyển đổi cho NSS vào năm 2035.
  - [10]: NSA CNSA 2.0 | Phased adoption of PQC for national security systems, targeting full migration by 2030 to 2033
  - [15]: NSA expects the transition to QR algorithms for NSS to be complete by 2035 in line with NSM-10.

- **mốc thời gian khác nhau** — A cho biết các thuật toán này bị loại bỏ (deprecation) vào năm 2030, còn B nêu dự thảo của NIST quy định loại bỏ sau năm 2030.
  - [14]: By 2030** – Algorithms providing 112-bit security, including RSA-2048 and ECC P-256, are designated for deprecation. These algorithms are no longer suitable for new deployments, though existing systems may continue operating during migration
  - [10]: NIST IR 8547 (draft) | RSA/ECC deprecated after 2030, disallowed after 2035

- **mốc thời gian khác nhau** — A nêu NIST khuyến nghị loại bỏ các thuật toán dễ tổn thương vào năm 2030, trong khi B nêu đề xuất loại bỏ sau năm 2030.
  - [8]: NIST:** Recommends deprecating vulnerable algorithms by 2030, complete transition by 2035
  - [9]: NIST’s transition roadmap for post-quantum cryptography standards proposes that quantum-vulnerable public-key algorithms, including RSA and ECDSA, are deprecated after 2030 and disallowed after 2035.

- **thông tin đã cập nhật** — Nguồn A đưa ra dự kiến quy trình của NIST sớm nhất sẽ hoàn thành vào năm 2022/23, trong khi nguồn B cập nhật thực tế NIST chính thức công bố các tiêu chuẩn đầu tiên vào tháng 8 năm 2024.
  - [7] (cũ hơn): In response to the NSA announcement, NIST started a process in November 2016, at the end of which a selection of quantum computer resistant cryptographic methods should be available1. However, this process will not be completed until 2022/23 at the earliest.
  - [1] (mới hơn): In August 2024, the National Institute of Standards and Technology (NIST) officially released the first three post-quantum cryptography (PQC) standards, marking a historic milestone in the evolution of digital security. These standards (FIPS 203, FIPS 204, and FIPS 205) represent the culmination of an eight-year global effort to develop cryptographic algorithms that can withstand attacks from quantum computers.

## Chưa trả lời được

Các nhánh sau đã được lập kế hoạch và tìm kiếm nhưng không thu được bằng chứng nào đủ để đưa ra nhận định:

- Nghiên cứu mật mã hậu lượng tử của doanh nghiệp công nghệ Việt Nam

## Nhận định khác chưa đưa vào thân bài

157 nhận định dưới đây có bằng chứng nhưng không được viết thành câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần kiểm thêm, không phải kết luận.

**Tiêu chuẩn mật mã hậu lượng tử NIST FIPS 203, 204, 205**

- Các cấu trúc lai ghép thuật toán cổ điển với ML-KEM hoặc ML-DSA giúp bảo vệ trong giai đoạn chuyển tiếp nhưng vẫn cần loại bỏ thành phần cổ điển trước mốc thời gian đề xuất năm 2035 của NIST về việc cấm các thuật toán khóa công khai dễ bị tấn công bởi máy tính lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Quá trình di chuyển hạ tầng chứng chỉ số phải thực hiện theo nguyên tắc gốc-trước (root-first); việc cấp chứng chỉ lá bằng ML-DSA trước khi CA phát hành và CA gốc ngoại tuyến được di chuyển sẽ phá vỡ chuỗi tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Bước đầu tiên và thường là rào cản lớn nhất đối với các nhóm doanh nghiệp trong việc chuyển đổi mật mã hậu lượng tử là kiểm kê chính xác nơi các thuật toán RSA, ECDSA và ECDH đang thực sự được sử dụng, thay vì chỉ tập trung vào việc chọn tiêu chuẩn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- FIPS 203 là tiêu chuẩn về cơ chế đóng gói khóa dựa trên Module-Lattice (dựa trên CRYSTALS-Kyber), được công bố vào tháng 8 năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- FIPS 204 là tiêu chuẩn chữ ký số dựa trên Module-Lattice (dựa trên CRYSTALS-Dilithium), được công bố vào tháng 8 năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- FIPS 205 là tiêu chuẩn chữ ký số dựa trên hàm băm không trạng thái (dựa trên SPHINCS+), được công bố vào tháng 8 năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- Tài liệu có hướng dẫn đầy đủ về các tiêu chuẩn FIPS 203, 204, 205 của NIST và cách triển khai chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Các tiêu chuẩn NIST FIPS 203, 204 và 205 (bao gồm ML-KEM, ML-DSA, SLH-DSA) đã được hoàn thiện vào tháng 8 năm 2024 và sẵn sàng để triển khai. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Theo dự thảo NIST IR 8547, RSA và ECC sẽ bị ngừng khuyến nghị sau năm 2030 và bị cấm sử dụng sau năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Để chuẩn bị cho mối đe dọa lượng tử, các tổ chức nên kiểm kê và phân loại tài sản dễ bị tổn thương về mật mã, bắt đầu triển khai kết hợp (hybrid) các thuật toán hậu lượng tử đã được NIST phê duyệt, và sử dụng nền tảng phân tích để giám sát vòng đời chứng chỉ cũng như theo dõi tuân thủ các tiêu chuẩn an toàn lượng tử đang hình thành. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Bản ghi nhớ M-23-02 cung cấp hướng dẫn chuyển tiếp cho các cơ quan trong giai đoạn trước khi các tiêu chuẩn PQC được NIST hoàn thiện, sau đó OMB sẽ ban hành hướng dẫn bổ sung. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf)
- Ba tiêu chuẩn NIST được công bố tháng 8/2024 gồm FIPS 203 (ML-KEM cho thiết lập khóa), FIPS 204 (ML-DSA chữ ký dựa trên lattice) và FIPS 205 (SLH-DSA chữ ký dựa trên hàm băm). — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- CISA, NSA và NIST đã phối hợp xây dựng tài liệu nhằm khuyến khích các tổ chức lập kế hoạch sớm cho việc chuyển đổi sang tiêu chuẩn mật mã hậu lượng tử thông qua việc phát triển Lộ trình Sẵn sàng Lượng tử (Quantum-Readiness Roadmap). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hsdl.org/document/881410)
- NIST đang nỗ lực công bố bộ tiêu chuẩn mật mã hậu lượng tử đầu tiên vào năm 2024 để bảo vệ trước các năng lực của máy tính lượng tử có liên quan đến phân tích mật mã (CRQC) trong tương lai. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hsdl.org/document/881410)
- Các tiêu chuẩn mật mã an toàn lượng tử hiện đã có sẵn, nhưng quá trình chuyển đổi sang các hệ thống này vẫn phức tạp và cần được tiếp cận một cách chiến lược. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025)
- Hầu hết những người được phỏng vấn đều quen thuộc với các tiêu chuẩn mật mã hậu lượng tử của NIST được công bố vào năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- ML-KEM là tiêu chuẩn NIST FIPS 203, được thiết kế cho việc thiết lập khóa trong các giao thức truyền thông. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- ML-DSA là tiêu chuẩn NIST FIPS 204, được thiết kế để thay thế chữ ký số RSA/ECDSA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- NIST đã chọn HQC làm cơ chế đóng gói khóa hậu lượng tử dự phòng vào tháng 3 năm 2025, dựa trên mã sửa lỗi thay vì toán học mạng tinh thể. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Đến năm 2030, các thuật toán cung cấp mức bảo mật 112-bit như RSA-2048 và ECC P-256 sẽ bị chỉ định ngừng khuyến nghị, không còn phù hợp cho triển khai mới nhưng hệ thống hiện tại có thể tiếp tục hoạt động trong quá trình chuyển đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact)
- Vào thời điểm tháng 9/2022, NIST đã công bố các lựa chọn chuẩn hóa cho mật mã hậu lượng tử nhưng chưa có tiêu chuẩn cuối cùng hay triển khai được xác thực FIPS. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Các thuật toán khóa công khai kháng lượng tử được NSA chọn cho CNSA 2.0 là CRYSTALS-Kyber (thiết lập khóa) và CRYSTALS-Dilithium (chữ ký số), sử dụng tham số Level V cho mọi cấp phân loại. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Chiến lược chuyển đổi PQC theo từng giai đoạn dựa trên rủi ro nên phù hợp với hướng dẫn từ các cơ quan có thẩm quyền được công nhận như Viện Tiêu chuẩn và Công nghệ Quốc gia (NIST). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Tháng 8/2015, NSA đã cảnh báo về máy tính lượng tử và khởi xướng việc chuyển đổi sang các thuật toán kháng lượng tử, viện dẫn những tiến bộ vật lý và công nghệ có thể tạo ra máy tính lượng tử liên quan mật mã, đồng thời tham chiếu đến các tiêu chuẩn tương lai của NIST. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Đáp lại thông báo của NSA, NIST đã khởi động một quy trình vào tháng 11/2016 nhằm chọn ra các phương pháp mật mã kháng lượng tử, dự kiến hoàn thành sớm nhất vào năm 2022/23. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Báo cáo GRI Quantum Threat Timeline đã trở thành tài liệu tham chiếu tiêu chuẩn cho các CISO, cơ quan chính phủ và ủy ban rủi ro để hiệu chỉnh lộ trình chuyển đổi sang mật mã hậu lượng tử (PQC). — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/security-pqc/quantum-threat-timeline-report-2025)
- Việc chuyển đổi sang các tiêu chuẩn mật mã hậu lượng tử đã được chuẩn hóa là biện pháp phòng vệ thực tế chống lại mối đe dọa lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Quá trình chuyển đổi bao gồm việc tìm ra nơi sử dụng mật mã khóa công khai, ưu tiên các bí mật dài hạn và nâng cấp hệ thống lên các tiêu chuẩn mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Rủi ro đối với an ninh mạng từ máy tính lượng tử có thể được quản lý tốt thông qua việc chuyển đổi sang các giao thức mật mã an toàn lượng tử mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Vào giữa tháng 8 năm 2024, NIST đã công bố phê duyệt ba thuật toán an toàn lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Ngày 13 tháng 8 năm 2024, NIST công bố ba tiêu chuẩn cuối cùng: FIPS 203 là tiêu chuẩn mã hóa chung, còn FIPS 204 và 205 là tiêu chuẩn chữ ký số để xác thực người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)

**Lộ trình chuyển đổi mật mã hậu lượng tử cơ quan liên bang Mỹ**

- Đối với Hệ thống An ninh Quốc gia và cơ sở công nghiệp quốc phòng, CNSA 2.0 yêu cầu bắt buộc sử dụng bộ tham số ML-KEM-1024 và ML-DSA-87, còn SLH-DSA không nằm trong bộ tiêu chuẩn này. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Việc lựa chọn bộ tham số phụ thuộc vào mục tiêu triển khai: hệ thống dân sự dùng ML-KEM-768 và ML-DSA-65, còn môi trường áp dụng CNSA 2.0 dùng ML-KEM-1024 và ML-DSA-87. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205)
- Chỉ thị NSM-10 của Mỹ đặt mục tiêu giảm thiểu rủi ro lượng tử càng nhiều càng khả thi vào năm 2035 thông qua việc ưu tiên chuyển đổi kịp thời các hệ thống mật mã sang mật mã kháng lượng tử. — EEC 1.0 ⚠, 2 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf), [2](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf)
- Bản dự thảo NIST IR 8547 đề xuất các thuật toán có độ an toàn 112-bit sẽ bị coi là lỗi thời sau năm 2030 và bị cấm sử dụng sau năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- Dự thảo NIST IR 8547 xác định các tiêu chuẩn dễ bị tấn công bởi máy tính lượng tử bao gồm thiết lập khóa dựa trên Diffie-Hellman, MQV, RSA và các chữ ký số RSA, ECDSA, EdDSA theo FIPS 186-4. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- Các nguyên thủy đối xứng được NIST phê duyệt cung cấp ít nhất 128 bit an toàn cổ điển vẫn tiếp tục được phê duyệt sử dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- NSM-8 yêu cầu tất cả các cơ quan liên bang đánh giá việc sử dụng mật mã dễ bị tổn thương trong các hệ thống mật và xây dựng lộ trình chuyển đổi sang mật mã kháng lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf)
- Đạo luật Chuẩn bị An ninh mạng Máy tính Lượng tử (HR 7535) đã luật hóa NSM-10 và NSM-8. — EEC 1.0 ⚠, 1 nguồn: [1](https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf)
- NIST sẽ tiếp tục làm việc với các tổ chức tiêu chuẩn quốc tế về các thuật toán kháng lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf)
- Các bên có vai trò và trách nhiệm trong quá trình chuyển đổi bao gồm NIST, Văn phòng Chính sách Khoa học và Công nghệ, NSA, OMB và ONCD, các Bộ và Cơ quan Liên bang, cùng CISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf)
- NIST khuyến nghị ngừng sử dụng các thuật toán dễ bị tổn thương vào năm 2030 và hoàn tất quá trình chuyển đổi vào năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Các tiêu chuẩn PQC của NIST sẽ trở thành bắt buộc đối với nhiều hệ thống liên bang vào năm 2025. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Năm 2027 là thời hạn áp dụng các yêu cầu của Bộ thuật toán An ninh Quốc gia Thương mại 2.0 (CNSA 2.0) của NSA. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Các hạn chót của liên bang và từng ngành đang ngày càng tập trung vào khung thời gian 2030 đến 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Chín mươi ngày sau khi phát hành bản ghi nhớ và hàng năm sau đó, ONCD phối hợp với OMB, CISA và FedRAMP PMO sẽ ban hành hướng dẫn thu thập và truyền tải bản kiểm kê mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf)
- Không muộn hơn 30 ngày sau khi nộp bản kiểm kê hàng năm, các cơ quan phải nộp cho ONCD và OMB đánh giá về nguồn kinh phí cần thiết để chuyển đổi các hệ thống đã kiểm kê sang mật mã hậu lượng tử trong năm tài chính tiếp theo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf)
- Trong vòng một năm kể từ khi công bố bản ghi nhớ, CISA phối hợp với NSA và NIST sẽ công bố chiến lược về công cụ tự động hóa và hỗ trợ đánh giá tiến độ áp dụng PQC của các cơ quan. — EEC 1.0 ⚠, 2 nguồn: [1](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf), [2](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- Sắc lệnh hành pháp 14412 yêu cầu các cơ quan liên bang Mỹ phải chuyển đổi Tài sản Giá trị Cao và hệ thống tác động cao sang thuật toán hậu lượng tử được NIST phê duyệt cho thiết lập khóa trước ngày 31/12/2030 và cho chữ ký số trước ngày 31/12/2031. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- Bản ghi nhớ OMB M-26-15 yêu cầu mỗi cơ quan chỉ định người phụ trách chuyển đổi PQC vào cuối tháng 7/2026 và nộp kế hoạch chuyển đổi đầy đủ cho OMB vào cuối tháng 10, với lộ trình phân giai đoạn kéo dài đến năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- Hội đồng FAR phải công bố quy tắc đề xuất vào tháng 12/2026 yêu cầu các nhà thầu thuộc diện điều chỉnh tuân thủ NIST FIPS, bao gồm các tiêu chuẩn hậu lượng tử, trước ngày 31/12/2030. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- NSM-10 là chỉ thị của chính phủ Mỹ đặt ra thời hạn hoàn tất chuyển đổi sang mật mã hậu lượng tử vào năm 2035 cho các cơ quan liên bang. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Các cơ quan liên bang được yêu cầu nộp bản kiểm kê ưu tiên các hệ thống thông tin chứa mật mã dễ bị tấn công bởi máy tính lượng tử cho ONCD và CISA trước ngày 4/5/2023, và hàng năm sau đó cho đến năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- Các cơ quan liên bang được khuyến khích làm việc với nhà cung cấp phần mềm để xác định môi trường, phần cứng và phần mềm thử nghiệm PQC trước khi NIST hoàn thiện tiêu chuẩn, nhằm đảm bảo PQC hoạt động được trong thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- Trong vòng 30 ngày kể từ khi công bố bản ghi nhớ, OMB và ONCD sẽ thành lập nhóm công tác về di chuyển mật mã gồm NIST, CISA, NSA, FedRAMP PMO và đại diện các cơ quan, do giám đốc an ninh thông tin liên bang chủ trì. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- Bộ CNSA 2.0 của NSA quy định đến năm 2027 các hệ thống và mua sắm mới phải hỗ trợ mật mã kháng lượng tử, với yêu cầu sử dụng độc quyền cho ký phần mềm và firmware từ ngày 1 tháng 1 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact)
- NSA chỉ định ML-KEM-1024 cho thiết lập khóa và ML-DSA-87 cho chữ ký số, cùng AES-256 và SHA-384/512 cho mật mã đối xứng và hàm băm; các yêu cầu này áp dụng cho cả chuỗi cung ứng quốc phòng bao gồm nhà thầu và nhà cung cấp. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact)
- NSA kỳ vọng quá trình chuyển đổi sang thuật toán kháng lượng tử cho Hệ thống An ninh Quốc gia (NSS) sẽ hoàn tất vào năm 2035, phù hợp với NSM-10. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Chủ sở hữu và người vận hành NSS phải báo cáo tiến độ cập nhật lên CNSA 1.0 và CNSA 2.0 theo trách nhiệm quy định tại NSM-8 và NSM-10. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Hầu hết các tổ chức lớn hiện đang xây dựng danh mục kiểm kê mật mã và kế hoạch chuyển đổi theo từng giai đoạn thay vì chờ đợi CRQC xuất hiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Văn phòng Quản lý và Ngân sách Hoa Kỳ (OMB) đã và đang xây dựng, ban hành hướng dẫn cho các cơ quan hành chính về việc di chuyển công nghệ thông tin sang mật mã hậu lượng tử, bao gồm yêu cầu mỗi cơ quan lập và duy trì danh mục công nghệ thông tin dễ bị máy tính lượng tử giải mã để báo cáo cho OMB. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Việc NIST công bố các tiêu chuẩn mật mã hậu lượng tử cuối cùng khởi động thời hạn một năm để OMB ban hành hướng dẫn bổ sung nhằm chuẩn bị cho các cơ quan di chuyển dữ liệu sang các tiêu chuẩn mới chống chịu lượng tử, đồng thời OMB phải báo cáo tiến độ di chuyển cho Quốc hội. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Các cơ quan được kỳ vọng sẽ bắt đầu chuyển đổi sang mật mã hậu lượng tử nhanh chóng ngay sau khi OMB ban hành hướng dẫn bổ sung, và các nhà thầu công nghệ thông tin liên bang đã bắt đầu chuẩn bị tích hợp mật mã hậu lượng tử vào sản phẩm của họ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)

**Kế hoạch chuyển đổi mật mã hậu lượng tử ngành tài chính ngân hàng**

- Mặc dù các cơ quan quản lý đồng thuận ở mức độ cao về khung thời gian 2030-2035, tốc độ triển khai chưa đồng đều; FS-ISAC cho rằng việc chỉ bắt đầu vào năm 2028 là quá muộn vì nhiều giải pháp kháng lượng tử đã có sẵn từ hôm nay. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/quantum-policy/fs-isac-pqc-migration)
- Sách trắng khuyến nghị áp dụng kế hoạch hành động toàn cầu dựa trên mô hình các sáng kiến như CNSA 2.0 của NSA để tạo sự rõ ràng, đặt kỳ vọng và thúc đẩy sự sẵn sàng của nhà cung cấp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/newsroom/fs-isac-urges-global-coordination-for-migration-to-post-quantum-cryptography-in-financial-services)
- Tiến sĩ Michele Mosca nhận định rằng sự phụ thuộc lẫn nhau trong hệ thống tài chính đòi hỏi quá trình chuyển đổi phải mang tính hợp tác và theo từng giai đoạn để giảm thiểu rủi ro di chuyển. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/newsroom/fs-isac-urges-global-coordination-for-migration-to-post-quantum-cryptography-in-financial-services)
- Đại diện Banco Santander thuộc QSFF khẳng định có sự đồng thuận giữa các công ty tài chính rằng việc sẵn sàng cho lượng tử bắt đầu bằng các kế hoạch hành động phù hợp với ngành. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/newsroom/fs-isac-urges-global-coordination-for-migration-to-post-quantum-cryptography-in-financial-services)
- FS-ISAC cùng các tổ chức khác đã công bố sách trắng cung cấp thông tin cho cơ quan quản lý, giám sát và các tổ chức tài chính về tầm quan trọng của việc thiết lập lộ trình chuyển đổi toàn cầu sang mật mã hậu lượng tử (PQC) trong ngành tài chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/the-timeline-for-post-quantum-cryptographic-migration)
- Sách trắng về lộ trình chuyển đổi PQC được viết bởi nhóm chuyên gia từ nhiều tổ chức và quốc gia, bao gồm Nhóm Công tác Mật mã Hậu Lượng tử của FS-ISAC, Nhóm Công tác Sẵn sàng Lượng tử (QRWG) thuộc Diễn đàn Canada về Khả năng Phục hồi Hạ tầng Số (CFDIR), và Diễn đàn Tài chính An toàn Lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/the-timeline-for-post-quantum-cryptographic-migration)
- Sách trắng của FS-ISAC hướng tới thúc đẩy sự đồng thuận trong ngành tài chính về nhu cầu hành động phối hợp giữa các bên liên quan chính, thống nhất các bước cần thiết để phát triển sự phối hợp đó, và tạo điều kiện hợp tác bằng cách xác định các mối phụ thuộc lẫn nhau cũng như sự phức tạp của quá trình chuyển đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/the-timeline-for-post-quantum-cryptographic-migration)
- Yêu cầu tuân thủ tiêu chuẩn hậu lượng tử từ các hợp đồng chính phủ Mỹ sẽ lan tỏa xuống cả nhà thầu phụ và nhà cung cấp thông qua các điều khoản FAR, khiến mốc thời gian 2030 áp dụng thực tế cho bất kỳ ai bán hàng cho tổ chức có giao dịch với chính phủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- Tất cả các giám đốc điều hành ngành tài chính được phỏng vấn đều nhận thức được mối đe dọa lượng tử và lãnh đạo tổ chức của họ đã nắm rõ vấn đề này, đây là thay đổi đáng kể so với năm trước. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Tất cả những người tham gia đều đồng ý rằng các chỉ thị hoặc hành động rõ ràng từ cơ quan quản lý sẽ kích hoạt hành động ngay lập tức từ các tổ chức tài chính trong việc chuyển đổi sang mật mã an toàn lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Có sự bất đồng về thời điểm cơ quan quản lý sẽ hành động, với các ước tính dao động từ một đến năm năm. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Khung PQFIF đề xuất triển khai mật mã lai theo từng giai đoạn, trong đó cả thuật toán cổ điển và thuật toán hậu lượng tử chuẩn hóa bởi NIST (như ML-KEM, ML-DSA) hoạt động đồng thời để đảm bảo tương thích ngược. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Dữ liệu có yêu cầu bảo mật lâu dài, bao gồm hồ sơ y tế, dữ liệu tài chính và sở hữu trí tuệ, có thể gặp rủi ro dài hạn do khả năng giải mã bị trì hoãn. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact)
- Cơ quan Giám sát Tài chính Canada (OSFI) đã nâng cao nhận thức về rủi ro liên quan đến lượng tử cho các tổ chức tài chính thông qua một bản tin vào năm 2024, bao gồm các thực hành tốt nhất về kiểm kê mật mã, đánh giá rủi ro, hợp tác nhà cung cấp và tính linh hoạt mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Các tổ chức tài chính cần đánh giá rủi ro và lập kế hoạch chuyển đổi sang mật mã hậu lượng tử (PQC), bao gồm việc đánh giá nguy cơ "thu thập ngay, giải mã sau" và thiết lập lộ trình doanh nghiệp với các cột mốc đo lường được ưu tiên hệ thống quan trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Trong quá trình chuyển đổi, các tổ chức tài chính nên triển khai các giải pháp an toàn lượng tử theo từng giai đoạn, ưu tiên các hệ thống quan trọng và dữ liệu nhạy cảm cần được bảo vệ trong nhiều năm, đồng thời tích hợp tính linh hoạt mật mã để nâng cấp nhanh chóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Việc trì hoãn hành động chuẩn bị cho mật mã hậu lượng tử trong ngành tài chính sẽ làm tăng khả năng chi phí cao hơn, gián đoạn hoạt động và mất niềm tin do nền tảng phức tạp và phụ thuộc nhiều vào bên thứ ba. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Các chuyên gia, cơ quan thiết lập tiêu chuẩn và hiệp hội ngành trên nhiều khu vực pháp lý đã ban hành lộ trình và hướng dẫn chuyển đổi PQC, thường khuyến nghị đạt được mức độ sẵn sàng lượng tử trên tất cả các hệ thống vào năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Nhóm Chuyên gia An ninh mạng G7, trong lộ trình tháng 1 năm 2026 dành cho khu vực tài chính, lưu ý rằng các tổ chức tài chính thường phụ thuộc nhiều vào sản phẩm công nghệ, nhà cung cấp và bên thứ ba, đồng thời việc tiếp cận lộ trình chi tiết của nhà cung cấp là quan trọng để lập kế hoạch chuyển đổi hiệu quả. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- Ngân hàng Thanh toán Quốc tế (BIS) khuyến nghị các tổ chức nên xây dựng một danh mục kiểm kê mật mã toàn diện và sử dụng phương pháp khám phá tự động trên cả môi trường tại chỗ và đám mây. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- Hướng dẫn của FS-ISAC cho khu vực tài chính khuyến nghị các tổ chức đánh giá sản phẩm của bên thứ ba bằng cách xác định xem việc áp dụng PQC có yêu cầu thay đổi phần cứng hay kiến trúc không, sản phẩm sẽ hỗ trợ khả năng linh hoạt mật mã như thế nào, và nhà cung cấp sẽ đưa ra hướng dẫn chuyển đổi gì. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- FS-ISAC coi khả năng linh hoạt mật mã (crypto-agility) là một chiến lược dài hạn gắn liền với tính liên tục kinh doanh, đảm bảo tổ chức vẫn có thể hoạt động nếu mật mã hiện tại bị suy yếu hoặc phá vỡ. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- FS-ISAC khuyến nghị các tổ chức nên kiểm chứng các giải pháp kháng lượng tử trong môi trường được kiểm soát, đo lường tác động hiệu suất, chạy kiểm thử hồi quy và bắt đầu chuyển đổi từ các hệ thống không quan trọng trước khi tiến tới các khu vực quan trọng hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- BIS khuyến nghị các tổ chức phối hợp chuyển đổi với nhà cung cấp, sử dụng thỏa thuận cấp độ dịch vụ để hỗ trợ trách nhiệm giải trình và đưa các yêu cầu an toàn lượng tử vào quy trình mua sắm. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control)
- Các doanh nghiệp nắm giữ dữ liệu mã hóa có giá trị lâu dài cần đánh giá tốc độ triển khai mã hóa hậu lượng tử, vì rủi ro trách nhiệm pháp lý và thiệt hại uy tín gần như chắc chắn sẽ lớn hơn khi các tiêu chuẩn NIST đã có sẵn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- DORA áp dụng cho các thực thể tài chính EU bao gồm ngân hàng, công ty bảo hiểm, công ty đầu tư, nhà cung cấp dịch vụ thanh toán/tiền mã hóa và hạ tầng thị trường, có hiệu lực ràng buộc từ ngày 17 tháng 1 năm 2025. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Các tiêu chuẩn kỹ thuật của DORA (Quy định Ủy quyền (EU) 2024/1774) yêu cầu các thực thể tài chính duy trì chính sách mật mã và cập nhật hoặc thay đổi công nghệ mật mã dựa trên sự phát triển của phân tích mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)

**Dự báo thời điểm xuất hiện máy tính lượng tử đe dọa mật mã**

- Tính toán lượng tử cũng ảnh hưởng đến độ an toàn của các thuật toán mật mã khóa đối xứng, nhưng có thể quản lý được bằng cách tăng kích thước khóa vì thuật toán Grover chỉ cung cấp tốc độ tăng bậc hai. — EEC 1.0 ⚠, 1 nguồn: [1](https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf)
- Định lý Mosca chỉ ra rằng nếu tổng thời gian cần bảo vệ dữ liệu (X năm) và thời gian chuyển đổi sang mật mã an toàn lượng tử (Y năm) lớn hơn thời gian cho đến khi máy tính lượng tử mạnh xuất hiện (Z năm), thì dữ liệu sẽ gặp rủi ro. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/quantum-policy/fs-isac-pqc-migration)
- Chưa ai biết chính xác khi nào máy tính lượng tử có khả năng phá mã sẽ được chế tạo, nhưng các ước tính đang ngày càng rút ngắn lại, do đó FS-ISAC khuyến nghị thời điểm an toàn để bắt đầu chuyển đổi là ngay bây giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/quantum-policy/fs-isac-pqc-migration)
- Điện toán lượng tử được coi là thách thức an ninh nghiêm trọng do khả năng phá vỡ các thuật toán mã hóa hiện tại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.fsisac.com/newsroom/fs-isac-urges-global-coordination-for-migration-to-post-quantum-cryptography-in-financial-services)
- Khảo sát thường niên năm 2024 của Global Risk Institute cho thấy xác suất xuất hiện CRQC vào năm 2030 là khoảng 25% và vào năm 2035 là khoảng 50%. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Kẻ tấn công đang thu thập dữ liệu được mã hóa ngay từ bây giờ với kỳ vọng giải mã khi máy tính lượng tử khả dụng, khiến dữ liệu nhạy cảm cần bảo vệ trên 10 năm đã gặp rủi ro. — EEC 1.0 ⚠, 1 nguồn: [1](https://qramm.org/learn/quantum-threat-timeline.html)
- Tính đến năm 2026, chưa có máy tính lượng tử đủ mạnh (CRQC) nào tồn tại, và nhiều chuyên gia đánh giá xác suất xuất hiện đáng kể nằm trong khoảng 2030 đến 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Ước tính tài nguyên cần thiết để phá vỡ RSA-2048 đã giảm mạnh từ khoảng 20 triệu qubit nhiễu (năm 2019) xuống dưới 1 triệu qubit nhiễu (ước tính năm 2025). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Khảo sát Quantum Threat Timeline của Global Risk Institute năm 2025 ghi nhận mức ước tính 10 năm cao nhất trong lịch sử chuỗi khảo sát, phản ánh tiến bộ gần đây về phần cứng và thuật toán. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Chiến lược 'thu thập ngay, giải mã sau' khiến dữ liệu cần bảo mật lâu dài như hồ sơ y tế, tài chính, pháp lý và bí mật chính phủ đang gặp rủi ro ngay lập tức nếu chỉ được bảo vệ bằng RSA hoặc ECC. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape)
- Máy tính lượng tử có liên quan đến mật mã (CRQC) là những máy có khả năng chạy thuật toán Shor ở quy mô đủ lớn, với hàng nghìn qubit logic chịu lỗi (được hỗ trợ bởi hàng triệu qubit vật lý), để phá vỡ các hệ thống khóa công khai phổ biến như RSA và ECC. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Các thiết bị lượng tử hiện nay vẫn ở kỷ nguyên NISQ và chưa thể đe dọa mật mã cổ điển, nhưng lộ trình ngành dự báo CRQC sẽ xuất hiện trong một đến hai thập kỷ tới, tạo ra rủi ro "thu thập bây giờ, giải mã sau" cho dữ liệu bị đánh chặn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Ước tính hàng năm dựa trên nghiên cứu mới nhất cho thấy kể từ những năm 1980, thời điểm xuất hiện CRQC luôn được ước tính là còn khoảng 15 năm nữa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.splunk.com/en_us/blog/learn/crqcs-cryptographically-relevant-quantum-computers.html)
- Các thiết bị lượng tử hiện tại thuộc kỷ nguyên NISQ với hàng chục đến vài trăm qubit và tỷ lệ lỗi cao, chưa thể phá vỡ RSA hay các hệ mật mã khác; trong khi CRQC sẽ có hàng nghìn qubit hiệu quả đã được sửa lỗi. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/post-quantum/crqc)
- Sự xuất hiện của CRQC chủ yếu đe dọa mật mã khóa công khai, còn mật mã đối xứng chỉ cần điều chỉnh nhỏ như chuyển sang AES-256 hoặc SHA-384/512 thay vì thay thế hoàn toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/post-quantum/crqc)
- Một nghiên cứu năm 2024 ước tính cần khoảng 1730 qubit logic và cỡ 2^36 phép toán cổng lượng tử để phân tích nhân tử modulus RSA 2048-bit trong một lần chạy, và thuật toán này trung bình cần chạy khoảng 40 lần để thành công. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/post-quantum/crqc)
- Chiến lược PQC của Bộ Quốc phòng Mỹ lưu ý rằng gần như mọi tài sản quân sự đang triển khai đều sẽ bị ảnh hưởng ở mức độ nào đó bởi quá trình chuyển đổi mật mã hậu lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html)
- Thách thức chính trong việc chế tạo CRQC nằm ở sự mong manh của các đặc tính lượng tử mà nó cần khai thác để vượt trội hơn máy tính thông thường. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.quintessencelabs.com/hubfs/PDFs/Global-Risk-Institute-Quantum-Threat-Timeline-Report-2024.pdf)
- Sửa lỗi lượng tử (QEC) cho phép sử dụng nhiều qubit vật lý không hoàn hảo để mã hóa thành các qubit logic chất lượng cao và mạnh mẽ. Năm qua đã có những minh chứng mới về tính khả thi của phương pháp này, nhưng việc mở rộng quy mô lên số lượng lớn qubit logic cần thiết cho phân tích mật mã lượng tử vẫn còn rất khó khăn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.quintessencelabs.com/hubfs/PDFs/Global-Risk-Institute-Quantum-Threat-Timeline-Report-2024.pdf)
- Các chuyên gia được khảo sát nhìn chung chấp nhận rằng CRQC cuối cùng sẽ được chế tạo vì chưa phát hiện rào cản cơ bản nào và đã có tiến bộ ổn định, đôi khi nhanh chóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.quintessencelabs.com/hubfs/PDFs/Global-Risk-Institute-Quantum-Threat-Timeline-Report-2024.pdf)
- Tiến bộ trong năm qua khiến nhiều người trong và ngoài cộng đồng nghiên cứu lượng tử nhận ra mối đe dọa lượng tử có thể gần hơn họ nghĩ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.quintessencelabs.com/hubfs/PDFs/Global-Risk-Institute-Quantum-Threat-Timeline-Report-2024.pdf)
- Báo cáo năm 2025 dựa trên đánh giá của 26 chuyên gia điện toán lượng tử toàn cầu, cho thấy lộ trình đe dọa lượng tử đang bị rút ngắn nhờ tiến bộ đáng kể gần đây trong sửa lỗi lượng tử và lưu trữ qubit logic. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025)
- Báo cáo nhấn mạnh tầm quan trọng của việc hiện đại hóa mật mã chủ động để tránh triển khai vội vã và bảo vệ trước các rủi ro dài hạn, bao gồm cả các cuộc tấn công "Thu thập ngay, giải mã sau". — EEC 1.0 ⚠, 1 nguồn: [1](https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025)
- Những người tham gia cũng đồng ý rằng rủi ro và lợi ích của điện toán lượng tử gắn liền với rủi ro và lợi ích của trí tuệ nhân tạo (AI). — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action)
- Báo cáo năm 2024 kết hợp ý kiến từ 32 chuyên gia toàn cầu cho thấy mối đe dọa từ máy tính lượng tử đối với an ninh mạng có thể đến gần hơn so với dự đoán trước đây. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/2024-quantum-threat-timeline-report)
- Tại một thời điểm trong tương lai, máy tính lượng tử sẽ đủ mạnh để phá vỡ các giao thức mã hóa tiêu chuẩn, gây ra vấn đề an ninh nghiêm trọng cho các tổ chức không cập nhật hệ thống mật mã để chống lại tấn công lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/2024-quantum-threat-timeline-report)
- Các chuyên gia được khảo sát cho rằng lộ trình đe dọa lượng tử đã tăng tốc so với các báo cáo trước đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b)
- Do lộ trình đe dọa lượng tử đang tăng tốc, các tổ chức cần hành động ngay lập tức để giải quyết rủi ro an ninh mạng đáng kể này. — EEC 1.0 ⚠, 1 nguồn: [1](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b)
- Các chuyên gia ước tính xác suất xuất hiện máy tính lượng tử có khả năng phá vỡ RSA 2048 vào năm 2034 nằm trong khoảng 17-34%, dù vẫn còn nhiều bất định. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Chiến lược "Harvest Now, Decrypt Later" (HNDL) là mối đe dọa mà đối thủ đang thu thập dữ liệu tài chính mã hóa ngay từ hôm nay với ý định giải mã bằng máy tính lượng tử trong tương lai. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf)
- Máy tính lượng tử có liên quan đến phân tích mật mã (CRQC) được định nghĩa là các máy tính lượng tử có khả năng thực sự tấn công các hệ thống mật mã trong thế giới thực mà việc tấn công bằng máy tính cổ điển là bất khả thi. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems)
- Nhu cầu bảo vệ chống lại máy tính lượng tử có khả năng phân tích mật mã (CRQC) trong tương lai đã được ghi nhận rõ, bắt nguồn từ phát hiện của Peter Shor giữa thập niên 1990 rằng CRQC sẽ phá vỡ các hệ thống khóa công khai đang được sử dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Tiến bộ liên tục trong nghiên cứu điện toán lượng tử từ giới học thuật, ngành công nghiệp và một số chính phủ cho thấy tầm nhìn về điện toán lượng tử cuối cùng sẽ trở thành hiện thực, do đó cần lên kế hoạch và dự trù ngân sách chuyển đổi ngay. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF)
- Máy tính lượng tử có khả năng phá mã (CRQC) là mối đe dọa đáng tin cậy đối với mã hóa bảo vệ hồ sơ tài chính, dữ liệu khách hàng và tài sản quan trọng, tạo ra rủi ro toàn hệ thống cho ngành tài chính do mật mã được nhúng sâu trong hạ tầng số. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Tiến bộ nhanh chóng hướng tới các bộ xử lý lượng tử sửa lỗi và sự cạnh tranh gay gắt giữa các nhà phát triển siêu dẫn hàng đầu đã làm gia tăng rủi ro lượng tử trong năm qua. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Máy tính lượng tử có khả năng phá mã (CRQC) hiện chưa đi vào hoạt động, nhưng việc chuẩn bị chuyển đổi mất nhiều năm do các hệ thống liên kết phức tạp, mốc thời gian CRQC không chắc chắn và các tiêu chuẩn đang phát triển. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.osfi-bsif.gc.ca/en/risks/technology-cyber-risk-management/technology-risk-bulletin/quantum-readiness-phases-timelines)
- Hiện chưa có máy tính lượng tử nào đủ khả năng phá vỡ các thuật toán mật mã, và nghiên cứu do BSI ủy quyền cho thấy việc mở rộng công nghệ lượng tử đến mức liên quan đến mật mã đòi hỏi nỗ lực rất lớn, các bước nhảy vọt ngắn hạn là khó xảy ra. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Nghiên cứu về tình trạng phát triển máy tính lượng tử chỉ ra rằng cần nỗ lực khổng lồ để đạt mức liên quan mật mã, nhưng sự tham gia của các tập đoàn công nghiệp lớn đang thúc đẩy tiến trình này; tuy nhiên, bước nhảy vọt ngắn hạn hướng tới máy tính lượng tử liên quan mật mã được đánh giá là khá khó xảy ra. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Đối với các ứng dụng mật mã xử lý thông tin có thời gian bảo mật dài và yêu cầu an ninh cao, cần hành động ngay lập tức vì nguy cơ dữ liệu bị thu thập trước và giải mã sau bằng máy tính lượng tử ("store now, decrypt later"). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Ước tính lạc quan trung bình về CRQC trong 10 năm đã tăng vọt từ 34% năm 2024 lên 49% năm 2025, tức tăng 15 điểm phần trăm chỉ trong một năm, ngay cả mức sàn bi quan cũng tăng từ 14% lên 28%. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/security-pqc/quantum-threat-timeline-report-2025)
- Đa số chuyên gia tham gia khảo sát cho rằng các nỗ lực nghiên cứu bí mật (do nhà nước hậu thuẫn hoặc các tác nhân xấu) có thể đẩy nhanh mốc thời gian đe dọa lượng tử thêm hai năm hoặc hơn, và 27% ước tính tác động vượt quá ba năm. — EEC 1.0 ⚠, 1 nguồn: [1](https://postquantum.com/security-pqc/quantum-threat-timeline-report-2025)
- Tính đến năm 2026, chưa có máy tính lượng tử nào đủ khả năng phá vỡ mật mã khóa công khai (CRQC), và các máy tính lượng tử lớn nhất hiện nay vẫn còn cách mục tiêu này nhiều thế hệ. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Để phá vỡ RSA-2048 cần hàng nghìn qubit logic được sửa lỗi chạy các mạch sâu, trong khi các máy tốt nhất hiện nay chỉ có vài chục qubit logic. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Các thuật toán tốt hơn đã giảm ước tính chi phí qubit vật lý để phá RSA-2048 từ khoảng 20 triệu xuống dưới một triệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Mối đe dọa "thu thập ngay, giải mã sau" đang hiện hữu vì đối thủ có thể lưu trữ dữ liệu mã hóa hôm nay và giải mã khi CRQC xuất hiện, khiến các bí mật dài hạn gặp rủi ro ngay lập tức. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Bất kỳ dữ liệu nào bị đánh cắp trong năm 2026 không cần máy tính lượng tử để trở nên hữu ích vào năm 2035, mà chỉ cần sự kiên nhẫn, đây là lập luận mạnh nhất cho việc chuyển đổi sang mật mã an toàn lượng tử trước khi CRQC xuất hiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer)
- Các thuật toán phân tích mật mã hiện tại yêu cầu mạch lượng tử có kích thước vượt quá khả năng của các máy tính lượng tử hiện tại và tương lai gần, và sẽ cần đến sửa lỗi lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Có kỳ vọng đáng tin cậy rằng máy tính lượng tử sẽ có khả năng thực hiện các phép tính mang lại tác động kinh tế trước khi chúng có khả năng thực hiện các phép tính liên quan đến phá vỡ mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Nếu máy tính lượng tử mở rộng quy mô nhanh hơn thời gian các tổ chức cần để chuyển đổi sang hệ thống mật mã hậu lượng tử, rủi ro đặt ra là rất lớn; ngược lại nếu chậm hơn thì rủi ro ở mức tối thiểu hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2401.16317v2)
- Các chuyên gia đánh giá điện toán lượng tử có thể làm suy giảm độ an toàn của nhiều thuật toán bảo mật. — EEC 1.0 ⚠, 1 nguồn: [1](https://vnexpress.net/viet-nam-chuan-bi-cho-ky-nguyen-mat-ma-hau-luong-tu-5100045.html)
- NIST cảnh báo rằng nếu các máy tính lượng tử quy mô lớn được chế tạo, chúng sẽ có khả năng phá vỡ nhiều hệ thống mật mã khóa công khai đang được sử dụng hiện nay, gây tổn hại nghiêm trọng đến tính bảo mật và toàn vẹn của truyền thông số. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Dữ liệu đã bị xâm phạm dù hiện tại kẻ xấu chưa thể giải mã vẫn có nguy cơ bị giải mã trong tương lai để khai thác thông tin hữu ích theo chiến thuật 'thu thập bây giờ, giải mã sau'. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hklaw.com/en/insights/publications/2024/08/nist-releases-three-post-quantum-cryptography-standards)
- Dữ liệu bị chặn trên liên kết mạng hiện nay có thể được lưu trữ và giải mã ngược lại sau khi một máy tính lượng tử có liên quan về mặt mật mã (CRQC) xuất hiện, tạo ra rủi ro 'thu thập bây giờ, giải mã sau'. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)

**Hướng dẫn chuyển đổi mật mã hậu lượng tử của ETSI, ENISA châu Âu**

- Hướng dẫn quốc gia của Đức nhắm đến các cơ quan chính phủ liên bang, bang, địa phương cũng như các tổ chức, doanh nghiệp bao gồm cả nhà vận hành hạ tầng trọng yếu. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- Lộ trình khuyến nghị các hệ thống có rủi ro cao cần hoàn tất chuyển đổi sang phương pháp an toàn lượng tử chậm nhất vào cuối năm 2030, và toàn bộ quá trình chuyển đổi cần được hoàn thành phần lớn vào năm 2035. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- Các biện pháp được khuyến nghị bao gồm thiết lập trách nhiệm rõ ràng và thời hạn bắt buộc cho việc chuyển đổi, đánh giá rủi ro lượng tử một cách hệ thống, và sự tham gia sớm của các nhà sản xuất cùng chuỗi cung ứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- Hướng dẫn nhấn mạnh tầm quan trọng của tính linh hoạt mật mã (cryptoagility), cho phép thay thế nhanh chóng và có kiểm soát các quy trình mật mã hoặc thiết lập của chúng khi có hiểu biết mới hoặc tình huống đe dọa thay đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- Trí tuệ nhân tạo đang làm tăng tốc độ trong nghiên cứu bảo mật và đẩy nhanh các phương thức tấn công vào quy trình mật mã, khiến tính linh hoạt mật mã càng trở nên quan trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://thequantuminsider.com/2026/10/16/transition-post-quantum-cryptography-national-eu-roadmap-guideline)
- BSI hoan nghênh các hoạt động tiêu chuẩn hóa mật mã hậu lượng tử của NIST, coi đây là yếu tố thúc đẩy đáng kể nghiên cứu về thuật toán kháng lượng tử, và BSI theo dõi sát sao các diễn biến này trong mạng lưới quốc tế về mật mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Theo quan điểm của BSI, câu hỏi "liệu" hay "khi nào" có máy tính lượng tử không còn là trọng tâm, vì mật mã hậu lượng tử sẽ trở thành tiêu chuẩn trong dài hạn; các tổ chức nên bắt đầu cân nhắc từ sớm và liên tục trong khuôn khổ quản lý rủi ro về thời điểm chuyển đổi sang thuật toán kháng lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- BSI khuyến nghị chú trọng "cryptoagility" (tính linh hoạt mật mã) khi phát triển và bảo trì ứng dụng, đảm bảo cơ chế mật mã đủ linh hoạt để thay thế thuật toán khi cần, đặc biệt trước mối đe dọa từ máy tính lượng tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2)
- Ủy ban Châu Âu đã thông qua Khuyến nghị (EU) 2024/1101 vào ngày 11 tháng 4 năm 2024, yêu cầu các Quốc gia Thành viên phối hợp chuyển đổi sang mật mã hậu lượng tử thay vì di chuyển độc lập. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Nhóm Hợp tác NIS đã công bố Lộ trình Triển khai Phối hợp vào tháng 6 năm 2025 với ba mốc thời gian cụ thể: 2026, 2030 và 2035, nhắm đến các Quốc gia Thành viên và nhà vận hành hạ tầng quan trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Vào tháng 1 năm 2026, Ủy ban Châu Âu đề xuất sửa đổi NIS2 qua COM(2026) 13, bổ sung Điều 7(2)(k) mới yêu cầu rõ ràng các Quốc gia Thành viên đưa chính sách chuyển đổi mật mã hậu lượng tử vào chiến lược an ninh mạng quốc gia. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Đến ngày 31 tháng 12 năm 2026, các Quốc gia Thành viên phải hoàn thành kế hoạch triển khai PQC quốc gia bao gồm nhận diện bên liên quan, lập bản đồ phụ thuộc mật mã, phân tích rủi ro lượng tử, đánh giá chuỗi cung ứng và kiểm kê mật mã; đồng thời bắt đầu các dự án thí điểm cho trường hợp sử dụng rủi ro cao và trung bình. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Đến ngày 31 tháng 12 năm 2030, quá trình chuyển đổi PQC phải hoàn tất đối với các trường hợp sử dụng rủi ro cao, và khả năng linh hoạt mật mã (crypto-agility) trở thành yêu cầu mặc định cho sản phẩm mới theo Đạo luật Phục hồi Không gian mạng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)
- Đến ngày 31 tháng 12 năm 2035, việc di chuyển phải hoàn tất cho các trường hợp sử dụng rủi ro trung bình và cơ bản hoàn tất cho rủi ro thấp ở những nơi khả thi về kỹ thuật và kinh tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ssh.com/academy/the-eu-post-quantum-cryptography-roadmap-deadlines-and-what-they-mean-for-critical-infrastructure)

## Nguồn

1. **NIST Post-Quantum Cryptography Standards: Complete Guide to FIPS 203, 204, 205 | QRAMM** · <https://qramm.org/learn/nist-pqc-standards.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [3], [4] — nhóm này tính là một xác nhận, không phải nhiều.
2. **NIST PQC Standards Explained: FIPS 203, 204, 205 | Encryption Consulting** · <https://www.encryptionconsulting.com/nist-pqc-standards-fips-203-204-205>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
3. **NIST Post-Quantum Cryptography Update** · <https://pkic.org/content-media/events/2025/pqc-conference-austin-us/WED_PLENARY_1000_Bill-N_Andrew-R_NIST-PQ-Crypto-Update.pdf>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [1], [4], [12] — nhóm này tính là một xác nhận, không phải nhiều.
4. **Động thái của Hoa Kỳ về mật mã hậu lượng tử** · <https://antoanthongtin.vn/tin/dong-thai-cua-hoa-ky-ve-mat-ma-hau-luong-tu>
   - chưa phân loại · đăng 2025-08-27 · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [1], [3] — nhóm này tính là một xác nhận, không phải nhiều.
5. **Post-Quantum Cryptography Now Has Deadlines · OpenSSL Corporation** · <https://openssl-corporation.org/blog/post-quantum-cryptography-now-has-deadlines.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
6. **Cryptographically Relevant Quantum Computer: Complete 2026 Guide** · <https://quantumzeitgeist.com/cryptographically-relevant-quantum-computer>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
7. **Migration to Post Quantum Cryptography** · <https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Migration_to_Post_Quantum_Cryptography.pdf?__blob=publicationFile&v=2>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
8. **Quantum Computing Threat Timeline: When Will Quantum Computers Break Encryption? | QRAMM** · <https://qramm.org/learn/quantum-threat-timeline.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
9. **Post-Quantum Cryptography for Banks | QuantumGate** · <https://quantumgate.ae/post-quantum-cryptography-banks-managing-cryptography-you-dont-control>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
10. **CRQC Timelines: When Will Quantum Break Encryption?** · <https://www.encryptionconsulting.com/education-center/crqc-timelines-quantum-threat-landscape>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
11. **[PDF] NSM-10 and the Transition to Post-Quantum Cryptography** · <https://csrc.nist.gov/csrc/media/Presentations/2024/u-s-government-s-transition-to-pqc/images-media/presman-govt-transition-pqc2024.pdf>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
12. **[PDF] M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf** · <https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [3], [13] — nhóm này tính là một xác nhận, không phải nhiều.
13. **White House begins transition to post-quantum cryptography for federal agencies, conducts inventory of cryptographic systems - Industrial Cyber** · <https://industrialcyber.co/news/white-house-begins-transition-to-post-quantum-cryptography-for-federal-agencies-conducts-inventory-of-cryptographic-systems>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [12] — nhóm này tính là một xác nhận, không phải nhiều.
14. **Quantum Security Deadlines are Here - What Happens Next?** · <https://thequantuminsider.com/2026/05/08/post-quantum-migration-timelines-government-industry-impact>
   - chưa phân loại · đăng 2026-05-08 · lấy qua API tìm kiếm · đã lấy được toàn văn
15. **CSA_CNSA_2.0_ALGORITHMS.PDF** · <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
16. **FS-ISAC’s New Roadmap for Post-Quantum Migration in Finance** · <https://postquantum.com/quantum-policy/fs-isac-pqc-migration>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
17. **Post-Quantum Financial Infrastructure: A Roadmap for the Quantum-Safe Transition of Global Financial** · <https://www.sec.gov/files/cft-written-input-daniel-bruno-corvelo-costa-090325.pdf>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
18. **Ban Cơ yếu Chính phủ công bố 3 dự thảo tiêu chuẩn quốc ...** · <https://tuoitre.vn/lam-chu-cong-nghe-loi-mat-ma-ban-co-yeu-chinh-phu-cong-bo-3-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-10026101711493724.htm>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
19. **Chặn nguy cơ máy tính lượng tử phá vỡ mật mã, đe dọa bí ...** · <https://thanhnien.vn/chan-nguy-co-may-tinh-luong-tu-pha-vo-mat-ma-de-doa-bi-mat-quoc-gia-185261017175735263.htm>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
20. **Hội thảo "Công bố 03 dự thảo tiêu chuẩn quốc gia về mật ...** · <https://bcy.gov.vn/tin-tuc-su-kien/hoi-thao-cong-bo-03-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-929349>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [21] — nhóm này tính là một xác nhận, không phải nhiều.
21. **Công bố 3 dự thảo tiêu chuẩn quốc gia về mật mã hậu ...** · <https://baochinhphu.vn/cong-bo-3-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-102261017123102369.htm>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [20] — nhóm này tính là một xác nhận, không phải nhiều.
22. **Làm chủ công nghệ lõi mật mã: Ban Cơ yếu Chính phủ ...** · <https://baomoi.com/lam-chu-cong-nghe-loi-mat-ma-ban-co-yeu-chinh-phu-cong-bo-3-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-c56290945.epi>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
23. **Ban Cơ yếu Chính phủ công bố 3 dự thảo tiêu chuẩn quốc ...** · <https://vov1.vov.vn/khoa-hoc-cong-nghe/tin-khoa-hoc-cong-nghe/ban-co-yeu-chinh-phu-cong-bo-3-du-thao-tieu-chuan-quoc-gia-ve-mat-ma-hau-luong-tu-137282.vov>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
24. **Việt Nam chuẩn bị cho kỷ nguyên mật mã hậu lượng tử** · <https://vnexpress.net/viet-nam-chuan-bi-cho-ky-nguyen-mat-ma-hau-luong-tu-5100045.html>
   - báo chí · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
25. **Hội thảo Giới thiệu thuật toán chữ ký số kháng lượng tử VN ...** · <https://bcy.gov.vn/tin-tuc-su-kien/hoi-thao-gioi-thieu-thuat-toan-chu-ky-so-khang-luong-tu-vn-pqsign-cua-ban-co-yeu-chinh-phu-va-le-929103>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
26. **Đề án “Phát triển hệ thống mật mã kháng lượng tử giai ...** · <https://bcy.gov.vn/phat-trien-khoa-hoc-cong-nghe-doi-moi-sang-tao-va-chuyen-doi-so/de-an-phat-trien-he-thong-mat-ma-khang-luong-tu-giai-doan-2026-2035-929229>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
27. **Quantum Threat Timeline Research Report 2025 - Publication** · <https://www.evolutionq.com/publications/quantum-threat-timeline-research-report-2025>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
28. **Quantum Threat Timeline Report 2025 - Global Risk Institute** · <https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
29. **Quantum Threat Timeline Report 2025: Record Predictions, But Can the Survey Keep Up?** · <https://postquantum.com/security-pqc/quantum-threat-timeline-report-2025>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
30. **Quantum-Readiness: Migration to Post-Quantum Cryptography · Homeland Security & Defense Library** · <https://www.hsdl.org/document/881410>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
31. **Quantum Threat TImeline Report 2024** · <https://www.quintessencelabs.com/hubfs/PDFs/Global-Risk-Institute-Quantum-Threat-Timeline-Report-2024.pdf>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
32. **ENISA PQC Webinars - How is Estonia approaching the Post-Quantum Cryptography transition? | ENISA** · <https://www.enisa.europa.eu/events/enisa-pqc-webinars-how-is-estonia-approaching-the-post-quantum-cryptography-transition>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn

## Phụ lục — cách đo độ độc lập của bằng chứng

Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói cùng nội dung bằng lời thường.

Trong danh sách trích dẫn, các nguồn nối bằng `≡` thuộc **cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. Ví dụ `[1≡2≡3][4]` = 4 nguồn nhưng chỉ 2 bằng chứng hữu hiệu.

| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `d801f9a3` | 6 | 4.14 | 0.69 | 0.63 | 4 | `cluster_design_effect` |
| 2 | `1aec5f1d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 7 | `84447e8a` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 8 | `07dca0a0` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 10 | `32b4ad29` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| 3 | `7dffa6b8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 4 | `01a98ffd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 5 | `91b44fe2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 6 | `16048624` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `04c305c8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ea37cefa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `679e1ebf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c017f488` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c9fd7c62` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f8dcfa54` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `23022ea4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `76ceb969` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `75f410f4` | 2 | 1.02 ⚠ | 0.51 | 0.02 | 1 | `cluster_design_effect` |
| — | `3f787159` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `57984517` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `acc9e33b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `12213297` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 27 | `dcaf5389` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 28 | `2bf6c4d5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `85c0a01e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d6d937f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 11 | `486de820` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `abcea1b9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5a79dc9e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e187d5a2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `caaddb89` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cd1990ae` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 15 | `0deefb7f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 16 | `67d313dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 17 | `de617a93` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d7066ea` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `68ed3c63` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `125bfde4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6a2a3411` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4c61a2a4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `965d3935` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `92b0205b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5dfa1ffe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 20 | `312fe34e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 22 | `581a7a19` | 4 | 3.01 | 0.75 | 0.67 | 3 | `cluster_design_effect` |
| 31 | `4cb112c8` | 5 | 5.00 | 1.00 | 1.00 | 5 | `cluster_design_effect` |
| — | `fb04bf80` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 9 | `07113cf8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `355e3f0c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0759bfa4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 18 | `4f0bdfb3` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 32 | `59b00fe8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b568d35a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ee68bfbf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `34f1ba1c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `89baa8e0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1b545748` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6fb57a52` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `692b16e3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f8c705fa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `75a0df0c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `899b9e17` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5dcd9875` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `35a9ddbb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e6abd733` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1c287d36` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f78341c3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a157231a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 37 | `658be90e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 38 | `86312ca9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 39 | `b818c617` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 34 | `dfdb8120` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 12 | `93b8063b` | 2 | 1.03 ⚠ | 0.51 | 0.03 | 1 | `cluster_design_effect` |
| — | `7474a3ed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `76c51a23` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e7c07351` | 2 | 1.02 ⚠ | 0.51 | 0.02 | 1 | `cluster_design_effect` |
| — | `4da23e0e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3202b09b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `59e3d97d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e207ba10` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a3a6429c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `175466bf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 40 | `52aad6c2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ede18c07` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b4ba050f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1ce9553e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `99cc8bf4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a2e25e0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `87f061bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `19c019f4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 36 | `e500c40e` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 43 | `b2b592a1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 44 | `7d8d8179` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aac899d6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e0076d9f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 41 | `55a13323` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `05503746` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bc84734c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bc8802a7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `18d310c2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9366f3ed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `11032fe5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `70c34e71` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3ab2a394` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e8fa3a42` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f7eb40f5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5fcde1c3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b6526d0f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e6175888` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9e2715b8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `98649227` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 19 | `a4cd62f5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d2f16b76` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bac51e52` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fde60b79` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d9fbe60e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ba10c888` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `61becfe7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 23 | `6cbe724f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8490a3fb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8a77c1fd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 14 | `98706e00` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `a6cdf3dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3ce68278` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 42 | `438f8787` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f8fce3ee` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3bcff3ad` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1e7e3bc7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ff5b04b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4f5b9339` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d462d179` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3e2ccede` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d4add0e2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c68f1726` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `834f9640` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `776545b1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f838a89` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b80c4e0b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e79a4ffa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bbc3c194` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f28a261f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a67d3c4f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5eb6a9b2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bb84212a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aab7e2e3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `86a8f3bc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `614d0b16` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e607227d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `858f8d1a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `31e5a208` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2211bb08` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dd8627e8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d67a7cbe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `22ec984a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2399a8a3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0f66bb05` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f32ac087` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2dccc91f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `517d77ed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `85d24770` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d0a93c09` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `581d83f8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8fdf4bad` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3df18f7c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `34f551fd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bfa3d93b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `eab85566` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3e272c9d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `02fe7416` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 24 | `61e262ca` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `40a5911a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `522a9e64` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5b2d50ca` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `934c7028` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1611c165` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `942b0dfe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1c8e00a1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `68f677f7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `13db23d7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c8f6f72b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fe4754bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `93eb5b10` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d4b1e17` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `95e08c9f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 25 | `4d26c830` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `47d05357` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `be7c1888` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `44162ba2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e4ba3ec3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `adc5cc4f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `57b9aff4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1bb98698` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `94cc6c62` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `74e2efdc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 26 | `59923120` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |

Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi trừ phần phụ thuộc; `EIR` = EEC/n. Nhận định có `EEC` < 3 bị đánh dấu ⚠ vì thực tế dựa trên chưa tới 3 nguồn độc lập.

### Phân rã cụm phụ thuộc

Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ thuộc trung bình trong cụm.

- Nhận định 1 (`d801f9a3`), 4 cụm / 6 bằng chứng:
  - 3 bằng chứng, w̄ = 0.81, đại diện `2cc1bdcf` — nối bởi `cross_lingual_equivalence`×2, `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f177db3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `1ab386be`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e0a835b2`
- Nhận định 2 (`1aec5f1d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13ef3d88`
- Nhận định 7 (`84447e8a`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a2e276e7`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c4751980`
- Nhận định 8 (`07dca0a0`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c393ea63`
  - 1 bằng chứng, w̄ = 0.00, đại diện `818ad3a5`
- Nhận định 10 (`32b4ad29`), 4 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fe4b351f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c20010c7`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f76c6d1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `592555e3`
- Nhận định 3 (`7dffa6b8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `73094758`
- Nhận định 4 (`01a98ffd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `74c01e5c`
- Nhận định 5 (`91b44fe2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `89f638bb`
- Nhận định 6 (`16048624`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `48006739`
- Nhận định (không có trong báo cáo) (`04c305c8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b66b222`
- Nhận định (không có trong báo cáo) (`ea37cefa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ffe6995f`
- Nhận định (không có trong báo cáo) (`679e1ebf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7d9d7d82`
- Nhận định (không có trong báo cáo) (`c017f488`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a61bea12`
- Nhận định (không có trong báo cáo) (`c9fd7c62`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e7ab3327`
- Nhận định (không có trong báo cáo) (`f8dcfa54`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d87e90c2`
- Nhận định (không có trong báo cáo) (`23022ea4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a640c90`
- Nhận định (không có trong báo cáo) (`76ceb969`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `413c3221`
- Nhận định (không có trong báo cáo) (`75f410f4`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.95, đại diện `3e2dc41e` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`3f787159`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c68d7978`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2f26464a`
- Nhận định (không có trong báo cáo) (`57984517`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c992427c`
- Nhận định (không có trong báo cáo) (`acc9e33b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7a4e3d7`
- Nhận định (không có trong báo cáo) (`12213297`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `20abccaf`
- Nhận định 27 (`dcaf5389`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `81688784`
- Nhận định 28 (`2bf6c4d5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b56bfacc`
- Nhận định (không có trong báo cáo) (`85c0a01e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `04134213`
- Nhận định (không có trong báo cáo) (`7d6d937f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3031c4fd`
- Nhận định 11 (`486de820`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `690e312b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ea9ca775`
- Nhận định (không có trong báo cáo) (`abcea1b9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `66cbd398`
- Nhận định (không có trong báo cáo) (`5a79dc9e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `378cca05`
- Nhận định (không có trong báo cáo) (`e187d5a2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `32753c81`
- Nhận định (không có trong báo cáo) (`caaddb89`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `16d9b7ff`
- Nhận định (không có trong báo cáo) (`cd1990ae`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eb64a22b`
- Nhận định 15 (`0deefb7f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0400a2ba`
- Nhận định 16 (`67d313dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `33e01e89`
- Nhận định 17 (`de617a93`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7184bcc9`
- Nhận định (không có trong báo cáo) (`7d7066ea`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5c49a4c1`
- Nhận định (không có trong báo cáo) (`68ed3c63`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f3596251`
- Nhận định (không có trong báo cáo) (`125bfde4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `623207b8`
- Nhận định (không có trong báo cáo) (`6a2a3411`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `58ad76e5`
- Nhận định (không có trong báo cáo) (`4c61a2a4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ed95e2e3`
- Nhận định (không có trong báo cáo) (`965d3935`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf1631f7`
- Nhận định (không có trong báo cáo) (`92b0205b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `906eb23a`
- Nhận định (không có trong báo cáo) (`5dfa1ffe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `92fce8ae`
- Nhận định 20 (`312fe34e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9790592b`
- Nhận định 22 (`581a7a19`), 3 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ae6e710c`
  - 2 bằng chứng, w̄ = 0.97, đại diện `2982e63d` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `9c02c434`
- Nhận định 31 (`4cb112c8`), 5 cụm / 5 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `27b9d35f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0e69cc25`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ec80a231`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e6d9fd57`
  - 1 bằng chứng, w̄ = 0.00, đại diện `dffb5ddb`
- Nhận định (không có trong báo cáo) (`fb04bf80`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `efccb195`
- Nhận định 9 (`07113cf8`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1946652b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4cf74400`
- Nhận định (không có trong báo cáo) (`355e3f0c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `371140ba`
- Nhận định (không có trong báo cáo) (`0759bfa4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3324b7c5`
- Nhận định 18 (`4f0bdfb3`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6131f260`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3d37fff9`
- Nhận định 32 (`59b00fe8`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2689f9d0`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c4fdfbfa`
- Nhận định (không có trong báo cáo) (`b568d35a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9172c6c`
- Nhận định (không có trong báo cáo) (`ee68bfbf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9a7997f7`
- Nhận định (không có trong báo cáo) (`34f1ba1c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `302cfd73`
- Nhận định (không có trong báo cáo) (`89baa8e0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d781b602`
- Nhận định (không có trong báo cáo) (`1b545748`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1116421a`
- Nhận định (không có trong báo cáo) (`6fb57a52`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bbf44a2c`
- Nhận định (không có trong báo cáo) (`692b16e3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a29189f2`
- Nhận định (không có trong báo cáo) (`f8c705fa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6ba4db4e`
- Nhận định (không có trong báo cáo) (`75a0df0c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ecfe101d`
- Nhận định (không có trong báo cáo) (`899b9e17`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `091041bd`
- Nhận định (không có trong báo cáo) (`5dcd9875`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13f42209`
- Nhận định (không có trong báo cáo) (`35a9ddbb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `23632742`
- Nhận định (không có trong báo cáo) (`e6abd733`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ad019868`
- Nhận định (không có trong báo cáo) (`1c287d36`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `259f290b`
- Nhận định (không có trong báo cáo) (`f78341c3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f89dfd9`
- Nhận định (không có trong báo cáo) (`a157231a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f013ebaa`
- Nhận định 37 (`658be90e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1876c049`
- Nhận định 38 (`86312ca9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9cf75d02`
- Nhận định 39 (`b818c617`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f2172ab3`
- Nhận định 34 (`dfdb8120`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e708d0a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f12c6032`
- Nhận định 12 (`93b8063b`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.95, đại diện `3090240c` — nối bởi `citation_or_quote`
- Nhận định (không có trong báo cáo) (`7474a3ed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fda63b30`
- Nhận định (không có trong báo cáo) (`76c51a23`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4c8ba8bc`
- Nhận định (không có trong báo cáo) (`e7c07351`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.96, đại diện `f8ab682f` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`4da23e0e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `785fed0d`
- Nhận định (không có trong báo cáo) (`3202b09b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4aec0f58`
- Nhận định (không có trong báo cáo) (`59e3d97d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `66ba9809`
- Nhận định (không có trong báo cáo) (`e207ba10`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e0a37398`
- Nhận định (không có trong báo cáo) (`a3a6429c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `775d9eb0`
- Nhận định (không có trong báo cáo) (`175466bf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e9f5fcd0`
- Nhận định 40 (`52aad6c2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `52ea997a`
- Nhận định (không có trong báo cáo) (`ede18c07`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f4426f0f`
- Nhận định (không có trong báo cáo) (`b4ba050f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ba8ee3e7`
- Nhận định (không có trong báo cáo) (`1ce9553e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `39155e2e`
- Nhận định (không có trong báo cáo) (`99cc8bf4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2ae3d47e`
- Nhận định (không có trong báo cáo) (`a2e25e0d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `68b3b1f4`
- Nhận định (không có trong báo cáo) (`87f061bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `12db4471`
- Nhận định (không có trong báo cáo) (`19c019f4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `879e2932`
- Nhận định 36 (`e500c40e`), 3 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eb879090`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3f4e3a4b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef13b2c6`
- Nhận định 43 (`b2b592a1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05c62871`
- Nhận định 44 (`7d8d8179`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9538ca7`
- Nhận định (không có trong báo cáo) (`aac899d6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ac7f9b28`
- Nhận định (không có trong báo cáo) (`e0076d9f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e8987b5a`
- Nhận định 41 (`55a13323`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f54a316e`
- Nhận định (không có trong báo cáo) (`05503746`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6307f816`
- Nhận định (không có trong báo cáo) (`bc84734c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `83d3d4e7`
- Nhận định (không có trong báo cáo) (`bc8802a7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `82c62e76`
- Nhận định (không có trong báo cáo) (`18d310c2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f54c10b7`
- Nhận định (không có trong báo cáo) (`9366f3ed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8f77598f`
- Nhận định (không có trong báo cáo) (`11032fe5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aaf7caa7`
- Nhận định (không có trong báo cáo) (`70c34e71`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `24c63b82`
- Nhận định (không có trong báo cáo) (`3ab2a394`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e9053af5`
- Nhận định (không có trong báo cáo) (`e8fa3a42`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ebf9e975`
- Nhận định (không có trong báo cáo) (`f7eb40f5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `32598d04`
- Nhận định (không có trong báo cáo) (`5fcde1c3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8bee0dad`
- Nhận định (không có trong báo cáo) (`b6526d0f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `283ab6b7`
- Nhận định (không có trong báo cáo) (`e6175888`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7e0498dc`
- Nhận định (không có trong báo cáo) (`9e2715b8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c1704d99`
- Nhận định (không có trong báo cáo) (`98649227`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dcebda1a`
- Nhận định 19 (`a4cd62f5`), 1 cụm / 1 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `e9e839b9` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`d2f16b76`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cee1b859`
- Nhận định (không có trong báo cáo) (`bac51e52`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c1024f3b`
- Nhận định (không có trong báo cáo) (`fde60b79`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d707b9bf`
- Nhận định (không có trong báo cáo) (`d9fbe60e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c37545b9`
- Nhận định (không có trong báo cáo) (`ba10c888`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e237bec5`
- Nhận định (không có trong báo cáo) (`61becfe7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aab96f76`
- Nhận định 23 (`6cbe724f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0c3937b1`
- Nhận định (không có trong báo cáo) (`8490a3fb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `35c97f41`
- Nhận định (không có trong báo cáo) (`8a77c1fd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e61306c`
- Nhận định 14 (`98706e00`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `659c7f5c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `7eefcc97`
- Nhận định (không có trong báo cáo) (`a6cdf3dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `055175b0`
- Nhận định (không có trong báo cáo) (`3ce68278`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e0718314`
- Nhận định 42 (`438f8787`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b1c4ef42`
- Nhận định (không có trong báo cáo) (`f8fce3ee`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a44d5875`
- Nhận định (không có trong báo cáo) (`3bcff3ad`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a5221e8a`
- Nhận định (không có trong báo cáo) (`1e7e3bc7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b45c0116`
- Nhận định (không có trong báo cáo) (`ff5b04b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0a9d3402`
- Nhận định (không có trong báo cáo) (`4f5b9339`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `04eb6fd5`
- Nhận định (không có trong báo cáo) (`d462d179`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `30f332f1`
- Nhận định (không có trong báo cáo) (`3e2ccede`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `47dc0ddd`
- Nhận định (không có trong báo cáo) (`d4add0e2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `116f99cf`
- Nhận định (không có trong báo cáo) (`c68f1726`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f4615216`
- Nhận định (không có trong báo cáo) (`834f9640`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d4105a05`
- Nhận định (không có trong báo cáo) (`776545b1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `60007574`
- Nhận định (không có trong báo cáo) (`7f838a89`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `620ba90b`
- Nhận định (không có trong báo cáo) (`b80c4e0b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `26eb78a0`
- Nhận định (không có trong báo cáo) (`e79a4ffa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `01ff9845`
- Nhận định (không có trong báo cáo) (`bbc3c194`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2f2c3359`
- Nhận định (không có trong báo cáo) (`f28a261f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05717391`
- Nhận định (không có trong báo cáo) (`a67d3c4f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc2c4c3a`
- Nhận định (không có trong báo cáo) (`5eb6a9b2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a685fb3`
- Nhận định (không có trong báo cáo) (`bb84212a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `85695703`
- Nhận định (không có trong báo cáo) (`aab7e2e3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cfda5f6f`
- Nhận định (không có trong báo cáo) (`86a8f3bc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4d8c87ec`
- Nhận định (không có trong báo cáo) (`614d0b16`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ccf47989`
- Nhận định (không có trong báo cáo) (`e607227d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b8d9f399`
- Nhận định (không có trong báo cáo) (`858f8d1a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `662ab664`
- Nhận định (không có trong báo cáo) (`31e5a208`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0ffce827`
- Nhận định (không có trong báo cáo) (`2211bb08`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f355abda`
- Nhận định (không có trong báo cáo) (`dd8627e8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d2d2f5fb`
- Nhận định (không có trong báo cáo) (`d67a7cbe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3999b486`
- Nhận định (không có trong báo cáo) (`22ec984a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ee531bea`
- Nhận định (không có trong báo cáo) (`2399a8a3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef5bcc2e`
- Nhận định (không có trong báo cáo) (`0f66bb05`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `16344324`
- Nhận định (không có trong báo cáo) (`f32ac087`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dc160f62`
- Nhận định (không có trong báo cáo) (`2dccc91f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e4accb3`
- Nhận định (không có trong báo cáo) (`517d77ed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ea0b5bdc`
- Nhận định (không có trong báo cáo) (`85d24770`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dcb15f39`
- Nhận định (không có trong báo cáo) (`d0a93c09`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7cebc9cc`
- Nhận định (không có trong báo cáo) (`581d83f8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `95d22b1c`
- Nhận định (không có trong báo cáo) (`8fdf4bad`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1721e9c0`
- Nhận định (không có trong báo cáo) (`3df18f7c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1b401613`
- Nhận định (không có trong báo cáo) (`34f551fd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2df9bf07`
- Nhận định (không có trong báo cáo) (`bfa3d93b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `58ba21c5`
- Nhận định (không có trong báo cáo) (`eab85566`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3428b834`
- Nhận định (không có trong báo cáo) (`3e272c9d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a2d3c506`
- Nhận định (không có trong báo cáo) (`02fe7416`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `82105094`
- Nhận định 24 (`61e262ca`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c769fa85`
- Nhận định (không có trong báo cáo) (`40a5911a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d69534c0`
- Nhận định (không có trong báo cáo) (`522a9e64`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b5f7265d`
- Nhận định (không có trong báo cáo) (`5b2d50ca`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `db8c3e8a`
- Nhận định (không có trong báo cáo) (`934c7028`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `29c19f12`
- Nhận định (không có trong báo cáo) (`1611c165`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a50141aa`
- Nhận định (không có trong báo cáo) (`942b0dfe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3bae96c5`
- Nhận định (không có trong báo cáo) (`1c8e00a1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b6970445`
- Nhận định (không có trong báo cáo) (`68f677f7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b34fed23`
- Nhận định (không có trong báo cáo) (`13db23d7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c6751cf1`
- Nhận định (không có trong báo cáo) (`c8f6f72b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bb6e884d`
- Nhận định (không có trong báo cáo) (`fe4754bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5817b1bd`
- Nhận định (không có trong báo cáo) (`93eb5b10`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `595ffabd`
- Nhận định (không có trong báo cáo) (`6d4b1e17`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1902a02c`
- Nhận định (không có trong báo cáo) (`95e08c9f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7357427e`
- Nhận định 25 (`4d26c830`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a4e27ddc`
- Nhận định (không có trong báo cáo) (`47d05357`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d5cf3243`
- Nhận định (không có trong báo cáo) (`be7c1888`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1aba8ebe`
- Nhận định (không có trong báo cáo) (`44162ba2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0ceb478d`
- Nhận định (không có trong báo cáo) (`e4ba3ec3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `217fe8da`
- Nhận định (không có trong báo cáo) (`adc5cc4f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0e10f89d`
- Nhận định (không có trong báo cáo) (`57b9aff4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f309a41`
- Nhận định (không có trong báo cáo) (`1bb98698`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff18425f`
- Nhận định (không có trong báo cáo) (`94cc6c62`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `578d132d`
- Nhận định (không có trong báo cáo) (`74e2efdc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c4e11257`
- Nhận định 26 (`59923120`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `30072f6b`

## Thuật ngữ đã dùng

`lập kế hoạch`, `trích dẫn`, `bằng chứng`, `công nghệ thông tin`, `hạ tầng trọng yếu`, `Có hiệu lực`, `thiếu tướng`, `tương thích`, `trung bình`, `thuật toán`, `trực tuyến`, `viễn thông`, `thị trường`, `Quyết định`, `phản biện`, `thực hành`, `chính xác`, `công nghệ`, `phân tích`, `phần cứng`, `quy trình`, `điện toán`, `ngân hàng`, `tài chính`, `điều hành`, `độc quyền`, `phê duyệt`, `thực tiễn`, `trọng yếu`, `bắt buộc`, `năng lực`, `toán học`, `cập nhật`, `máy tính`, `nền tảng`, `phần mềm`, `thay thế`, `vận hành`, `ứng dụng`, `danh mục`, `khảo sát`, `phục hồi`, `thí điểm`, `Ban hành`, `Quy định`, `ngoại lệ`, `xâm phạm`, `hội thảo`, `ưu tiên`, `bảo mật`, `dữ liệu`, `làm chủ`, `máy chủ`, `dài hạn`, `dự thảo`, `đề xuất`, `cơ quan`, `tài sản`, `bao phủ`, `chỉ đạo`, `khả thi`, `tập thể`, `đòi hỏi`, `đồng bộ`, `rủi ro`, `yếu tố`, `dân sự`, `đề án`

