# Đạo luật Khả năng chống chịu không gian mạng của EU (Cyber Resilience Act) đặt nghĩa vụ báo cáo lỗ hổng và sự cố từ năm 2026 như thế nào, và doanh nghiệp phần mềm Việt Nam có sản phẩm bán vào EU cần chuẩn bị gì?

*Tạo lúc 2026-11-11 21:52 UTC*

## Tóm tắt

Đạo luật Khả năng phục hồi không gian mạng (CRA) của EU quy định nghĩa vụ báo cáo lỗ hổng/sự cố theo Điều 14 có hiệu lực từ ngày 11/9/2026, sớm hơn so với thời điểm áp dụng toàn bộ các yêu cầu thiết yếu, đánh giá sự phù hợp và dấu CE vào ngày 11/12/2027 (một nguồn cũng nêu cơ chế notified-body theo Điều 71 áp dụng từ 11/6/2026); các nguồn chưa thống nhất về thời điểm CRA chính thức có hiệu lực (tháng 11 hay tháng 12/2024). Quy trình báo cáo gồm ba mốc: cảnh báo sớm trong 24 giờ, thông báo đầy đủ hơn trong 72 giờ, và báo cáo cuối cùng trong 14 ngày (với lỗ hổng bị khai thác) hoặc một tháng (với sự cố nghiêm trọng), thực hiện qua Nền tảng Báo cáo Đơn lẻ (SRP) do ENISA thiết lập theo Điều 16, hoạt động từ 11/9/2026 và nâng cấp lên bản 1.1 vào 12/10/2026, gửi đồng thời tới CSIRT quốc gia và ENISA. CRA áp dụng cho mọi nhà sản xuất, nhà nhập khẩu và nhà phân phối sản phẩm có yếu tố số bán vào thị trường EU bất kể trụ sở ở đâu, kể cả doanh nghiệp ngoài EU (phải có đơn vị kinh tế tại EU chịu trách nhiệm); nhà nhập khẩu/phân phối có nghĩa vụ thẩm định riêng nhưng có thể bị coi là nhà sản xuất nếu gắn nhãn riêng hoặc sửa đổi đáng kể sản phẩm. Nhà sản xuất phải đảm bảo thiết kế an toàn, lập tài liệu kỹ thuật, SBOM, quy trình quản lý lỗ hổng, hỗ trợ sản phẩm tối thiểu 5 năm (trừ ngoại lệ có lý giải), và cung cấp bản cập nhật bảo mật. Vi phạm các yêu cầu an ninh mạng thiết yếu và nghĩa vụ báo cáo có thể bị phạt tới 15 triệu euro hoặc 2,5% doanh thu toàn cầu năm trước, vi phạm nghĩa vụ khác tới 10 triệu euro hoặc 2%, và cung cấp thông tin sai lệch cho cơ quan giám sát tới 5 triệu euro hoặc 1%; cơ quan giám sát thị trường cũng có quyền yêu cầu tài liệu, hạn chế lưu hành hoặc thu hồi sản phẩm. Đối với doanh nghiệp, rủi ro lớn nhất gồm mất quyền tiếp cận thị trường EU và bỏ lỡ thời hạn báo cáo ngắn; để đáp ứng mốc 24 giờ cần hệ thống giám sát liên tục, tình báo mối đe dọa và quản lý lỗ hổng được thiết lập từ trước, không chỉ chuẩn bị mẫu báo cáo, đồng thời cần xác định CSIRT phụ trách và quy trình phê duyệt nội bộ từ sớm.

## Summary

The EU Cyber Resilience Act (CRA) sets vulnerability/incident reporting obligations under Article 14 effective from 11 September 2026, earlier than the full application of essential requirements, conformity assessment and CE marking on 11 December 2027 (one source also notes the notified-body mechanism under Article 71 applies from 11 June 2026); sources disagree on when the CRA formally entered into force (November vs December 2024). The reporting process follows a three-stage timeline: an early warning within 24 hours, a fuller notification within 72 hours, and a final report within 14 days (for actively exploited vulnerabilities) or one month (for severe incidents), submitted via the Single Reporting Platform (SRP) established by ENISA under Article 16, operational since 11 September 2026 and upgraded to version 1.1 on 12 October 2026, sent simultaneously to the national CSIRT and ENISA. The CRA applies to any manufacturer, importer or distributor placing digital-element products on the EU market regardless of headquarters location, including non-EU companies (which must designate an EU-based economic operator); importers/distributors have separate due-diligence duties but may be deemed manufacturers if they rebrand or substantially modify products. Manufacturers must ensure secure design, technical documentation, an SBOM, vulnerability management processes, a minimum five-year support period (unless justified otherwise), and timely security updates. Non-compliance with essential cybersecurity requirements and reporting obligations can trigger fines up to €15 million or 2.5% of global annual turnover, other obligation breaches up to €10 million or 2%, and misleading information to oversight bodies up to €5 million or 1%; market surveillance authorities can also demand documentation, restrict marketing, or order product recalls/withdrawals. Key business risks include loss of EU market access and missing short reporting deadlines; meeting the 24-hour requirement demands pre-established continuous monitoring, threat intelligence and vulnerability management—not just a report template—along with early identification of the responsible CSIRT and internal approval procedures.

## Độ tin cậy tổng thể

Báo cáo trình bày **33/323 nhận định** thu được — mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có trong log lần chạy.

| Mức xác nhận | Số nhận định |
|---|---|
| Từ 3 nguồn độc lập trở lên | 17 |
| Khoảng 2 nguồn độc lập (dưới 3) | 8 |
| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 0 |
| Chỉ một nguồn | 8 |

Được xác nhận rộng nhất: #9 (≈14.0 nguồn độc lập), #3 (≈8.9 nguồn độc lập), #30 (≈8.0 nguồn độc lập).

"Chỉ một nguồn" không có nghĩa là sai — nghĩa là chưa có nguồn thứ hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp.

## Nhận định và bằng chứng

### Điều 14 CRA: báo cáo sự cố trong 24 và 72 giờ

#### 1. Nhận định

Điều 14 của Cyber Resilience Act quy định quy trình báo cáo theo ba giai đoạn: cảnh báo sớm trong vòng 24 giờ kể từ khi nhận biết về lỗ hổng bị khai thác tích cực hoặc sự cố nghiêm trọng, thông báo đầy đủ hơn trong vòng 72 giờ, và báo cáo cuối cùng trong 14 ngày hoặc một tháng tùy theo loại sự kiện. [1][16][29][30][31]

*EN:* Article 14 of the Cyber Resilience Act sets out a three-stage reporting process: an early warning within 24 hours of becoming aware of an actively exploited vulnerability or a severe incident, a fuller notification within 72 hours, and a final report within 14 days or one month depending on the type of event. [1][16][29][30][31]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 2. Nhận định

Thông báo trong vòng 72 giờ phải bao gồm thông tin chung về sản phẩm bị ảnh hưởng, bản chất chung của lỗ hổng hoặc sự khai thác, đánh giá ban đầu, cùng các biện pháp khắc phục hoặc giảm thiểu đã thực hiện và những biện pháp người dùng có thể áp dụng. [6][7][12][17][22]

*EN:* The 72-hour notification must include general information about the affected product, the general nature of the vulnerability or exploit, an initial assessment, and any corrective or mitigating measures taken as well as those users can apply. [6][7][12][17][22]

Độ tin cậy của nhận định: 6 nguồn (câu trên trích 5), tương đương 6.0 nguồn độc lập.

#### 3. Nhận định

Đối với lỗ hổng bị khai thác tích cực, báo cáo cuối cùng phải nộp chậm nhất 14 ngày sau khi có biện pháp khắc phục hoặc giảm thiểu, và mốc 14 ngày này bắt đầu tính từ khi có bản vá đầy đủ hoặc biện pháp giảm thiểu tạm thời, chứ không chỉ khi có bản vá hoàn chỉnh. [7][8][11≡12≡29][13]

*EN:* For an actively exploited vulnerability, the final report must be submitted no later than 14 days after a corrective or mitigating measure becomes available, and the 14-day clock starts when either a full fix or a workaround/mitigation is available, not only when a complete patch ships. [7][8][11≡12≡29][13]

Độ tin cậy của nhận định: 14 nguồn (câu trên trích 6), tương đương 8.9 nguồn độc lập.

#### 4. Nhận định

Đối với sự cố nghiêm trọng, báo cáo cuối cùng phải nộp trong vòng một tháng sau khi đã gửi thông báo 72 giờ theo Điều 14(4)(b). [5][7][11≡29][22]

*EN:* For a severe incident, the final report must be submitted within one month after submission of the 72-hour notification under Article 14(4)(b). [5][7][11≡29][22]

Độ tin cậy của nhận định: 14 nguồn (câu trên trích 5), tương đương 8.9 nguồn độc lập.

#### 5. Nhận định

Theo quy định ngoại lệ rõ ràng, nghĩa vụ báo cáo tại Điều 14 áp dụng cho tất cả sản phẩm thuộc phạm vi điều chỉnh đã được đưa ra thị trường EU trước ngày 11 tháng 12 năm 2027, bất kể sản phẩm có được sửa đổi hay không. [5][7][29][30]

*EN:* By express derogation, the Article 14 reporting obligations apply to all in-scope products placed on the EU market before 11 December 2027, whether or not they are ever modified. [5][7][29][30]

Độ tin cậy của nhận định: 4 nguồn, tương đương 4.0 nguồn độc lập.

### Lộ trình nghĩa vụ báo cáo lỗ hổng CRA từ 2026 (ENISA)

#### 6. Nhận định

Nghĩa vụ báo cáo theo Điều 14 của Đạo luật Khả năng phục hồi không gian mạng (CRA) là phần đầu tiên có hiệu lực, bắt đầu từ ngày 11 tháng 9 năm 2026, sớm hơn nhiều so với thời điểm áp dụng toàn bộ quy định vào ngày 11 tháng 12 năm 2027, và áp dụng ngay cả cho các sản phẩm đã có mặt trên thị trường trước ngày này. [1][2][3][4][5]

*EN:* The Article 14 reporting obligations of the Cyber Resilience Act (CRA) are the first to take effect, starting on 11 September 2026, well ahead of the 11 December 2027 date for full application of the rest of the regulation, and they apply even to products already on the market before that date. [1][2][3][4][5]

Độ tin cậy của nhận định: 5 nguồn, tương đương 5.0 nguồn độc lập.

#### 7. Nhận định

Các nguồn chưa thống nhất về thời điểm CRA có hiệu lực: một số nguồn nêu CRA chính thức có hiệu lực vào tháng 11 năm 2024, với quy định báo cáo lỗ hổng áp dụng sau 21 tháng, tức ngày 11 tháng 9 năm 2026; trong khi một nguồn khác nêu đạo luật có hiệu lực vào tháng 12 năm 2024. [6][7][8][9][10]

*EN:* Sources disagree on when the CRA took effect: some sources state the CRA officially came into force in November 2024, with vulnerability reporting rules applying 21 months later, on 11 September 2026, while another source states the act entered into force in December 2024. [6][7][8][9][10]

Độ tin cậy của nhận định: 5 nguồn, tương đương 5.0 nguồn độc lập.

#### 8. Nhận định

Theo Điều 16 của CRA, ENISA đã thiết lập Nền tảng Báo cáo Đơn lẻ (Single Reporting Platform, SRP), phối hợp chặt chẽ với Mạng lưới CSIRT, và nền tảng này đã đi vào hoạt động từ ngày 11 tháng 9 năm 2026, sau đó được nâng cấp lên phiên bản 1.1 vào ngày 12 tháng 10 năm 2026. [11][12]

*EN:* Pursuant to Article 16 of the CRA, ENISA has established the Single Reporting Platform (SRP), in close cooperation with the CSIRT Network, which became operational on 11 September 2026 and was later upgraded to version 1.1 on 12 October 2026. [11][12]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 9. Nhận định

Theo quy định về Điều 14, các mốc thời gian báo cáo lỗ hổng gồm 24 giờ để cảnh báo sớm, 72 giờ để thông báo đầy đủ hơn, và 14 ngày để nộp báo cáo cuối cùng. [13][14]

*EN:* Under the Article 14 rules, the vulnerability reporting timeline includes 24 hours for an early warning, 72 hours for a fuller notification, and 14 days for a final report. [13][14]

Độ tin cậy của nhận định: 14 nguồn (câu trên trích 2), tương đương 14.0 nguồn độc lập.

#### 10. Nhận định

Nhiều nguồn xác nhận các nghĩa vụ báo cáo lỗ hổng và sự cố theo Điều 14 áp dụng từ ngày 11 tháng 9 năm 2026, trong khi các nghĩa vụ chính như ghi nhãn CE và yêu cầu thiết yếu chỉ áp dụng từ ngày 11 tháng 12 năm 2027; một nguồn cũng nêu Điều 71 còn quy định cơ chế tổ chức thông báo (notified-body) áp dụng từ ngày 11 tháng 6 năm 2026. [4][12][15][16][17][18][19][20][21][22][23][24][25]

*EN:* Multiple sources confirm that Article 14 vulnerability and incident reporting obligations apply from 11 September 2026, while the principal obligations, such as CE marking and essential requirements, apply only from 11 December 2027; one source also notes that Article 71 provides that the notified-body machinery applies from 11 June 2026. [4][12][15][16][17][18][19][20][21][22][23][24][25]

Độ tin cậy của nhận định: 14 nguồn (câu trên trích 13), tương đương 14.0 nguồn độc lập.

#### 11. Nhận định

Kể từ ngày 11 tháng 9 năm 2026, các nhà sản xuất phải báo cáo các lỗ hổng đang bị khai thác tích cực, tức là các lỗ hổng có bằng chứng đáng tin cậy cho thấy một đối tượng độc hại đã khai thác mà không được phép, cũng như các sự cố nghiêm trọng ảnh hưởng đến bảo mật của sản phẩm thuộc phạm vi điều chỉnh. [3≡26][16][27]

*EN:* Since 11 September 2026, manufacturers must report actively exploited vulnerabilities, defined as flaws where reliable evidence shows a malicious actor exploited them without permission, as well as severe incidents affecting the security of in-scope products. [3≡26][16][27]

Độ tin cậy của nhận định: 4 nguồn, tương đương 3.0 nguồn độc lập.

#### 12. Nhận định

Từ ngày 11 tháng 9 năm 2026, nhà sản xuất phải thông báo đồng thời cho CSIRT được chỉ định làm điều phối viên của Quốc gia thành viên liên quan và cho ENISA về bất kỳ lỗ hổng đang bị khai thác tích cực hoặc sự cố nghiêm trọng nào ảnh hưởng đến an ninh sản phẩm, thông qua nền tảng báo cáo đơn lẻ được thiết lập theo Điều 16. [2≡12][28]

*EN:* From 11 September 2026, manufacturers must notify any actively exploited vulnerability and any severe incident affecting product security simultaneously to the CSIRT designated as coordinator for the relevant Member State and to ENISA, through the single reporting platform established under Article 16. [2≡12][28]

Độ tin cậy của nhận định: 4 nguồn (câu trên trích 3), tương đương 3.0 nguồn độc lập.

### Nghĩa vụ doanh nghiệp phần mềm xuất khẩu theo CRA

#### 13. Nhận định

Theo Ủy ban Châu Âu, CRA áp dụng cho các sản phẩm có yếu tố số, bao gồm cả thành phẩm và linh kiện được đưa ra thị trường riêng lẻ, và quy định này biến an ninh sản phẩm từ một thực hành thị trường tự nguyện thành một nghĩa vụ pháp lý đối với nhà sản xuất, nhà nhập khẩu, nhà phân phối và một số bên quản lý phần mềm mã nguồn mở. [18][27][29]

*EN:* According to the European Commission, the CRA applies to products with digital elements, including final products and components placed separately on the market, and the law turns product security from a voluntary market practice into a legal duty for manufacturers, importers, distributors, and some open-source software stewards. [18][27][29]

Độ tin cậy của nhận định: 3 nguồn, tương đương 3.0 nguồn độc lập.

#### 14. Nhận định

Quy định CRA áp dụng cho bất kỳ công ty nào bán sản phẩm, phần mềm hoặc phần cứng có yếu tố kỹ thuật số trên thị trường EU, bất kể trụ sở chính của công ty đặt ở đâu, và áp dụng cho bất kỳ ai sản xuất, nhập khẩu, hoặc phân phối sản phẩm có yếu tố số vào thị trường EU. [10][17][19][32]

*EN:* The regulation applies to any company selling products, software or hardware with digital elements on the EU market, regardless of the company’s headquarters location, and it applies to anyone manufacturing, importing, or distributing products with digital elements into the EU market. [10][17][19][32]

Độ tin cậy của nhận định: 4 nguồn, tương đương 4.0 nguồn độc lập.

#### 15. Nhận định

Đạo luật CRA áp dụng cho các nhà sản xuất, nhà nhập khẩu và nhà phân phối ở bất kỳ đâu trên thế giới, với nghĩa vụ báo cáo bắt đầu từ ngày 11 tháng 9 năm 2026 và các yêu cầu đầy đủ từ ngày 11 tháng 12 năm 2027, và CRA có thể áp dụng bất kể nhà sản xuất đặt trụ sở ở đâu, kể cả một công ty ngoài EU bán vào EU vẫn thuộc phạm vi điều chỉnh và phải bảo đảm có một đơn vị kinh tế tại EU chịu trách nhiệm về các nghĩa vụ liên quan. [2][4][16][33]

*EN:* The Act applies to manufacturers, importers, and distributors anywhere in the world, with reporting obligations starting September 11, 2026, and full requirements from December 11, 2027, and the CRA applies regardless of where the manufacturer is established, meaning a company outside the EU that sells into the Union is in scope and must ensure an economic operator in the EU is responsible for the relevant obligations. [2][4][16][33]

Độ tin cậy của nhận định: 4 nguồn, tương đương 4.0 nguồn độc lập.

#### 16. Nhận định

Trong thực tế, một sản phẩm chỉ được phép đưa ra thị trường EU nếu đáp ứng các yêu cầu thiết yếu nêu tại Phụ lục I và nhà sản xuất đã hoàn thành các nghĩa vụ liên quan, với việc tuân thủ được chứng minh qua đánh giá sự phù hợp, bản công bố hợp quy của EU và dấu CE. [2][16]

*EN:* In practice, a product may only be made available on the EU market if it meets the essential requirements set out in Annex I and the manufacturer has fulfilled the obligations attached to it, with compliance demonstrated through a conformity assessment, an EU declaration of conformity and the CE marking. [2][16]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 17. Nhận định

Nhà sản xuất gánh chịu các nghĩa vụ chính, bao gồm nghĩa vụ báo cáo theo Điều 14; nhà nhập khẩu (Điều 19) và nhà phân phối (Điều 20) có các nghĩa vụ thẩm định riêng, và theo Điều 21, một nhà nhập khẩu hoặc nhà phân phối đặt sản phẩm trên thị trường dưới tên hoặc nhãn hiệu riêng của mình, hoặc sửa đổi đáng kể sản phẩm, sẽ bị coi là nhà sản xuất và gánh chịu các nghĩa vụ theo Điều 13 và Điều 14. [12][25]

*EN:* Manufacturers carry the primary obligations, including the Article 14 reporting duty; importers (Article 19) and distributors (Article 20) have their own due-diligence obligations, and under Article 21 an importer or distributor that places a product on the market under its own name or trademark, or that substantially modifies it, shall be considered a manufacturer and takes on the Article 13 and 14 duties. [12][25]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 18. Nhận định

Nhà sản xuất gánh chịu phần việc cốt lõi gồm thiết kế an toàn, lập tài liệu kỹ thuật, thực hiện đánh giá sự phù hợp và xử lý lỗ hổng bảo mật trong suốt thời gian hỗ trợ sản phẩm. [2][31]

*EN:* Manufacturers bear the primary obligations: secure design, technical documentation, conformity assessment and vulnerability handling, carrying the substantive load of designing the product, declaring its conformity, and handling vulnerabilities across the support period. [2][31]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Danh mục tuân thủ CRA cho nhà sản xuất ngoài EU và CE marking

#### 19. Nhận định

Phần còn lại của CRA, bao gồm các yêu cầu thiết yếu, quy trình đánh giá sự phù hợp và dấu CE, sẽ áp dụng đầy đủ từ ngày 11 tháng 12 năm 2027; nhà sản xuất phải hoàn thành đánh giá sự phù hợp trước khi đưa sản phẩm ra thị trường. [1][17][25][28][30][31][34]

*EN:* The rest of the CRA, including the essential requirements, conformity assessment, and CE marking, applies in full from 11 December 2027; manufacturers must have completed conformity assessment before placing products on the market. [1][17][25][28][30][31][34]

Độ tin cậy của nhận định: 7 nguồn, tương đương 7.0 nguồn độc lập.

#### 20. Nhận định

Nhà sản xuất chỉ cần báo cáo một lần duy nhất thông qua Nền tảng Báo cáo Đơn lẻ CRA (SRP), với thông báo được gửi tới CSIRT nơi nhà sản xuất có cơ sở chính và đồng thời được cung cấp cho ENISA, trừ trường hợp đặc biệt. [11][27]

*EN:* Manufacturers report only once through the CRA Single Reporting Platform (SRP), with notification addressed to the CSIRT where they have their main establishment and simultaneously made available to ENISA, unless particularly exceptional circumstances apply. [11][27]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 21. Nhận định

Thời gian hỗ trợ sản phẩm phải kéo dài tối thiểu năm năm theo tiêu chí tại Điều 13(8), trừ khi thời gian sử dụng dự kiến ngắn hơn, trong trường hợp đó nhà sản xuất phải lập tài liệu lý giải lý do rút ngắn; năm năm là mức sàn chứ không phải mức mặc định cho mọi sản phẩm công nghiệp. [15][35]

*EN:* The product support period must be at least five years according to the criteria in Article 13(8), unless the expected period of use is shorter, in which case manufacturers must document their reasoning; five years is a floor, not a default support period for all industrial products. [15][35]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 22. Nhận định

Nhà sản xuất phải khắc phục lỗ hổng ngay lập tức thông qua các bản cập nhật bảo mật, khi khả thi về mặt kỹ thuật thì cung cấp bản cập nhật tự động kèm tùy chọn từ chối rõ ràng, đồng thời thiết lập quy trình quản lý lỗ hổng bao gồm cung cấp bản cập nhật bảo mật trong một khoảng thời gian xác định và thông báo cho người dùng về các lỗ hổng cùng biện pháp khắc phục sẵn có. [15][21][34]

*EN:* Manufacturers must address and remediate vulnerabilities without delay through security updates, delivering them automatically with a clear opt-out where technically feasible, and must establish vulnerability management processes including providing security updates for a defined period and informing users about vulnerabilities and available remedies. [15][21][34]

Độ tin cậy của nhận định: 3 nguồn, tương đương 3.0 nguồn độc lập.

#### 23. Nhận định

Theo Phần II của Phụ lục I, nhà sản xuất phải xác định và lập tài liệu các thành phần cũng như lỗ hổng trong sản phẩm, bao gồm việc lập một danh mục vật liệu phần mềm (SBOM) ở định dạng phổ biến và có thể đọc được bằng máy, bao quát ít nhất các phụ thuộc cấp cao nhất. [2][10][31][34][36]

*EN:* Under Annex I Part II, manufacturers must identify and document the components and vulnerabilities in the product, including by drawing up a software bill of materials (SBOM) in a commonly used, machine-readable format covering at least the top-level dependencies. [2][10][31][34][36]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Chuẩn bị tuân thủ quy định an ninh mạng EU cho doanh nghiệp CNTT Việt Nam

#### 24. Nhận định

Để đáp ứng thời hạn 24 giờ, việc chỉ chuẩn bị mẫu báo cáo là không đủ, vì nghĩa vụ này đòi hỏi doanh nghiệp giám sát sản phẩm liên tục, thu thập thông tin tình báo mối đe dọa và quản lý lỗ hổng. [1]

*EN:* Meeting the 24-hour deadline is not possible with just a reporting template, as the obligation requires continuous product monitoring, threat intelligence and vulnerability management. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 25. Nhận định

Nhà sản xuất nên chuẩn bị sẵn sàng trước khi quy định có hiệu lực bằng cách xây dựng mẫu báo cáo, quyết định ai có quyền phê duyệt bài nộp trong vài giờ, xác định CSIRT của mình và thiết lập hệ thống giám sát ngay từ bây giờ. [1]

*EN:* Manufacturers should prepare in advance by building reporting templates, deciding who can approve a submission within hours, identifying their CSIRT and setting up monitoring now. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 26. Nhận định

Rủi ro thương mại lớn nhất là mất quyền tiếp cận thị trường, vì các sản phẩm không đáp ứng nghĩa vụ CRA sau ngày áp dụng toàn diện có thể bị hạn chế bán tại EU, và tác động thực tế này cũng ảnh hưởng đến các nhà sản xuất ngoài EU đưa sản phẩm vào thị trường EU. [29]

*EN:* The biggest commercial risk is market access, as products that do not meet CRA obligations after the full application date may face sales restrictions in the EU, with the practical effect reaching non-EU manufacturers placing products on the Union market. [29]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 27. Nhận định

Rủi ro vận hành ngắn hạn lớn nhất là bỏ lỡ thời hạn báo cáo, do các mốc 24 giờ và 72 giờ bắt đầu áp dụng từ năm 2026, và nhà sản xuất có thể cần công cụ mới cho SBOM, tình báo khai thác, kiểm kê sản phẩm, công bố lỗ hổng phối hợp, xử lý sự cố, thông báo khách hàng và theo dõi bản vá. [29]

*EN:* The largest near-term operational risk is missed reporting deadlines, since the 24-hour and 72-hour deadlines start in 2026, and manufacturers may need new tooling for SBOMs, exploit intelligence, product inventory, coordinated vulnerability disclosure, incident triage, customer notification, and patch tracking. [29]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 28. Nhận định

Một khó khăn thực tế khi tuân thủ CRA là trong một sự cố an ninh điển hình, các tổ chức thường lo lắng về danh tiếng và cách khách hàng nhìn nhận sự cố hơn là vấn đề tuân thủ, khiến việc giảm thiểu thiệt hại tiềm tàng trở nên phức tạp hơn. [37]

*EN:* A practical difficulty in CRA compliance is that during a typical security incident, organizations are more worried about their reputation and how customers will perceive the incident than about compliance itself, making damage minimization more complex. [37]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 29. Nhận định

CRA có phạm vi điều chỉnh vượt ra ngoài biên giới EU, theo đó một nhà cung cấp phần mềm Mỹ có khách hàng tại EU hay một công ty IoT Singapore bán hàng cho các nhà bán lẻ châu Âu đều thuộc phạm vi điều chỉnh của quy định này. [16]

*EN:* The CRA reaches beyond EU borders, so a US software vendor with EU customers and a Singaporean IoT company shipping to European retailers are both in scope. [16]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Chế tài xử phạt CRA và tác động đến doanh nghiệp nhỏ

#### 30. Nhận định

Đối với các vi phạm nghiêm trọng CRA liên quan đến yêu cầu an ninh mạng thiết yếu, mức phạt hành chính có thể lên tới 15 triệu euro hoặc 2,5% tổng doanh thu hàng năm trên toàn cầu của năm tài chính trước đó, tùy mức nào cao hơn. [1≡14≡24][3][6][8][9][32][38][39]

*EN:* For serious CRA violations related to essential cybersecurity requirements, administrative fines can reach up to EUR 15 million or 2.5% of total worldwide annual turnover for the preceding financial year, whichever is higher. [1≡14≡24][3][6][8][9][32][38][39]

Độ tin cậy của nhận định: 10 nguồn, tương đương 8.0 nguồn độc lập.

#### 31. Nhận định

Theo Điều 64 của văn bản CRA, vi phạm các yêu cầu an ninh mạng thiết yếu quy định tại Phụ lục I và nghĩa vụ tại Điều 13, Điều 14 (bao gồm báo cáo lỗ hổng) sẽ bị phạt hành chính tối đa 15.000.000 EUR hoặc, nếu bên vi phạm là một doanh nghiệp, tối đa 2,5% tổng doanh thu hàng năm trên toàn cầu của năm tài chính trước đó, tùy mức nào cao hơn. [4][5][17][25][29][31][39≡40]

*EN:* Under Article 64 of the CRA text, non-compliance with the essential cybersecurity requirements set out in Annex I and the obligations under Articles 13 and 14 (including vulnerability reporting) shall be subject to administrative fines of up to EUR 15,000,000 or, if the offender is an undertaking, up to 2.5% of its total worldwide annual turnover for the preceding financial year, whichever is higher. [4][5][17][25][29][31][39≡40]

Độ tin cậy của nhận định: 8 nguồn, tương đương 6.1 nguồn độc lập.

#### 32. Nhận định

Theo Điều 53/Điều 64, vi phạm các nghĩa vụ khác theo quy định (bao gồm nghĩa vụ của nhà nhập khẩu, nhà phân phối, khai báo, dán nhãn CE và đánh giá sự phù hợp) sẽ bị phạt hành chính tối đa 10.000.000 EUR hoặc, nếu bên vi phạm là một doanh nghiệp, tối đa 2% tổng doanh thu hàng năm trên toàn cầu của năm tài chính trước đó, tùy mức nào cao hơn. [4][17][31][38][39]

*EN:* Under Article 53/Article 64, non-compliance with any other obligations under the Regulation (including importer and distributor duties, declarations, CE marking, and conformity assessment) shall be subject to administrative fines of up to EUR 10,000,000 or, if the offender is an undertaking, up to 2% of its total worldwide annual turnover for the preceding financial year, whichever is higher. [4][17][31][38][39]

Độ tin cậy của nhận định: 10 nguồn (câu trên trích 5), tương đương 8.0 nguồn độc lập.

#### 33. Nhận định

Việc cung cấp thông tin sai lệch, không đầy đủ hoặc gây hiểu lầm cho các tổ chức thông báo (notified bodies) và cơ quan giám sát thị trường để trả lời yêu cầu sẽ bị phạt hành chính tối đa 5.000.000 EUR hoặc tối đa 1% tổng doanh thu hàng năm trên toàn cầu của năm tài chính trước đó, tùy mức nào cao hơn. [4][17][29][38][39≡40]

*EN:* The supply of incorrect, incomplete or misleading information to notified bodies and market surveillance authorities in reply to a request shall be subject to administrative fines of up to EUR 5,000,000 or up to 1% of total worldwide annual turnover for the preceding financial year, whichever is higher. [4][17][29][38][39≡40]

Độ tin cậy của nhận định: 6 nguồn, tương đương 5.0 nguồn độc lập.

#### 34. Nhận định

Ngoài tiền phạt, cơ quan giám sát thị trường có thể yêu cầu cung cấp tài liệu kỹ thuật, đánh giá sản phẩm có rủi ro an ninh mạng đáng kể, buộc thực hiện hành động khắc phục, hạn chế lưu hành sản phẩm trên thị trường, hoặc ra lệnh thu hồi/rút sản phẩm khỏi thị trường trên toàn EU khi đáp ứng các điều kiện pháp lý. [5][17][29][30][31]

*EN:* Beyond financial penalties, market surveillance authorities can request technical documentation, evaluate products presenting significant cybersecurity risk, require corrective action, restrict product availability, or order a product recall or withdrawal from the market across the EU where legal conditions are met. [5][17][29][30][31]

Độ tin cậy của nhận định: 3 nguồn, tương đương 3.0 nguồn độc lập.

### Thông tin liên quan khác

#### 35. Nhận định

Theo Đạo luật Khả năng chống chịu không gian mạng (Cyber Resilience Act, CRA), từ thời điểm quy định có hiệu lực, các nhà sản xuất phải báo cáo các lỗ hổng đang bị khai thác tích cực và các sự cố nghiêm trọng cho ENISA và CSIRT quốc gia của họ, theo một chuỗi thời gian gồm 24 giờ, 72 giờ và 14 ngày. [14]

*EN:* Under the Cyber Resilience Act (CRA), from the specified date, manufacturers must report actively exploited vulnerabilities and severe incidents to ENISA and their national CSIRT, on a 24 hour, 72 hour and 14 day cascade. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 36. Nhận định

Nghĩa vụ cảnh báo sớm trong vòng 24 giờ không thể đáp ứng chỉ bằng một mẫu biểu có sẵn, vì nó đòi hỏi khả năng phát hiện nhanh chóng việc khai thác tích cực và các sự cố nghiêm trọng, nghĩa là doanh nghiệp cần có giám sát liên tục và quản lý lỗ hổng được thiết lập từ trước ngày quy định có hiệu lực. [14]

*EN:* The 24 hour early warning obligation cannot be met by a template alone; it requires the ability to detect active exploitation and severe incidents quickly, meaning continuous monitoring and vulnerability management need to be in place well before the date itself. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

## Các điểm nguồn không thống nhất

- **mốc thời gian khác nhau** — Bên A nêu Đạo luật Khả năng phục hồi không gian mạng (CRA) có hiệu lực vào ngày 10/12/2024, trong khi bên B nêu đạo luật chính thức có hiệu lực vào tháng 11/2024.
  - [17]: It entered into force on December 10, 2024, and its obligations arrive in stages:

* **December 10, 2024 -** The EU CRA enters into force. No obligations bite yet; the transition period starts.
  - [6]: The CRA officially came into force in November 2024. The majority of its requirements will only apply after a 36-month transition period, but the vulnerability reporting rules take effect much sooner, just 21 months after entry into force. In practice, this means that **on September 11, 2026**, **manufacturers must already be prepared to report actively exploited vulnerabilities** in line with the regulation’s deadlines

- **mốc thời gian khác nhau** — Bên A nêu thời hạn thông báo lỗ hổng là trong vòng 72 giờ, trong khi bên B nêu thời hạn thông báo lỗ hổng và sự cố nghiêm trọng là trong vòng 24 giờ kể từ khi phát hiện.
  - [4]: Vulnerability notification**: within **72 hours** of becoming aware of the actively exploited vulnerability, including general information about the product, nature of the exploit and vulnerability, corrective or mitigating measures taken or available to users and any sensitivity concerns
  - [20]: Under Article 14, actively exploited vulnerabilities and severe incidents must be notified within 24 hours of the manufacturer becoming aware.

## Nhận định khác chưa đưa vào thân bài

285 nhận định dưới đây có bằng chứng nhưng không được viết thành câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần kiểm thêm, không phải kết luận.

**Lộ trình nghĩa vụ báo cáo lỗ hổng CRA từ 2026 (ENISA)**

- Nghĩa vụ báo cáo lỗ hổng bị khai thác chủ động và sự cố bảo mật nghiêm trọng theo Đạo luật Khả năng chống chịu không gian mạng EU bắt đầu có hiệu lực từ ngày 11 tháng 9 năm 2026, trước khi các quy định an ninh sản phẩm rộng hơn áp dụng vào ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nền tảng báo cáo của ENISA phải đi vào hoạt động trước ngày 11 tháng 9 năm 2026 để phục vụ nghĩa vụ báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Cập nhật chính thức mới nhất của Ủy ban Châu Âu vào ngày 8 tháng 6 năm 2026 đã xác nhận các thời hạn báo cáo và vai trò của Nền tảng Báo cáo Duy nhất của ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- ENISA chịu trách nhiệm thiết lập và quản lý Nền tảng Báo cáo Duy nhất của CRA, đóng vai trò là điểm tiếp nhận duy nhất cho các báo cáo bắt buộc từ nhà sản xuất và người quản lý phần mềm mã nguồn mở, dự kiến hoạt động từ 11 tháng 9 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nhà sản xuất chỉ cần báo cáo một lần qua nền tảng; báo cáo sẽ được chuyển đến CSIRT của quốc gia thành viên nơi nhà sản xuất đặt trụ sở chính và đồng thời gửi đến ENISA, trừ các trường hợp ngoại lệ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nhà sản xuất phải nộp thông báo lỗ hổng qua nền tảng báo cáo duy nhất của EU (đang phát triển) thông qua điểm thông báo điện tử của CSIRT được chỉ định làm điều phối viên tại Quốc gia Thành viên chính của họ, và thông tin này cũng sẽ được cung cấp cho ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Từ ngày 11 tháng 9 năm 2026, các nhà sản xuất theo Đạo luật Khả năng chống chịu không gian mạng (CRA) của EU phải báo cáo các lỗ hổng đang bị khai thác tích cực và các sự cố nghiêm trọng ảnh hưởng đến an ninh của sản phẩm có yếu tố số. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- Theo Điều 71(2) của CRA, những người quản lý phần mềm mã nguồn mở sẽ bắt đầu chịu nghĩa vụ báo cáo từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- Từ ngày 11 tháng 9 năm 2026, các nhà sản xuất phần mềm, sản phẩm IoT và các sản phẩm có yếu tố số sẽ bắt đầu chịu các nghĩa vụ đầu tiên theo Đạo luật Khả năng chống chịu không gian mạng (CRA). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Nghĩa vụ báo cáo của nhà sản xuất theo Điều 14 đã được áp dụng từ ngày 11 tháng 9 năm 2026, bao gồm cả các sản phẩm đã được cung cấp ra thị trường trước khi các yêu cầu chính bắt đầu có hiệu lực. — EEC 2.0 ⚠, 2 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting), [2](https://cvdportal.com/cra-tracker)
- Các quy định về tổ chức đánh giá sự phù hợp của CRA bắt đầu áp dụng từ ngày 11 tháng 6 năm 2026. — EEC 2.0 ⚠, 2 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e), [2](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Cơ quan An ninh Mạng Liên minh Châu Âu ENISA đang xây dựng Nền tảng Báo cáo Đơn nhất (SRP) cho CRA để tập trung hóa việc tiếp nhận báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act)
- Ủy ban Châu Âu đã công bố hướng dẫn thực hành vào ngày 27/7/2026 để giúp nhà sản xuất, nhà phát triển và doanh nghiệp đáp ứng các nghĩa vụ theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Nghĩa vụ báo cáo theo Điều 14 về các lỗ hổng đang bị khai thác chủ động và sự cố nghiêm trọng sẽ có hiệu lực từ ngày 11 tháng 9 năm 2026. — EEC 2.0 ⚠, 2 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act), [2](https://cvdportal.com/cra-tracker)
- Theo Điều 69(3), nghĩa vụ báo cáo từ ngày 11 tháng 9 năm 2026 áp dụng cho cả các sản phẩm có yếu tố kỹ thuật số đã được đưa ra thị trường EU trước khi CRA áp dụng đầy đủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Đạo luật CRA có hiệu lực từ ngày 10 tháng 12 năm 2024, bắt đầu giai đoạn chuyển tiếp. — EEC 2.0 ⚠, 2 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant), [2](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- Nghĩa vụ báo cáo vào tháng 9 năm 2026 áp dụng cho cả các sản phẩm đã có mặt trên thị trường EU, không chỉ các bản phát hành mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Ủy ban Châu Âu đã công bố hướng dẫn triển khai thực tế vào tháng 7 năm 2026, bao gồm phạm vi sản phẩm, sửa đổi đáng kể, thời gian hỗ trợ và báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Nền tảng báo cáo duy nhất của ENISA đã được triển khai khả năng vận hành ban đầu vào ngày 11 tháng 9 năm 2026, cùng ngày Điều 14 bắt đầu áp dụng. — EEC 2.0 ⚠, 2 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html), [2](https://gencompl.ai/regulations/cyber-resilience-act)
- Các quốc gia thành viên EU phải thông báo về các Tổ chức Đánh giá Sự phù hợp trước ngày 11 tháng 6 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- Doanh nghiệp và tổ chức phải tuân thủ đầy đủ các yêu cầu của CRA bắt đầu từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- Nghĩa vụ báo cáo lỗ hổng bị khai thác chủ động áp dụng cho cả các sản phẩm đã được đưa ra thị trường trước ngày 11 tháng 12 năm 2027, theo quy định tại Điều 69(3). — EEC 2.0 ⚠, 2 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements), [2](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nếu nhà sản xuất đã biết về việc khai thác chủ động trước ngày 11 tháng 9 năm 2026 thì không cần báo cáo hồi tố; nhưng nếu biết vào hoặc sau ngày đó thì nghĩa vụ báo cáo được áp dụng, ngay cả khi lỗ hổng đã được biết đến từ trước. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Lỗ hổng zero-day phát hiện từ hoạt động kiểm thử thiện chí mà không có bằng chứng về việc bị khai thác bởi tác nhân độc hại sẽ không kích hoạt nghĩa vụ báo cáo lỗ hổng bắt buộc. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Đạo luật CRA yêu cầu nhà sản xuất phải công bố trong vòng 24 giờ đối với bất kỳ lỗ hổng nào đang bị khai thác tích cực có trong sản phẩm của họ. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html), [2](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Theo Điều 24 của CRA, các tổ chức quản lý phần mềm mã nguồn mở (open-source software stewards) có nghĩa vụ báo cáo các lỗ hổng đang bị khai thác tích cực và các sự cố nghiêm trọng ảnh hưởng đến an ninh của sản phẩm có yếu tố số. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Đề xuất Đạo luật Khả năng chống chịu không gian mạng (Cyber Resilience Act) được công bố vào ngày 15 tháng 9 năm 2022 nhằm tăng cường các quy tắc an ninh mạng để đảm bảo sản phẩm phần cứng và phần mềm an toàn hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Kể từ ngày 11 tháng 9 năm 2026, nhà sản xuất phát hiện sản phẩm bị tấn công qua lỗ hổng phần mềm phải nộp cảnh báo sớm cho cơ quan chức năng trong vòng 24 giờ theo Điều 14 của Đạo luật Khả năng chống chịu không gian mạng EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Các báo cáo lỗ hổng và sự cố theo CRA hiện được gửi qua Nền tảng Báo cáo Đơn nhất (Single Reporting Platform) đang hoạt động của ENISA. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide), [2](https://cycode.com/blog/cyber-resilience-act)
- Vào ngày 13 tháng 7 năm 2026, ENISA đã công bố Mô hình Đánh giá Mức độ Trưởng thành về Khả năng Chống chịu Không gian mạng dành cho doanh nghiệp vừa và nhỏ (SME), giúp đánh giá và tăng cường khả năng chống chịu theo yêu cầu của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Nghĩa vụ báo cáo theo Điều 14 của CRA đã có hiệu lực, yêu cầu nhà sản xuất phải gửi cảnh báo sớm tới ENISA và CSIRT quốc gia trong vòng 24 giờ khi phát hiện lỗ hổng đang bị khai thác tích cực hoặc sự cố nghiêm trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Nghĩa vụ báo cáo áp dụng cho cả các sản phẩm đã có mặt trên thị trường EU trước đó, không chỉ giới hạn ở sản phẩm mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Hạn chót báo cáo vào tháng 9 năm 2026 đang đến gần và việc tuân thủ đầy đủ được yêu cầu vào tháng 12 năm 2027, đòi hỏi các nhà sản xuất phần mềm, thực thể thương mại, người quản lý mã nguồn mở và các tổ chức phải thiết lập lộ trình rõ ràng. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Hầu hết các điều khoản của CRA sẽ có hiệu lực vào năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brinqa.com/resources/eu-cra-compliance-checklist)
- Ủy ban Châu Âu làm rõ rằng nghĩa vụ báo cáo của người quản lý phần mềm mã nguồn mở theo Điều 24(3) chỉ áp dụng từ ngày 11 tháng 12 năm 2027, do ngoại lệ áp dụng sớm của Điều 71(2) chỉ đẩy lịch lên ngày 11 tháng 9 năm 2026 cho nhà sản xuất mà không đề cập đến Điều 24. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Các thông báo theo Điều 14 được gửi đến CSIRT điều phối viên và ENISA; ENISA có thể sử dụng các thông báo nhận được để đề xuất rà soát toàn bộ các danh mục sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Nghĩa vụ báo cáo sự cố và lỗ hổng theo CRA có thời hạn chuyển tiếp ngắn hơn là 21 tháng, yêu cầu các nhà sản xuất phải có hệ thống báo cáo sẵn sàng vào tháng 8 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Các nhà nhập khẩu, đại diện ủy quyền và nhà phân phối sẽ cần triển khai các quy trình để xác minh rằng sản phẩm họ xử lý tuân thủ các quy định của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)

**Điều 14 CRA: báo cáo sự cố trong 24 và 72 giờ**

- Các mốc thời gian 24 giờ, 72 giờ và báo cáo cuối cùng đều bắt đầu tính từ thời điểm nhà sản xuất nhận biết được sự việc và không bị tạm dừng vì bất kỳ lý do hành chính nào như đăng ký nền tảng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Đồng hồ đếm ngược 24 giờ bắt đầu khi nhà sản xuất nhận thức được lỗ hổng đang bị khai thác chủ động hoặc sự cố nghiêm trọng; thông báo 72 giờ phải cung cấp thông tin chung và đánh giá ban đầu. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown), [2](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Thông báo về lỗ hổng hoặc sự cố phải được gửi đồng thời tới CSIRT liên quan và Cơ quan An ninh mạng Liên minh Châu Âu (ENISA). — EEC 2.0 ⚠, 2 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice), [2](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- CRA quy định hai tác nhân chính kích hoạt nghĩa vụ báo cáo: lỗ hổng đang bị khai thác tích cực và sự cố nghiêm trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Trong vòng 24 giờ kể từ khi phát hiện, tổ chức phải gửi cảnh báo sớm qua Nền tảng Báo cáo Đơn nhất (SRP) của ENISA, chỉ cần nêu rằng sản phẩm có lỗ hổng đang bị khai thác và các quốc gia thành viên EU nơi sản phẩm được bán. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Trong vòng 72 giờ kể từ khi nhận biết, tổ chức phải nộp thông báo chi tiết hơn bao gồm bản chất chung của lỗ hổng, phương thức khai thác và đánh giá ban đầu về tác động; đồng thời theo Điều 14(8) phải thông báo cho người dùng bị ảnh hưởng. — EEC 2.0 ⚠, 2 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements), [2](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Theo Điều 3(42), 'lỗ hổng đang bị khai thác tích cực' đòi hỏi bằng chứng đáng tin cậy rằng kẻ tấn công đã khai thác nó mà không có sự cho phép của chủ sở hữu hệ thống; các CVE chỉ công bố proof-of-concept hoặc chưa bị khai thác thực tế không kích hoạt quy tắc báo cáo 24 giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Cả hai tuyến báo cáo (lỗ hổng và sự cố) đều yêu cầu cảnh báo sớm trong vòng 24 giờ và thông báo trong vòng 72 giờ kể từ khi nhận thức được vấn đề. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Đối với tuyến báo cáo lỗ hổng, cảnh báo sớm phải được thực hiện chậm nhất 24 giờ sau khi nhận thức được việc khai thác tích cực, và thông báo lỗ hổng phải được thực hiện chậm nhất 72 giờ sau đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Đối với tuyến sự cố nghiêm trọng, báo cáo cuối cùng phải được nộp chậm nhất một tháng sau khi thông báo sự cố được gửi đi. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Điều 14(5) quy định sự cố nghiêm trọng bao gồm các sự cố ảnh hưởng hoặc có thể ảnh hưởng đến việc bảo vệ dữ liệu hoặc chức năng nhạy cảm, quan trọng, hoặc đưa mã độc vào sản phẩm hay hệ thống người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Điều 14(8) yêu cầu nhà sản xuất phải thông báo cho người dùng bị ảnh hưởng, và khi thích hợp là tất cả người dùng, sau khi nhận thức được sự cố, bao gồm các biện pháp cần thiết mà họ có thể thực hiện. — EEC 2.0 ⚠, 2 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting), [2](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Điều 14 của Quy định (EU) 2024/2847 bắt đầu có hiệu lực áp dụng từ ngày 11 tháng 9 năm 2026, yêu cầu cảnh báo sớm trong vòng 24 giờ và thông báo trong vòng 72 giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.noze.it/en/insights/cyber-resilience-act-24-hours-start-today)
- Tổ chức phải gửi cảnh báo ban đầu qua Nền tảng Báo cáo Đơn lẻ (SRP) của ENISA trong 24 giờ kể từ khi có dấu hiệu hợp lý về sự cố, và trong vòng 72 giờ (tính gộp cả 24 giờ đầu) phải cung cấp thông báo chi tiết hơn bao gồm mức độ nghiêm trọng, tác động và các bước giảm thiểu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Ngay khi có bản vá, nhà cung cấp có vài tuần để nộp báo cáo an ninh chính thức ghi nhận bản vá đó, và một tháng để nộp báo cáo cuối cùng toàn diện mô tả toàn bộ bức tranh sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Nhà sản xuất phải báo cáo các lỗ hổng đang bị khai thác tích cực và sự cố an ninh nghiêm trọng cho ENISA và CSIRT quốc gia liên quan thông qua Nền tảng Báo cáo Đơn nhất (Single Reporting Platform) của CRA. — EEC 2.0 ⚠, 2 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e), [2](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Nghĩa vụ báo cáo áp dụng cho cả các sản phẩm đủ điều kiện đã được cung cấp trên thị trường Liên minh trước ngày CRA áp dụng toàn diện. — EEC 1.0 ⚠, 1 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e)
- Điều 14 của CRA là điều khoản quy định về các nghĩa vụ báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Theo Điều 14, nhà sản xuất phải báo cáo cho Cơ quan An ninh mạng EU (ENISA) và Đội ứng cứu sự cố an ninh máy tính quốc gia (CSIRT) liên quan khi biết rằng một lỗ hổng trong sản phẩm đang bị khai thác tích cực hoặc đã xảy ra sự cố nghiêm trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- Đối với các lỗ hổng đang bị khai thác tích cực, khung thời gian cảnh báo sớm là 24 giờ để xác nhận việc khai thác và xác định sản phẩm bị ảnh hưởng; đồng hồ bắt đầu chạy ngay khi doanh nghiệp biết tin chứ không phải khi phát hành bản vá. — EEC 2.0 ⚠, 2 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith), [2](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Báo cáo cuối cùng phải được nộp trong vòng 14 ngày kể từ khi biện pháp khắc phục có sẵn, bao gồm toàn bộ chi tiết về sự cố và cách tổ chức đã xử lý. — EEC 2.0 ⚠, 2 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith), [2](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Đối với các sự cố nghiêm trọng ảnh hưởng tiêu cực đến khả năng bảo vệ tính toàn vẹn hoặc bảo mật dữ liệu, hoặc dẫn đến việc đưa mã độc vào, thời hạn cảnh báo sớm và thông báo vẫn giữ nguyên nhưng hạn chót nộp báo cáo cuối cùng là một tháng kể từ khi gửi thông báo sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- Doanh nghiệp nộp báo cáo một lần qua nền tảng SRP, hệ thống sẽ tự chuyển thông báo đến Đội ứng cứu sự cố an ninh mạng (CSIRT) nơi doanh nghiệp đặt trụ sở chính và đồng thời gửi cho ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act)
- Đối với sự cố nghiêm trọng, cảnh báo sớm phải được gửi trong vòng 24 giờ kể từ khi biết, bao gồm việc liệu sự cố có bị nghi ngờ do hành vi trái phép hoặc độc hại gây ra hay không. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Thông báo sự cố trong vòng 72 giờ phải cung cấp thông tin chung về bản chất sự cố, đánh giá ban đầu và các biện pháp khắc phục hoặc giảm thiểu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Báo cáo cuối cùng về sự cố nghiêm trọng phải được nộp trong vòng một tháng sau thông báo 72 giờ, bao gồm mô tả chi tiết, mức độ nghiêm trọng, loại mối đe dọa hoặc nguyên nhân gốc rễ, và các biện pháp giảm thiểu đã áp dụng. — EEC 1.0 ⚠, 2 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline), [2](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Ngoài việc báo cáo cơ quan chức năng, nhà sản xuất phải thông báo cho người dùng bị ảnh hưởng (và nếu thích hợp là tất cả người dùng) về sự cố hoặc lỗ hổng cùng các biện pháp họ có thể thực hiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Theo yêu cầu báo cáo của CRA, nhà sản xuất phải báo cáo các lỗ hổng đang bị khai thác chủ động và các sự cố an ninh mạng được chỉ định khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Nghĩa vụ báo cáo bắt đầu từ 11/9/2026 đi trước 15 tháng so với việc áp dụng phần cốt lõi của Quy định vào 11/12/2027, bao gồm các yêu cầu về thiết kế an ninh mạng, tài liệu kỹ thuật, tuyên bố phù hợp EU và dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Lỗ hổng bị khai thác chủ động là lỗ hổng có bằng chứng đáng tin cậy rằng kẻ xấu đã khai thác nó trong hệ thống mà không có sự cho phép của chủ sở hữu. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Sự cố nghiêm trọng là khi khả năng bảo vệ tính khả dụng, xác thực, toàn vẹn hoặc bảo mật của thông tin nhạy cảm bị xâm phạm, hoặc mã độc được đưa vào sản phẩm và có thể thực thi. — EEC 1.0 ⚠, 2 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act), [2](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Điều 14 yêu cầu nhà sản xuất phải báo cáo các lỗ hổng đang bị khai thác chủ động lên Nền tảng Báo cáo Đơn nhất (SRP) của ENISA và các CSIRT quốc gia. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Trong vòng 24 giờ kể từ khi biết về một lỗ hổng đang bị khai thác chủ động hoặc một sự cố nghiêm trọng, doanh nghiệp phải gửi "cảnh báo sớm" tới ENISA. — EEC 2.0 ⚠, 2 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant), [2](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Doanh nghiệp cần thiết lập quy trình báo cáo bắt buộc theo chuỗi 24 giờ, 72 giờ và báo cáo cuối cùng gửi tới CSIRT quốc gia và ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Đối với các sự cố nghiêm trọng, nhà sản xuất cũng phải gửi cảnh báo sớm trong vòng 24 giờ và thông báo sự cố trong vòng 72 giờ kể từ khi biết về sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Thông báo trong vòng 72 giờ phải nêu tên sản phẩm, bản chất chung của việc khai thác hoặc sự cố, các biện pháp khắc phục hoặc giảm thiểu đã thực hiện, các biện pháp người dùng có thể thực hiện và mức độ nhạy cảm của thông tin theo đánh giá của nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Theo Điều 14, các lỗ hổng đang bị khai thác tích cực và các sự cố nghiêm trọng phải được thông báo trong vòng 24 giờ kể từ khi nhà sản xuất biết được sự việc. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Các lỗ hổng bị khai thác tích cực và sự cố nghiêm trọng ảnh hưởng đến an ninh sản phẩm phải được báo cáo cho CSIRT điều phối và ENISA theo các mốc thời gian 24 giờ, 72 giờ và một báo cáo cuối cùng. — EEC 2.0 ⚠, 2 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act), [2](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Nhà sản xuất phải gửi cảnh báo sớm trong vòng 24 giờ kể từ khi nhận thức được sự cố hoặc lỗ hổng bị khai thác chủ động, bao gồm việc xác định các Quốc gia Thành viên liên quan nơi sản phẩm có mặt. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Thời hạn 24 giờ và 72 giờ là giới hạn tối đa tính từ thời điểm nhà sản xuất nhận thức được sự kiện liên quan, và khoảng thời gian 72 giờ không bắt đầu tính từ lúc gửi cảnh báo sớm. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Nghĩa vụ báo cáo theo Điều 14 yêu cầu quy trình báo cáo 24 giờ và 72 giờ, người dùng đã đăng ký trên nền tảng và tiêu chí quyết định những gì cần báo cáo, có hiệu lực từ ngày 11 tháng 9 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Đối với các nhà sản xuất không có cơ sở tại EU, Điều 14(7) quy định thứ tự ưu tiên báo cáo thông qua đại diện được ủy quyền, nhà nhập khẩu, nhà phân phối và vị trí người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Báo cáo sự cố là bảo mật, chỉ gửi tới CSIRT và ENISA chứ không công khai; tuy nhiên Điều 14(8) yêu cầu nhà sản xuất phải thông báo trực tiếp cho người dùng khi thích hợp, nếu không CSIRT có thể làm thay. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- ENISA đã công bố bản FAQ cập nhật về Nền tảng Báo cáo Đơn nhất (SRP) của CRA, trong đó có thông tin về quy trình báo cáo theo Điều 14 của CRA và các trường dữ liệu cần điền khi báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Nhà sản xuất nộp cảnh báo sớm, thông báo 72 giờ và báo cáo cuối cùng thông qua Nền tảng Báo cáo Duy nhất (Single Reporting Platform), và một lần nộp sẽ đồng thời đến CSIRT điều phối và ENISA theo Điều 14(7). — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Nghĩa vụ báo cáo lỗ hổng và sự cố áp dụng cho cả các sản phẩm đã có mặt trên thị trường, không chỉ sản phẩm mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-penalties-non-compliance)

**Nghĩa vụ doanh nghiệp phần mềm xuất khẩu theo CRA**

- Nghĩa vụ báo cáo áp dụng cho các nhà sản xuất sản phẩm có yếu tố số, bao gồm cả phần cứng và phần mềm có khả năng kết nối hoặc xử lý dữ liệu, từ router mạng đến ứng dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Đồng hồ báo cáo bắt đầu chạy từ thời điểm nhà sản xuất nhận biết được việc khai thác lỗ hổng hoặc sự cố nghiêm trọng, khiến việc phát hiện nhanh chóng trở nên thiết yếu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Phạm vi của CRA bao trùm nhà sản xuất, đại diện ủy quyền, nhà nhập khẩu, nhà phân phối và một số người quản lý phần mềm mã nguồn mở, áp dụng cho các sản phẩm có kết nối dữ liệu trực tiếp hoặc gián tiếp với thiết bị hay mạng lưới. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nghĩa vụ báo cáo lỗ hổng theo CRA áp dụng cho các nhà sản xuất sản phẩm có yếu tố số, bao gồm cả doanh nghiệp không có cơ sở chính tại EU nhưng phải xác định quốc gia thành viên để nộp báo cáo dựa trên đại diện ủy quyền, nhà nhập khẩu, nhà phân phối hoặc nơi có nhiều người dùng nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Yêu cầu báo cáo lỗ hổng của CRA không chỉ áp dụng cho sản phẩm mới mà còn áp dụng cho các sản phẩm đã được đưa ra thị trường trước ngày CRA có hiệu lực, miễn là sản phẩm vẫn đang được sử dụng và hỗ trợ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Nghĩa vụ báo cáo không chỉ giới hạn ở nhà sản xuất thương mại mà còn áp dụng cho những người quản lý phần mềm mã nguồn mở nếu họ tham gia vào các sản phẩm có yếu tố số. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Một sản phẩm bán năm 2025 có thể không cần dán nhãn CE theo CRA, nhưng nếu lỗ hổng của nó bị khai thác chủ động và nhà sản xuất biết điều đó từ ngày 11 tháng 9 năm 2026 trở đi thì vẫn phải báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Nghĩa vụ mới theo CRA áp dụng cho các nhà sản xuất sản phẩm có yếu tố số, bao gồm nhà sản xuất phần mềm (trừ mã nguồn mở phi thương mại), phần cứng máy tính, sản phẩm IoT và thiết bị tự động hóa công nghiệp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Sản phẩm cũ đã đưa ra thị trường trước ngày 11 tháng 12 năm 2027 được miễn tuân thủ toàn bộ CRA trừ khi bị sửa đổi đáng kể, nhưng Điều 69(3) quy định nghĩa vụ báo cáo theo Điều 14 vẫn áp dụng cho mọi sản phẩm đã có trên thị trường, kể cả sản phẩm xuất xưởng từ năm 2020. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Người quản lý phần mềm mã nguồn mở có nghĩa vụ riêng theo Điều 24(3) bắt đầu từ ngày 11 tháng 12 năm 2027, liên quan đến các lỗ hổng bị khai thác trong phạm vi phát triển của họ. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Bất kỳ tổ chức nào phân phối sản phẩm có kết nối mạng tại EU đều chịu sự điều chỉnh của CRA, bao gồm cả phần cứng và phần mềm; công ty không cần đặt trụ sở vật lý tại EU vẫn phải tuân thủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Phụ lục I của CRA quy định các yêu cầu an ninh mạng thiết yếu, bao trùm cả các thuộc tính bảo mật của sản phẩm có yếu tố số và quy trình xử lý lỗ hổng của nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e)
- Nếu hiểu sai trình tự các mốc thời gian, doanh nghiệp có thể bị lúng túng vào tháng 9 vì tưởng rằng có thời hạn đến năm 2027, hoặc đầu tư quá mức vào công việc đánh giá sự phù hợp trước khi cơ quan chức năng thực thi 18 tháng. — EEC 1.0 ⚠, 1 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e)
- Các nhà sản xuất ngoài EU có thể chỉ định một đại diện được ủy quyền tại EU theo Điều 18; việc này là tùy chọn vì các nhà nhập khẩu vẫn phải chịu trách nhiệm xác minh tại EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Nhà sản xuất phải chịu trách nhiệm thực hiện đầy đủ các yêu cầu trong Phụ lục I, trong khi nhà nhập khẩu và nhà phân phối chỉ có nghĩa vụ xác minh chứ không phải chịu các trách nhiệm kỹ thuật như xây dựng tài liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Một đội ngũ phần mềm đặt tại Austin, Sydney hay Thượng Hải mà cung cấp sản phẩm cho khách hàng EU đều được coi là nhà sản xuất theo quy định của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- CRA chuyển trách nhiệm an ninh mạng từ người dùng cuối sang nhà sản xuất, yêu cầu chứng minh rằng phần mềm được phát hành an toàn, biết rõ thành phần bên trong, theo dõi lỗ hổng sau phát hành và báo cáo sự cố đúng hạn. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- Một nhà cung cấp phần mềm Hoa Kỳ có khách hàng tại EU cũng nằm trong phạm vi điều chỉnh của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act)
- Đạo luật CRA áp dụng cho các chủ thể kinh tế đưa sản phẩm có yếu tố số ra thị trường EU trong quá trình hoạt động thương mại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Sản phẩm có yếu tố số được định nghĩa là sản phẩm phần mềm hoặc phần cứng có mục đích sử dụng dự kiến hoặc có thể dự đoán hợp lý bao gồm kết nối dữ liệu logic hoặc vật lý trực tiếp hoặc gián tiếp với thiết bị hoặc mạng lưới. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- CRA đặt ra các yêu cầu an ninh mạng bắt buộc đối với nhà sản xuất sản phẩm phần cứng và phần mềm có yếu tố số, bao trùm toàn bộ chuỗi giá trị từ lập kế hoạch, thiết kế, phát triển đến bảo trì. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Một số sản phẩm được coi là đặc biệt quan trọng đối với an ninh mạng có thể cần trải qua đánh giá của bên thứ ba bởi một tổ chức được chỉ định trước khi được bán trên thị trường EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Việc chứng nhận không phải lúc nào cũng bắt buộc; sự tham gia của bên thứ ba phụ thuộc vào danh mục sản phẩm và quy trình đánh giá sự phù hợp áp dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Bất kỳ doanh nghiệp nào vận chuyển sản phẩm vào EU từ bất kỳ đâu trên thế giới đều chịu sự điều chỉnh của CRA ngay khi sản phẩm tiếp cận thị trường, và phải chỉ định người đại diện được ủy quyền theo Điều 18. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Phạm vi của CRA được xác định theo chức năng, bao gồm phần cứng chứa phần mềm hoặc firmware, phần mềm độc lập, và các thành phần phần mềm/phần cứng bán riêng lẻ; phần mềm không kết nối mạng vẫn thuộc phạm vi. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Phạm vi áp dụng của CRA được xác định theo thị trường chứ không theo vị trí địa lý; nếu sản phẩm được cung cấp tại EU thì CRA sẽ áp dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Nếu sản phẩm có khả năng trao đổi thông tin số, trực tiếp hoặc gián tiếp, thì được coi là thuộc phạm vi điều chỉnh của CRA cho đến khi chứng minh được điều ngược lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Hướng dẫn của Ủy ban Châu Âu nhằm hỗ trợ các nhà sản xuất, nhà phát triển phần mềm và doanh nghiệp khác áp dụng CRA, bao gồm các yêu cầu an ninh mạng bắt buộc đối với sản phẩm có yếu tố số và các nghĩa vụ báo cáo liên quan. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- Phần mềm nguồn mở được phát triển ngoài hoạt động thương mại bị loại trừ khỏi phạm vi áp dụng của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Các nghĩa vụ khác ngoài báo cáo Điều 14 như yêu cầu thiết yếu, đánh giá sự phù hợp, dấu CE và thời gian hỗ trợ sẽ áp dụng từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Nhà nhập khẩu hoặc nhà phân phối sẽ bị coi là nhà sản xuất và phải tuân thủ Điều 13 và Điều 14 nếu họ đưa sản phẩm có yếu tố số ra thị trường dưới tên hoặc nhãn hiệu của mình, hoặc thực hiện sửa đổi đáng kể đối với sản phẩm đã có trên thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Phạm vi áp dụng bao gồm các sản phẩm có yếu tố số được cung cấp trên thị trường mà mục đích sử dụng dự kiến hoặc có thể dự đoán hợp lý bao gồm kết nối dữ liệu logic hoặc vật lý trực tiếp hoặc gián tiếp với thiết bị hoặc mạng lưới; Ủy ban Châu Âu liệt kê ứng dụng di động trong số các sản phẩm thuộc phạm vi này. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- CRA áp dụng cho tất cả các sản phẩm có yếu tố số, bao gồm cả phần cứng và phần mềm được thiết kế để kết nối trực tiếp hoặc gián tiếp với các thiết bị hoặc mạng khác. — EEC 2.0 ⚠, 2 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview), [2](https://cycode.com/blog/cyber-resilience-act)
- Nhà sản xuất phải đảm bảo sản phẩm được thiết kế và phát triển theo các yêu cầu an ninh mạng thiết yếu, bao gồm bảo vệ khỏi truy cập trái phép, bảo vệ tính khả dụng, xác thực, toàn vẹn và bảo mật của dữ liệu, cũng như giảm thiểu tác động của các sự cố tiềm ẩn. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- Đối với nhà sản xuất không có cơ sở chính tại Liên minh châu Âu, thứ tự xác định Quốc gia Thành viên để báo cáo lần lượt dựa trên đại diện được ủy quyền, nhà nhập khẩu, nhà phân phối hoặc quốc gia có số lượng người dùng sản phẩm cao nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Đạo luật yêu cầu nhà sản xuất phải tích hợp bảo mật vào vòng đời sản phẩm theo mô hình security-by-design để đảm bảo sản phẩm an toàn nhất có thể trước khi đưa ra thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html)
- Bất kỳ nhà sản xuất nào hiện đang bán vào EU hoặc muốn thâm nhập thị trường này đều nên nghiên cứu kỹ Đạo luật để xác định mình có bị ảnh hưởng hay không, vì có một số trường hợp được miễn trừ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html)
- Chỉ phần mềm mã nguồn mở được đưa ra thị trường, tức là cung cấp để phân phối hoặc sử dụng trong quá trình hoạt động thương mại, mới thuộc phạm vi điều chỉnh của Đạo luật Khả năng chống chịu không gian mạng (CRA). — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Việc cung cấp các sản phẩm có yếu tố số đủ điều kiện là phần mềm mã nguồn mở mà không được nhà sản xuất kiếm tiền từ đó thì không được coi là một hoạt động thương mại theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Khi một nhà sản xuất đưa ra thị trường một sản phẩm có yếu tố số là phần mềm mã nguồn mở, họ phải tuân thủ các nghĩa vụ dành cho nhà sản xuất theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Khung pháp lý hiện tại của EU chưa giải quyết vấn đề an ninh mạng đối với phần mềm không nhúng (non-embedded software), dù các cuộc tấn công ngày càng nhắm vào lỗ hổng trong những sản phẩm này gây ra chi phí đáng kể cho xã hội và kinh tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Một trong hai mục tiêu chính của Đạo luật là tạo điều kiện phát triển sản phẩm số an toàn bằng cách đảm bảo phần cứng và phần mềm khi đưa ra thị trường có ít lỗ hổng hơn, đồng thời yêu cầu nhà sản xuất coi trọng bảo mật trong suốt vòng đời sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Sản phẩm số hiện nay gặp hai vấn đề lớn: mức độ an ninh mạng thấp thể hiện qua các lỗ hổng phổ biến và việc cung cấp bản cập nhật bảo mật không đầy đủ, thiếu nhất quán; cùng với đó là người dùng thiếu hiểu biết và khả năng tiếp cận thông tin để lựa chọn hoặc sử dụng sản phẩm an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- CRA áp dụng cho hầu hết các sản phẩm có yếu tố kỹ thuật số được đưa vào thị trường EU, từ bóng đèn thông minh đến hệ thống điều khiển công nghiệp; bất kỳ sản phẩm nào kết nối với thiết bị hoặc mạng đều thuộc phạm vi điều chỉnh. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Sản phẩm không được phép đưa ra thị trường EU nếu còn tồn tại các lỗ hổng đã biết có thể bị khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- CRA áp dụng cho bất kỳ ai sản xuất, nhập khẩu hoặc phân phối sản phẩm kết nối ở bất kỳ đâu trên thế giới và bán vào thị trường EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nhà sản xuất ngoài EU bán sản phẩm kết nối vào EU chịu các nghĩa vụ giống hệt như một công ty Đức; nếu không có cơ sở tại EU thì thường cần một nhà nhập khẩu có trụ sở tại EU và trong nhiều trường hợp cần một đại diện được ủy quyền để lưu giữ tài liệu kỹ thuật. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Các nhà phát triển phần mềm phải tuân thủ nghĩa vụ về phát triển an toàn, xử lý lỗ hổng phối hợp và cung cấp danh mục thành phần phần mềm (software bill of materials). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu)
- Các sản phẩm phần mềm thuộc phạm vi điều chỉnh của CRA bao gồm firmware, hệ điều hành, ứng dụng di động, ứng dụng máy tính để bàn và trò chơi điện tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Phần mềm được coi là sản phẩm có yếu tố số thuộc phạm vi điều chỉnh nếu được cung cấp cho người dùng và thực thi ở phía người dùng, bao gồm tiện ích mở rộng trình duyệt và ứng dụng cài đặt cục bộ như Electron. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Ứng dụng web hoặc PWA chỉ chạy trên trình duyệt không thuộc phạm vi điều chỉnh của CRA với tư cách là sản phẩm, mà thuộc phạm vi của NIS2. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Từ ngày 11 tháng 9 năm 2026, các sản phẩm mang rủi ro bị phạt cao nhất theo CRA lại chính là những sản phẩm đã được xuất xưởng từ nhiều năm trước, do nghĩa vụ báo cáo áp dụng cho cả đội ngũ sản phẩm cũ. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Để có thể báo cáo một lỗ hổng đang bị khai thác trong vòng 24 giờ, nhà sản xuất trước tiên phải giải quyết được bài toán kiểm kê: biết chính xác những gì nằm trong firmware của sản phẩm đã xuất xưởng trước đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Các công ty ngoài EU vẫn thuộc phạm vi điều chỉnh nếu họ bán hoặc phân phối sản phẩm áp dụng tại EU, khiến việc tuân thủ CRA là điều kiện tiên quyết để tiếp cận thị trường này. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Phần mềm phân phối trên đám mây cũng thuộc phạm vi điều chỉnh khi đáp ứng tiêu chí sản phẩm có yếu tố số, đảm bảo các mô hình dịch vụ mới vẫn phải chịu trách nhiệm. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- CRA bắt buộc tất cả các sản phẩm có yếu tố số, bao gồm cả xử lý dữ liệu từ xa, được đưa vào thị trường châu Âu phải tuân thủ quy định này. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- CRA điều chỉnh các sản phẩm có yếu tố số (PDE), bao gồm nhiều loại phần cứng và phần mềm, nhưng loại trừ thiết bị y tế, ô tô và các loại sản phẩm khác đã có quy tắc an toàn riêng. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Mục tiêu chính của CRA là giảm chi phí do vi phạm dữ liệu và tăng niềm tin của khách hàng đối với các sản phẩm có yếu tố số. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Sản phẩm đã có trên thị trường trước ngày 11 tháng 12 năm 2027 chỉ cần đáp ứng các yêu cầu của CRA nếu nó trải qua sửa đổi đáng kể kể từ ngày đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Bất kỳ ai sửa đổi đáng kể một sản phẩm và cung cấp ra thị trường, chẳng hạn như nhà tích hợp hệ thống, cũng được đối xử tương tự như nhà sản xuất đối với phần bị ảnh hưởng hoặc toàn bộ sản phẩm nếu an ninh mạng tổng thể bị ảnh hưởng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Nghĩa vụ báo cáo áp dụng cho cả các sản phẩm đã có mặt trên thị trường EU, do đó nhà sản xuất không thể trì hoãn đến năm 2027 mà danh mục sản phẩm hiện tại đã nằm trong phạm vi điều chỉnh từ tháng 9 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)

**Danh mục tuân thủ CRA cho nhà sản xuất ngoài EU và CE marking**

- Các báo cáo theo CRA được nộp qua Nền tảng Báo cáo Duy nhất của ENISA, hệ thống này sẽ gửi thông báo đồng thời đến ENISA và CSIRT quốc gia liên quan, thay thế các kênh quốc gia phân mảnh bằng một lần nộp duy nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Việc truy cập nền tảng báo cáo yêu cầu đăng ký trước, và do đồng hồ báo cáo không tạm dừng để chờ làm quen hệ thống, các nhà sản xuất nên đăng ký ngay khi nền tảng mở truy cập, đồng thời thiết lập người đại diện chính và dự phòng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Trước thời hạn 11 tháng 9 năm 2026, nhà sản xuất cần lập danh sách tất cả sản phẩm có yếu tố số đang bán hoặc chào bán tại EU, xác định pháp nhân chịu trách nhiệm, lập bản đồ thời gian hỗ trợ và xác nhận sản phẩm nào phụ thuộc vào xử lý dữ liệu từ xa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Đội ngũ an ninh cần xây dựng hoặc cập nhật chính sách công bố lỗ hổng, quy trình SBOM, giám sát khai thác, luồng phát hành bản vá và mẫu thông báo khách hàng; đội ngũ pháp lý cần xem xét nghĩa vụ của nhà nhập khẩu, phân phối và thành phần mã nguồn mở. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nhà sản xuất cần xây dựng quy trình báo cáo CRA trước ngày 11 tháng 9 năm 2026 vì các nghĩa vụ thực thi đầu tiên liên quan đến việc phát hiện, leo thang, thông báo và thu thập bằng chứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Việc không tuân thủ nghĩa vụ báo cáo lỗ hổng theo CRA có thể dẫn đến hậu quả bổ sung như thu hồi sản phẩm, đình chỉ khỏi thị trường EU hoặc mất dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Để chuẩn bị tuân thủ CRA, nhà sản xuất cần xây dựng quy trình phân loại lỗ hổng rõ ràng, sẵn sàng ứng phó sự cố theo thời hạn 24h/72h/14d, tích hợp với cơ sở dữ liệu lỗ hổng như KEV và EUVD, cũng như chuẩn bị kênh liên lạc với CSIRT và cơ quan chức năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Thông báo được gửi tới Đội ứng cứu sự cố an ninh máy tính (CSIRT) nơi nhà sản xuất có cơ sở chính, và trừ trường hợp ngoại lệ đặc biệt, thông tin sẽ được cung cấp đồng thời cho ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- CSIRT nhận thông báo ban đầu sẽ chia sẻ ngay lập tức thông báo đó với tất cả các CSIRT khác trên lãnh thổ mà sản phẩm có yếu tố số đã được cung cấp. — EEC 1.0 ⚠, 2 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting), [2](https://www.european-cyber-resilience-act.com)
- Cả nhà sản xuất và người quản lý phần mềm mã nguồn mở đều bắt buộc phải gửi thông báo qua Nền tảng Báo cáo Đơn lẻ (SRP). — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- Đối với nhà sản xuất không có cơ sở tại EU, CSIRT tiếp nhận báo cáo được xác định dựa trên đại diện được ủy quyền, sau đó đến nhà nhập khẩu, nhà phân phối, hoặc quốc gia thành viên có nhiều người dùng nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Việc báo cáo được thực hiện qua một điểm duy nhất là Nền tảng Báo cáo Đơn nhất do ENISA thiết lập và quản lý, thay vì nộp hồ sơ riêng lẻ cho từng cơ quan quốc gia. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Để tuân thủ thời hạn 24 giờ và 72 giờ, nhà sản xuất cần thiết lập cơ chế báo cáo lỗ hổng, quy trình xác minh và đánh giá tác động, chuẩn bị bản vá bảo mật hoặc biện pháp giảm thiểu tạm thời, cũng như quy trình thông báo cho CSIRT, ENISA và người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Nhà sản xuất phần mềm, phần cứng, IoT và các sản phẩm có yếu tố số không nên chờ đến năm 2027 mà cần đánh giá ngay xem tổ chức đã có các quy trình cần thiết để tiếp nhận, đánh giá báo cáo, thông báo cho cơ quan chức năng và giao tiếp với người dùng hay chưa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Điểm số mức độ nghiêm trọng cao từ máy quét hoặc bằng chứng khái niệm thiện chí không tự nó xác lập rằng lỗ hổng đang bị khai thác tích cực; Điều 3(42) yêu cầu bằng chứng đáng tin cậy về việc khai thác ác ý trong hệ thống mà không có sự cho phép của chủ sở hữu. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Các mốc thời hạn 24 giờ và 72 giờ là thời hạn báo cáo chứ không phải quy tắc yêu cầu vá lỗi trong vòng 72 giờ, và CSIRT tiếp nhận có thể yêu cầu báo cáo trạng thái trung gian. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- CRA không yêu cầu báo cáo đối với các lỗ hổng đã biết nhưng chưa bị khai thác tích cực, bất kể mức độ nghiêm trọng của chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Theo Điều 16(2) của CRA, việc phổ biến thông báo có thể bị trì hoãn trong thời gian cần thiết tối thiểu dựa trên các lý do an ninh mạng chính đáng, đặc biệt khi nhà sản xuất yêu cầu và xét theo mức độ nhạy cảm của thông tin. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Sau ngày 11 tháng 12 năm 2027, nhà sản xuất không còn được phép đưa sản phẩm ra thị trường EU một cách hợp pháp nếu không có dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e)
- Điều 30 của CRA quy định về việc gắn dấu CE cho sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Nhà sản xuất phải lập danh mục vật liệu phần mềm (SBOM) để nhận diện và ghi nhận các lỗ hổng cũng như thành phần phần mềm, lưu trữ trong tài liệu kỹ thuật ít nhất 10 năm hoặc bằng thời gian hỗ trợ sản phẩm, tùy khoảng thời gian nào dài hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Phần mềm độc lập (standalone software) như ứng dụng quản lý mật khẩu hoặc kế toán được coi là sản phẩm có yếu tố số thuộc phạm vi điều chỉnh của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- SBOM không cần công bố công khai nhưng phải cung cấp cho cơ quan giám sát thị trường khi được yêu cầu và phải được sử dụng chủ động trong việc xử lý lỗ hổng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- CRA yêu cầu sản phẩm đến tay khách hàng mà không có các lỗ hổng có thể bị khai thác đã biết, dựa trên khả năng khai thác thực tế trong điều kiện thực tế chứ không chỉ về mặt lý thuyết. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- CRA yêu cầu nhà sản xuất lập tài liệu hệ thống các lỗ hổng khi biết đến chúng, áp dụng kiểm tra bảo mật hiệu quả và thường xuyên, đồng thời phát hành sản phẩm không có lỗ hổng có thể khai thác đã biết theo tiêu chuẩn liên tục chứ không phải định kỳ. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- Từ ngày 11 tháng 12 năm 2027, sản phẩm có yếu tố số cần có dấu CE để tiếp cận thị trường EU, chứng tỏ nhà sản xuất đã đánh giá sản phẩm theo các yêu cầu thiết yếu của CRA, lập tài liệu kỹ thuật và ký Tuyên bố Phù hợp EU. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.dataguard.com/cyber-resilience-act), [2](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)
- CRA yêu cầu nhà sản xuất tạo Danh mục Vật liệu Phần mềm (SBOM) bao gồm ít nhất các phụ thuộc cấp cao nhất và lưu giữ trong tài liệu kỹ thuật. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.dataguard.com/cyber-resilience-act), [2](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Nhà sản xuất phải cung cấp các bản cập nhật bảo mật trong 5 năm, hoặc trong suốt vòng đời sản phẩm nếu ngắn hơn. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.dataguard.com/cyber-resilience-act), [2](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Để chuẩn bị tuân thủ nghĩa vụ báo cáo, doanh nghiệp cần đăng ký trên Nền tảng Báo cáo Đơn nhất (SRP), chỉ định người phụ trách và người dự phòng, đồng thời lập bản đồ tương tác giữa thông báo CRA với các nghĩa vụ NIS2 và GDPR. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act)
- Các yêu cầu thiết yếu về an ninh mạng, đánh giá sự phù hợp, dấu CE và khung hình phạt theo Điều 64 sẽ bắt đầu áp dụng từ ngày 11 tháng 12 năm 2027. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline), [2](https://gencompl.ai/regulations/cyber-resilience-act)
- Hầu hết các sản phẩm được tự đánh giá sự phù hợp, nhưng các sản phẩm quan trọng thuộc Phụ lục III (Lớp I và Lớp II) và sản phẩm quan trọng thuộc Phụ lục IV phải tuân theo lộ trình đánh giá khắt khe hơn, thường yêu cầu tổ chức được chỉ định (notified body). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Nhà sản xuất phải biên soạn tài liệu kỹ thuật theo Phụ lục VII và lưu giữ trong mười năm sau khi sản phẩm được đưa ra thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/explained.html)
- Các sản phẩm mặc định có thể tự đánh giá (Mô-đun A), sản phẩm quan trọng sử dụng tiêu chuẩn hài hòa hoặc tổ chức được chỉ định, còn sản phẩm tới hạn yêu cầu chứng nhận bắt buộc. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.cyberresilienceact.eu/explained.html), [2](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Sau khi hoàn tất đánh giá sự phù hợp và lập tuyên bố phù hợp EU, nhà sản xuất phải gắn dấu CE như dấu hiệu trực quan cho thấy quy trình đã hoàn tất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/explained.html)
- Để chuẩn bị tuân thủ CRA, tổ chức cần kiểm toán toàn diện để xác định tất cả sản phẩm kết nối, đánh giá sản phẩm nào thuộc phạm vi CRA và cung cấp lý do pháp lý bằng văn bản cho bất kỳ trường hợp loại trừ nào. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Tổ chức cần xây dựng chuỗi leo thang bằng cách phân công trách nhiệm nội bộ, chuẩn bị tài khoản EU Login và thông tin cần thiết cho lần nộp SRP đầu tiên. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Các nhà cung cấp quan trọng phải được kiểm toán và các thỏa thuận thương mại phải được cập nhật để phù hợp với nghĩa vụ minh bạch của CRA, tránh khoảng trống hợp đồng trở thành rủi ro pháp lý khi xảy ra sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Nhà sản xuất phải vận hành chính sách công bố lỗ hổng phối hợp với một đầu mối liên hệ được nêu rõ, và thông báo cho bên duy trì khi phát hiện lỗi trong thành phần nguồn mở hoặc bên thứ ba đã tích hợp. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Sản phẩm phải đáp ứng các yêu cầu thiết yếu như không có lỗ hổng có thể khai thác đã biết khi phát hành, cấu hình an toàn mặc định, bề mặt tấn công tối thiểu và cơ chế phân phối bản cập nhật bảo mật an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Hầu hết các nhóm xây dựng quy trình công bố và xử lý lỗ hổng dựa trên tiêu chuẩn ISO/IEC 29147 và ISO/IEC 30111 vì chúng khớp với ngôn ngữ của Phần II Phụ lục I. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- CRA giới thiệu 21 yêu cầu an ninh mạng thiết yếu đối với nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Mặc dù yêu cầu chính thức về SBOM thuộc phần áp dụng năm 2027, việc sẵn sàng SBOM là cần thiết cho thời hạn năm 2026 để có thể báo cáo nhanh chóng các lỗ hổng đang bị khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Quản lý lỗ hổng theo CRA đòi hỏi một quy trình quản lý lỗ hổng được lập thành văn bản bao trùm toàn bộ danh mục sản phẩm, khả năng đẩy bản cập nhật bảo mật kịp thời, chính sách công khai về tiết lộ lỗ hổng có phối hợp và tài liệu hóa cách giải quyết lỗ hổng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Nhà sản xuất phải duy trì gói tài liệu kỹ thuật chi tiết bao gồm thiết kế, đánh giá rủi ro bảo mật, SBOM, kết quả kiểm thử và lịch sử bản vá, lưu giữ trong 10 năm và cung cấp cho cơ quan giám sát thị trường khi được yêu cầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Theo yêu cầu thiết kế an toàn của CRA, sản phẩm phải bảo vệ tính bảo mật và toàn vẹn của dữ liệu, áp dụng quyền truy cập tối thiểu, bật bảo mật theo mặc định, có khả năng nhận và áp dụng bản cập nhật bảo mật, đồng thời giảm thiểu bề mặt tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Đến ngày 11 tháng 12 năm 2027, mọi sản phẩm thuộc phạm vi điều chỉnh phải tuân thủ đầy đủ và được gắn dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Phụ lục I Phần I của CRA đặt ra 13 yêu cầu an ninh mạng bao gồm: không có lỗ hổng có thể khai thác đã biết, cấu hình an toàn mặc định, cập nhật bảo mật, bảo vệ truy cập, tính bảo mật và toàn vẹn dữ liệu, tối thiểu hóa dữ liệu, khả năng chống chịu, thu hẹp bề mặt tấn công, giám sát an ninh và xóa dữ liệu an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Hướng dẫn của Ủy ban Châu Âu giải thích cách xử lý các nghĩa vụ báo cáo, quản lý lỗ hổng bảo mật và đánh giá rủi ro an ninh mạng theo CRA, cũng như xác định những sản phẩm nào thuộc phạm vi điều chỉnh. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- CRA áp đặt nhiều nghĩa vụ lên nhà sản xuất, bao gồm yêu cầu bảo mật ngay từ thiết kế, quản lý lỗ hổng liên tục, tài liệu kỹ thuật, đánh giá sự phù hợp và dán nhãn CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Nếu một lỗ hổng đang bị khai thác tích cực bắt nguồn từ thành phần của bên thứ ba, việc báo cáo chỉ bắt buộc nếu lỗ hổng đó có thể bị khai thác trong chính sản phẩm của nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Nhà sản xuất phải thông báo cho người dùng bị ảnh hưởng và, nếu thích hợp, cho tất cả người dùng. Nếu họ không làm điều này kịp thời, CSIRT liên quan có thể trực tiếp cung cấp thông tin đó cho người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Nhà sản xuất phải thực hiện đánh giá rủi ro an ninh mạng có tài liệu hóa, thẩm định các thành phần của bên thứ ba, cung cấp danh mục vật liệu phần mềm (SBOM) và duy trì thời gian hỗ trợ ít nhất 5 năm. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Sản phẩm đáp ứng Quy định CRA sẽ mang dấu CE; sản phẩm không đáp ứng có thể bị thu hồi hoặc rút khỏi thị trường và nhà sản xuất có thể bị phạt. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Nhà nhập khẩu hoặc nhà phân phối bán sản phẩm dưới tên riêng của mình, hoặc sửa đổi đáng kể sản phẩm, sẽ trở thành nhà sản xuất và chịu các nghĩa vụ tương ứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Đối với sản phẩm thuộc hạng mặc định (Default), quy trình đánh giá sự phù hợp là Module A - kiểm soát nội bộ (tự đánh giá), bất kể có sử dụng tiêu chuẩn hài hòa hay không. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Nhà nhập khẩu và nhà phân phối có trách nhiệm xác minh rằng sản phẩm tuân thủ CRA trước khi đưa ra thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- Nhà sản xuất phải đảm bảo tuân thủ các yêu cầu an ninh mạng và duy trì tài liệu kỹ thuật. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- ENISA cảnh báo rằng thông báo gửi sai CSIRT có thể bị vô hiệu hóa và phải nộp lại cho đúng cơ quan, do đó doanh nghiệp cần ghi nhận đánh giá định tuyến trước khi xảy ra sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Đại diện được chỉ định trên nền tảng SRP sử dụng tài khoản EU Login cá nhân có xác thực đa yếu tố (MFA), và mỗi nhà sản xuất có một Đại diện chính cùng tối đa 20 Đại diện phụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Để tuân thủ Đạo luật CRA, nhà sản xuất cần tuyên bố sản phẩm phù hợp với Đạo luật, cung cấp tài liệu kỹ thuật, dán dấu hợp chuẩn và lập bản tuyên bố hợp chuẩn EU bằng văn bản. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html)
- Cộng đồng mã nguồn mở đã phát triển nhiều tài nguyên miễn phí để hỗ trợ tuân thủ CRA, bao gồm danh sách kiểm tra yêu cầu tuân thủ CRA của OpenChain. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Đạo luật đặt ra mục tiêu cụ thể là đảm bảo các nhà sản xuất cải thiện bảo mật cho sản phẩm có yếu tố số ngay từ giai đoạn thiết kế, phát triển và trong suốt toàn bộ vòng đời sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Đạo luật hướng tới việc đảm bảo một khung an ninh mạng nhất quán, giúp các nhà sản xuất phần cứng và phần mềm dễ dàng tuân thủ hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Nhà sản xuất cần thiết lập kênh hoạt động 24/7 để đảm bảo đáp ứng được yêu cầu cảnh báo sớm sự cố trong vòng 24 giờ của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Nhà sản xuất ngoài EU bắt buộc phải chỉ định một đại diện ủy quyền tại EU để xử lý các yêu cầu từ cơ quan chức năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Nhà sản xuất phải thực hiện thẩm định chuỗi cung ứng đối với mọi thành phần của bên thứ ba; nếu tích hợp và sửa đổi đáng kể một thành phần, họ sẽ trở thành nhà sản xuất theo pháp luật. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Ngay cả các sản phẩm chưa được phân loại (default) cũng phải đáp ứng các yêu cầu an ninh mạng thiết yếu và thường yêu cầu dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Nếu doanh nghiệp nhập khẩu một sản phẩm và đổi thương hiệu hoặc sửa đổi chức năng bảo mật của nó, doanh nghiệp đó sẽ phải chịu toàn bộ trách nhiệm của nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Việc tuân thủ CRA giúp sản phẩm có được dấu CE, tín hiệu cho khách hàng thấy sản phẩm an toàn và được hỗ trợ, đồng thời việc duy trì SBOM cho phép phản ứng nhanh khi có lỗ hổng mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- CRA gắn an ninh mạng với chế độ dán nhãn CE, khiến sản phẩm không tuân thủ không thể được bán hợp pháp tại EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nhà nhập khẩu và nhà phân phối có nghĩa vụ thẩm định, xác minh dấu CE và lưu giữ hồ sơ đối với các chủ thể kinh tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu)
- Đánh giá rủi ro an ninh mạng của nhà sản xuất theo CRA phải bao trùm toàn bộ sản phẩm có yếu tố số, bao gồm cả xử lý dữ liệu từ xa và các chức năng hỗ trợ đi kèm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Điều 13(2) yêu cầu nhà sản xuất thực hiện đánh giá rủi ro an ninh mạng và tính đến kết quả đánh giá đó trong các giai đoạn lập kế hoạch, thiết kế, phát triển, sản xuất, phân phối và bảo trì sản phẩm nhằm giảm thiểu rủi ro và ngăn ngừa sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Nhà sản xuất có thể thực hiện một đánh giá rủi ro duy nhất đáp ứng nhu cầu của nhiều đạo luật khác nhau, nhưng phải chứng minh được sự tuân thủ đối với từng đạo luật riêng lẻ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Kết quả quét, CVE đã công bố nhưng chưa bị khai thác trong sản phẩm, tiết lộ có phối hợp, hay kết quả kiểm thử thâm nhập nội bộ không kích hoạt nghĩa vụ báo cáo 24 giờ, và Điều 14 không buộc doanh nghiệp phải chủ động săn tìm việc khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Nếu lỗ hổng trong thành phần bên thứ ba không thể bị khai thác trong sản phẩm của doanh nghiệp, nghĩa vụ báo cáo theo Điều 14 không phát sinh, dù CVE đó đang bị khai thác tích cực ở sản phẩm khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Yêu cầu giao sản phẩm không có lỗ hổng có thể khai thác đã biết tại Phụ lục I là nghĩa vụ áp dụng từ tháng 12 năm 2027, và hướng dẫn ghi nhận rằng các phát hiện từ phân tích do AI hỗ trợ cũng cấu thành sự 'nhận biết' về lỗ hổng này. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Việc đưa sản phẩm ra thị trường khi có lỗ hổng đã biết có thể bị khai thác, sử dụng mật khẩu mặc định không thể thay đổi, không có cơ chế cập nhật bảo mật hoặc không hỗ trợ bảo mật sẽ kích hoạt mức phạt cao nhất của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Việc thiếu Danh mục vật liệu phần mềm (SBOM) hoặc SBOM không phản ánh đúng các thành phần thực tế trong sản phẩm đã xuất xưởng, cũng như thiếu chính sách tiết lộ lỗ hổng phối hợp, đều là những rủi ro dẫn đến mức phạt cao nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Nhà sản xuất phải thiết kế và duy trì sản phẩm theo yêu cầu của CRA, thực hiện đánh giá sự phù hợp, lưu giữ tài liệu kỹ thuật, cung cấp bản cập nhật bảo mật và xử lý lỗ hổng sau khi đưa ra thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Nhà nhập khẩu phải xác minh dấu CE và Tuyên bố phù hợp, lưu giữ tài liệu, hợp tác với cơ quan chức năng và đảm bảo chỉ đưa sản phẩm tuân thủ vào thị trường EU. — EEC 2.0 ⚠, 2 nguồn: [1](https://cycode.com/blog/cyber-resilience-act), [2](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Tuân thủ CRA đòi hỏi các thực hành liên tục bao gồm kỹ thuật an toàn theo thiết kế, xử lý lỗ hổng, giám sát hậu thị trường và minh bạch Danh mục Vật tư Phần mềm (SBOM), được hỗ trợ bởi tài liệu kỹ thuật và bằng chứng sẵn sàng kiểm toán. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Để đơn giản hóa việc tuân thủ ở quy mô lớn, các nhóm nên tập trung hóa bằng chứng, tự động hóa việc tạo SBOM và phối hợp khắc phục giữa các đối tác kỹ thuật và chuỗi cung ứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Các nhà sản xuất, nhà nhập khẩu và nhà phân phối cần điều chỉnh vòng đời bảo mật sản phẩm theo Điều 13 và 14 của CRA để tránh bị phạt, cấm tiếp cận thị trường hoặc chậm trễ trong việc dán nhãn CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brinqa.com/resources/eu-cra-compliance-checklist)
- CRA đưa ra các yêu cầu bảo mật bắt buộc đối với các sản phẩm phần mềm và phần cứng có yếu tố số được bán tại Liên minh Châu Âu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brinqa.com/resources/eu-cra-compliance-checklist)
- Danh sách kiểm tra tuân thủ CRA bao gồm các thực hành tốt nhất như phát triển an toàn ngay từ thiết kế, tạo SBOM, lập tài liệu rủi ro và theo dõi khắc phục. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brinqa.com/resources/eu-cra-compliance-checklist)
- ENISA đã công bố Tài liệu Tư vấn Kỹ thuật về Danh mục Vật tư Phần mềm (SBOM), mô tả mô hình dữ liệu SBOM, định dạng, vòng đời tích hợp CI/CD và các khuyến nghị bảo mật dành cho phần mềm. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- ENISA ban hành tài liệu hướng dẫn về cơ chế cập nhật an toàn, chia quá trình cập nhật thành bảy bước và liệt kê 38 biện pháp kiểm soát, nhắm tới đối tượng là các nhà sản xuất sản phẩm có yếu tố số, đặc biệt là doanh nghiệp vừa và nhỏ (SMEs). — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- ENISA công bố Sổ tay Thiết kế An toàn và Mặc định An toàn (Secure by Design and Default Playbook) gồm 22 sổ tay hướng dẫn áp dụng các nguyên tắc bảo mật trong suốt vòng đời sản phẩm, hướng tới đối tượng là các SMEs và cơ quan quản lý quốc gia. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- ENISA đang tham vấn công khai dự thảo Tài liệu Tư vấn Kỹ thuật cung cấp các mẫu tệp security.txt, chính sách tiết lộ lỗ hổng phối hợp (CVD) và bản tin bảo mật, liên kết các mẫu này với yêu cầu xử lý lỗ hổng ở Phụ lục I Phần II và nghĩa vụ báo cáo theo Điều 14. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Từ ngày 11 tháng 12 năm 2027, sản phẩm cần có đánh giá sự phù hợp hoàn chỉnh, dấu CE, tuyên bố sự phù hợp của EU và tài liệu kỹ thuật theo Phụ lục VII. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Nhà phân phối phải xác minh dấu CE và các tài liệu liên quan trước khi bán sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Việc bán một mô-đun camera ngoài EU mà không có tuyên bố sự phù hợp là một hành vi vi phạm, với mức phạt thuộc khung 10 triệu euro. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Để chuẩn bị cho giai đoạn 2027, nhà sản xuất cần thiết kế bảo mật vào sản phẩm, chuẩn bị tài liệu kỹ thuật và lên kế hoạch đánh giá sự phù hợp cũng như dán nhãn CE theo các tiêu chuẩn hài hòa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)
- CRA yêu cầu bảo mật trong toàn bộ vòng đời sản phẩm, bao gồm cả cập nhật và xử lý lỗ hổng sau khi bán; việc xây dựng quy trình bảo trì và cập nhật ngay từ bây giờ sẽ phục vụ cho cả nghĩa vụ báo cáo và các yêu cầu thiết yếu sau này. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)
- Do CRA áp dụng xuyên suốt chuỗi cung ứng, việc lựa chọn nhà cung cấp phần cứng và linh kiện có theo dõi lộ trình CRA và thiết kế tuân thủ, tốt nhất là thuộc thẩm quyền tài phán châu Âu, sẽ giúp giảm thiểu rủi ro. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)
- Nhà sản xuất phải liên tục đánh giá và giảm thiểu rủi ro liên quan đến sản phẩm có yếu tố số (PDE) trong suốt vòng đời sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Sau khi đưa ra thị trường, nhà sản xuất phải giám sát rủi ro an ninh mạng và triển khai kịp thời các bản cập nhật miễn phí trong ít nhất năm năm; nếu phát hiện lỗ hổng thì phải hành động ngay lập tức. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Nhà sản xuất phải cung cấp tài liệu kỹ thuật toàn diện và hướng dẫn thân thiện với người dùng để đảm bảo người dùng cuối hiểu rõ về các tính năng bảo mật của sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Đối với danh mục mặc định (chiếm khoảng 90% sản phẩm có yếu tố số), nhà sản xuất có thể đạt tuân thủ thông qua tự đánh giá và lập hồ sơ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)

**Chuẩn bị tuân thủ quy định an ninh mạng EU cho doanh nghiệp CNTT Việt Nam**

- Chi phí tuân thủ quy định và pháp lý hiện chiếm 11,6% giá sản phẩm đối với các nhà sản xuất CPG trên toàn cầu, tương đương với biên lợi nhuận của nhà sản xuất (11,0%). — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Việc chuẩn bị sẵn sàng cho nghĩa vụ báo cáo là vấn đề về quy trình và quản trị có thể giải quyết trong vài tuần và đã đến hạn, trong khi sự phù hợp đầy đủ là chương trình kỹ thuật sản phẩm và tài liệu cần phần lớn thời gian còn lại đến năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Doanh nghiệp cần duy trì danh mục kiểm kê các sản phẩm đang được hỗ trợ cùng thời hạn hỗ trợ của chúng để nhanh chóng xác định sản phẩm nào thuộc phạm vi điều chỉnh khi xảy ra sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- 66% các tổ chức vẫn hoàn toàn không biết về những gì sắp diễn ra liên quan đến các hạn chót của Đạo luật CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Ưu tiên trước mắt để chuẩn bị cho nghĩa vụ báo cáo là giám sát sản phẩm đang hoạt động trên thị trường, chuẩn bị sẵn sổ tay vận hành (runbook), nắm rõ CSIRT của mình và đăng ký trên nền tảng báo cáo để quy trình không bị ứng biến dưới áp lực thời gian 24 giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)

**Chế tài xử phạt CRA và tác động đến doanh nghiệp nhỏ**

- Do nghĩa vụ báo cáo áp dụng cho cả các sản phẩm đã có trên thị trường, mọi sản phẩm có yếu tố số đang được hỗ trợ đều phải nằm trong quy trình giám sát và báo cáo, điều này có thể là một gánh nặng lớn đối với danh mục sản phẩm rộng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- CRA miễn trừ nghĩa vụ báo cáo lỗ hổng cho các doanh nghiệp siêu nhỏ và nhỏ, được định nghĩa theo khuyến nghị của EU là công ty có dưới 50 nhân viên và doanh thu/tổng bảng cân đối kế toán không quá 10 triệu euro (doanh nghiệp nhỏ), hoặc dưới 10 nhân viên và không quá 2 triệu euro (doanh nghiệp siêu nhỏ). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- ENISA vận hành một bộ phận hỗ trợ (helpdesk) đặc biệt chú ý đến các doanh nghiệp vừa và nhỏ (SMEs), và các CSIRT được chỉ định làm điều phối viên cũng bắt buộc phải cung cấp hỗ trợ về nghĩa vụ báo cáo theo Điều 14. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Các quy định về phạt hành chính sẽ chưa áp dụng cho đến ngày 11 tháng 12 năm 2027 cùng với phần còn lại của Quy định, nhưng việc không thực hiện các thủ tục phù hợp từ tháng 9 năm 2026 vẫn cấu thành vi phạm yêu cầu pháp lý và có thể ảnh hưởng đến kiểm toán, quản trị doanh nghiệp, bảo vệ người tiêu dùng và dữ liệu cá nhân. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Việc báo cáo sẽ là lĩnh vực đầu tiên mà các khoản phạt thực sự được áp dụng và là hành vi không tuân thủ dễ bị phát hiện nhất theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Doanh nghiệp siêu nhỏ (dưới 10 nhân viên, doanh thu dưới 2 triệu euro) và doanh nghiệp nhỏ (dưới 50 người, doanh thu dưới 10 triệu euro) được miễn phạt nếu trễ hạn báo cáo 24 giờ; việc đánh giá mức phạt tài chính đối với doanh nghiệp vừa và nhỏ cũng được thực hiện theo cách tương xứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Các đánh giá sự phù hợp (conformity assessments) sẽ được thực hiện theo cách tương xứng khi áp dụng hình phạt tài chính đối với doanh nghiệp siêu nhỏ, nhỏ và vừa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Các công ty ngoài EU bán sản phẩm có yếu tố số vào thị trường EU phải đối mặt với cùng mức độ rủi ro về hình phạt như các công ty nội khối EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act)
- Khi quyết định mức phạt hành chính trong từng trường hợp cụ thể, phải xem xét quy mô và thị phần của nhà khai thác thực hiện hành vi vi phạm, cùng với tính chất, mức độ nghiêm trọng, thời gian và hậu quả của vi phạm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_53_15.9.2022.html)
- Các quốc gia thành viên EU có trách nhiệm ban hành quy định về hình phạt áp dụng cho các vi phạm của các chủ thể kinh tế đối với CRA, đảm bảo hình phạt hiệu quả, tương xứng và có tính răn đe. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_53_15.9.2022.html)
- Phạt hành chính có thể được áp dụng bổ sung cho bất kỳ biện pháp khắc phục hoặc hạn chế nào khác do cơ quan giám sát thị trường áp dụng đối với cùng một vi phạm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_53_15.9.2022.html)
- Khung hình phạt đối với việc không tuân thủ CRA được quy định tại Điều 64 và sẽ bắt đầu có hiệu lực áp dụng cùng với phần còn lại của Quy định từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Việc không tuân thủ các yêu cầu thiết yếu hoặc nghĩa vụ của nhà sản xuất có thể bị phạt lên tới 15 triệu euro hoặc 2,5% tổng doanh thu hàng năm toàn cầu, tùy theo mức nào cao hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/explained.html)
- Các mức trần phạt thấp hơn được áp dụng cho những vi phạm khác và cho việc cung cấp thông tin sai lệch. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/explained.html)
- Nghĩa vụ báo cáo theo CRA thuộc về nhà sản xuất - thực thể đưa sản phẩm có yếu tố số ra thị trường EU dưới tên hoặc thương hiệu riêng của mình, và quy mô tổ chức không tạo ra ngoại lệ miễn trừ. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Nhà nhập khẩu hoặc nhà phân phối thường không có nghĩa vụ báo cáo độc lập, trừ khi họ bán dưới thương hiệu riêng hoặc sửa đổi đáng kể sản phẩm, khi đó họ thực chất trở thành nhà sản xuất đối với sản phẩm đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Doanh nghiệp nhỏ và siêu nhỏ vẫn nằm trong phạm vi áp dụng đầy đủ của CRA; biện pháp nhượng bộ duy nhất mà NCSC Hà Lan xác nhận là không có hình phạt nếu bỏ lỡ thời hạn 24 giờ nghiêm ngặt đối với nhóm này, nhưng đây là biện pháp giảm nhẹ chứ không phải miễn trừ. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Bản thân CRA không yêu cầu đăng ký trước khi báo cáo; không cần tài khoản hay thông tin đăng nhập để gửi thông báo, đây là lựa chọn thiết kế có chủ đích. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Cơ quan giám sát thị trường có quyền yêu cầu hạn chế, rút hoặc thu hồi sản phẩm vi phạm CRA khỏi thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Ủy ban Châu Âu nhấn mạnh hướng dẫn này nhằm giảm bớt gánh nặng hành chính không cần thiết, đặc biệt là đối với các tổ chức nhỏ hơn, phù hợp với yêu cầu tại Điều 26 của CRA về việc chú ý đặc biệt đến các siêu doanh nghiệp và doanh nghiệp vừa và nhỏ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- Mức phạt tối đa cho việc vi phạm Phụ lục I, Điều 13 hoặc Điều 14 là 15 triệu EUR hoặc 2,5% doanh thu toàn cầu, tùy theo mức nào cao hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Phần mềm mã nguồn mở miễn phí chỉ chịu sự điều chỉnh của CRA khi được cung cấp trong quá trình hoạt động thương mại; việc đóng góp mã hoặc lưu trữ trên kho mã nguồn không đủ để bị áp dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Việc không tuân thủ các nghĩa vụ quy định tại nhiều điều khoản khác (Điều 18-23, 28, 30, 31, 32, 33, 39, 41, 47, 49, 53) bị phạt hành chính lên tới 10.000.000 EUR hoặc 2% tổng doanh thu toàn cầu hàng năm đối với doanh nghiệp, tùy mức nào cao hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_64.html)
- Các nhà sản xuất đạt tiêu chuẩn doanh nghiệp siêu nhỏ hoặc doanh nghiệp nhỏ được miễn áp dụng phạt hành chính đối với việc không đáp ứng thời hạn quy định tại Điều 14(2)(a) hoặc Điều 14(4)(a). — EEC 2.0 ⚠, 2 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_64.html), [2](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Mức phạt hành chính theo Điều 64 được chia thành ba bậc: lên tới 15 triệu EUR hoặc 2,5% doanh thu hàng năm toàn cầu nếu vi phạm yêu cầu Phụ lục I hoặc Điều 13, 14; lên tới 10 triệu EUR hoặc 2% cho hầu hết các nghĩa vụ khác; và lên tới 5 triệu EUR hoặc 1% nếu cung cấp thông tin sai lệch. — EEC 2.0 ⚠, 2 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act), [2](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Các doanh nghiệp siêu nhỏ và nhỏ không bị phạt tiền nếu bỏ lỡ cảnh báo sớm trong vòng 24 giờ. — EEC 2.0 ⚠, 2 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act), [2](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Quy định trao quyền cho các cơ quan chức năng tiến hành giám sát thị trường để đảm bảo sự tuân thủ và thực hiện các hành động khắc phục khi cần thiết. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- Theo Điều 64(10) của CRA, các tổ chức quản lý phần mềm mã nguồn mở (open-source software stewards) không bị áp dụng hình phạt hành chính đối với các vi phạm CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Các sản phẩm phần cứng và phần mềm đang ngày càng bị tấn công mạng thành công, dẫn đến chi phí tội phạm mạng toàn cầu ước tính đạt 5,5 nghìn tỷ euro vào năm 2021. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Đạo luật thực thi CRA của Đức được Quốc hội thông qua ngày 15 tháng 10 năm 2026, giao BSI vai trò thực thi duy nhất và mức phạt lên tới 15 triệu euro. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu)
- Dự án SECURE đã mở đợt kêu gọi thứ hai trị giá 11,5 triệu euro vào ngày 1 tháng 10 năm 2026 nhằm hỗ trợ chi phí tuân thủ CRA cho các doanh nghiệp vừa và nhỏ (SMEs). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu)
- Ủy ban Châu Âu được yêu cầu công bố hướng dẫn hỗ trợ các chủ thể kinh tế áp dụng Quy định, đặc biệt tập trung tạo điều kiện tuân thủ cho các siêu doanh nghiệp và doanh nghiệp vừa và nhỏ (SMEs). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Doanh nghiệp siêu nhỏ và doanh nghiệp nhỏ được miễn tiền phạt do trễ hạn báo cáo, còn những người quản lý phần mềm mã nguồn mở hoàn toàn không chịu phạt hành chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Tỷ lệ phần trăm tính tiền phạt dựa trên tổng doanh thu hàng năm trên toàn thế giới của năm tài chính trước đó, chứ không chỉ tính riêng doanh thu tại EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Quy mô doanh nghiệp (bao gồm doanh nghiệp siêu nhỏ, SME và startup) cùng thị phần là các yếu tố được cơ quan chức năng xem xét để giảm nhẹ khi xác định số tiền phạt thực tế, chứ không phải để miễn trừ. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)

## Nguồn

1. **CRA reporting obligations from 11 September 2026 - Teldat** · <https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [14], [24] — nhóm này tính là một xác nhận, không phải nhiều.
2. **The Cyber Resilience Act Explained: Scope, Classes & Deadlines · cyberresilienceact.eu** · <https://www.cyberresilienceact.eu/explained.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [3], [12] — nhóm này tính là một xác nhận, không phải nhiều.
3. **Ultimate EU Cyber Resilience Act Guide (2026 Edition)** · <https://www.tributech.io/blog/ultimate-cra-guide-download>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [2], [26] — nhóm này tính là một xác nhận, không phải nhiều.
4. **The EU Cyber Resilience Act: Preparing for the New Reporting Obligations for “Products With Digital Elements” | Publications | Kirkland & Ellis LLP** · <https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [12], [19] — nhóm này tính là một xác nhận, không phải nhiều.
5. **Cyber Resilience Act Fines and Penalties: What Non-Compliance Actually Costs** · <https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [25] — nhóm này tính là một xác nhận, không phải nhiều.
6. **CRA Vulnerability Reporting: What to Do by September 2026** · <https://www.tributech.io/blog/cra-vulnerability-reporting-requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
7. **CRA Reporting: 24h, 72h & 14-Day Deadlines (Article 14) · cyberresilienceact.eu** · <https://www.cyberresilienceact.eu/reporting.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
8. **24 hours to report a vulnerability. What does Article 14 of the Cyber Resilience Act mean in practice? - TPA Poland** · <https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
9. **EU Cyber Resilience Act Checklist: Requirements for Software & Digital Product Manufacturers** · <https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
10. **What the EU CRA means for your software supply chain | Cloudsmith** · <https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
11. **Cyber Resilience Act - Reporting obligations | Shaping Europe’s digital future** · <https://digital-strategy.ec.europa.eu/en/policies/cra-reporting>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [27], [29] — nhóm này tính là một xác nhận, không phải nhiều.
12. **Cyber Resilience Act: what applies from 11 September 2026 (Article 14 reporting) and the full CRA timeline | ISMS Copilot** · <https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [2], [4], [19], [27] — nhóm này tính là một xác nhận, không phải nhiều.
13. **Cyber Resilience Act: The 24/72/14 Reporting Rule Explained | Star Insights** · <https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
14. **Cyber Resilience Act Timeline 2024-2027 - New laws - Teldat** · <https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [1], [24] — nhóm này tính là một xác nhận, không phải nhiều.
15. **Cyber Resilience Act Requirements: Compliance Checklist** · <https://www.dataguard.com/cyber-resilience-act/requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
16. **Cyber Resilience Act (CRA): The Complete Compliance Guide** · <https://www.dataguard.com/cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
17. **EU Cyber Resilience Act: CRA Requirements & Compliance 2026 | Cloudsmith** · <https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
18. **European Commission Issues Guidance on the Cyber Resilience Act** · <https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
19. **The Cyber Resilience Act explained: Regulation (EU) 2024/2847 | Brubru** · <https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [4], [12] — nhóm này tính là một xác nhận, không phải nhiều.
20. **Cyber Resilience Act (CRA) | GenCompl.ai** · <https://gencompl.ai/regulations/cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
21. **The Cyber Resilience Act: an overview | Cyberstand** · <https://cyberstand.eu/cyber-resilience-act-overview>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
22. **EU Cyber Resilience Act Reporting Requirements | Meroi Security** · <https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [31] — nhóm này tính là một xác nhận, không phải nhiều.
23. **EU Cyber Resilience Act (CRA): Guide, Full Text & Free Tools · cyberresilienceact.eu** · <https://www.cyberresilienceact.eu>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
24. **EU CRA Vulnerability Management Compliance Checklist | Brinqa** · <https://www.brinqa.com/resources/eu-cra-compliance-checklist>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [1], [14] — nhóm này tính là một xác nhận, không phải nhiều.
25. **CRA Penalties: What Happens If You Are Not Compliant** · <https://www.tributech.io/blog/cra-penalties-non-compliance>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [5] — nhóm này tính là một xác nhận, không phải nhiều.
26. **What does Cyber Resilience Act reporting require? · Proof** · <https://reqproof.com/topics/cyber-resilience-act-reporting>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [3] — nhóm này tính là một xác nhận, không phải nhiều.
27. **Cyber Resilience Act (CRA) | Updates, Compliance, Training** · <https://www.european-cyber-resilience-act.com>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [11], [12], [29] — nhóm này tính là một xác nhận, không phải nhiều.
28. **CRA Timeline: Key Dates and Enforcement Tracker - CVD Portal** · <https://cvdportal.com/cra-tracker>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
29. **EU Cyber Resilience Act Starts 2026 Reporting Countdown** · <https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [11], [27] — nhóm này tính là một xác nhận, không phải nhiều.
30. **The first part of the EU Cyber Resiliency Act comes into effect on September 11th. Are you Ready? | Endor Labs** · <https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
31. **Cyber Resilience Act Compliance: What Is Required, and What Is Already Live** · <https://finitestate.io/blog/eu-cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [22] — nhóm này tính là một xác nhận, không phải nhiều.
32. **Cyber Resilience Act Compliance Guide | Cycode** · <https://cycode.com/blog/cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
33. **Understanding the Cyber Resilience Act for Manufacturers** · <https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
34. **EU Cyber Resilience Act: 2026 Manufacturer Compliance Guide** · <https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
35. **EU Cyber Resilience Act reporting rules take effect, putting vulnerability disclosure and product security in focus - Industrial Cyber** · <https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
36. **Cyber Resilience Act: The Complete Survival Guide for Manufacturers │ CCLAB** · <https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
37. **EU Cyber Resilience Act to Enforce New Reporting Rules** · <https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
38. **How the EU Cyber Resilience Act Impacts Manufacturers | Trend Micro (US)** · <https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
39. **Cyber Resilience Act text, Article 53 (15.9.2022)** · <https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_53_15.9.2022.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [40] — nhóm này tính là một xác nhận, không phải nhiều.
40. **Cyber Resilience Act text, Article 64** · <https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_64.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [39] — nhóm này tính là một xác nhận, không phải nhiều.

## Phụ lục — cách đo độ độc lập của bằng chứng

Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói cùng nội dung bằng lời thường.

Trong danh sách trích dẫn, các nguồn nối bằng `≡` thuộc **cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. Ví dụ `[1≡2≡3][4]` = 4 nguồn nhưng chỉ 2 bằng chứng hữu hiệu.

| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `b865ae37` | 5 | 5.00 | 1.00 | 1.00 | 5 | `cluster_design_effect` |
| 8 | `dcb38bca` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `666270e1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dbff150b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `39449695` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1ea08648` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ad61aa73` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 19 | `dd3d6d72` | 7 | 7.00 | 1.00 | 1.00 | 7 | `cluster_design_effect` |
| 32 | `c7eb79c2` | 10 | 8.05 | 0.80 | 0.78 | 8 | `cluster_design_effect` |
| — | `efe8e140` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 24 | `7d726e09` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 25 | `d549f227` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ebe127f8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2c82eff0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fd218e9e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `96c94165` | 12 | 11.01 | 0.92 | 0.91 | 11 | `cluster_design_effect` |
| — | `4b7237b2` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 11 | `77f9b43a` | 14 | 8.92 | 0.64 | 0.61 | 8 | `cluster_design_effect` |
| 12 | `d6501d18` | 4 | 4.00 | 1.00 | 1.00 | 4 | `cluster_design_effect` |
| 13 | `959865c9` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `0f54775e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a0cdb50d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a4143af4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1f2c1055` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 31 | `c54d2e9e` | 8 | 6.06 | 0.76 | 0.72 | 6 | `cluster_design_effect` |
| 33 | `c2f0953b` | 6 | 5.00 | 0.83 | 0.80 | 5 | `cluster_design_effect` |
| 34 | `0c6584c6` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| 26 | `b9a55a4c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 27 | `bc2d2930` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ab026e10` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7121959a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 2 | `d5765972` | 5 | 5.00 | 1.00 | 1.00 | 5 | `cluster_design_effect` |
| — | `0bc018dd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1e5cc68c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `eaeba0e6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c41c32ba` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `30f87c34` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `12bd7121` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5ff551e2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2c295544` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 20 | `86038727` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `59ecd17f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7dd01c74` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 3 | `ec1b5294` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `165c5e50` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 9 | `4a10391f` | 6 | 6.00 | 1.00 | 1.00 | 6 | `cluster_design_effect` |
| — | `a3346b35` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `92aba1d1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9d633438` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `416bd657` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dda5e1ca` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3a33a170` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e37fa4f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c9097796` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `b12d1444` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5d8af515` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aaa15e96` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 5 | `74a014a9` | 14 | 14.00 | 1.00 | 1.00 | 14 | `cluster_design_effect` |
| — | `1338fc20` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b181be7d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c4de8889` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `7a838261` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f6d891f2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c5785384` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 6 | `a6cf93c4` | 4 | 3.04 | 0.76 | 0.68 | 3 | `cluster_design_effect` |
| — | `dffd26b3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c6487727` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4c93913e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5dee2185` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f09e9da8` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `bfe18394` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `6c40c3ab` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `357b5417` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d2115515` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `77502350` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `688cd4db` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8b373635` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bc482d24` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8f44cff8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7bbf6435` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `44293aa5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6ea0899d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 28 | `cf564147` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5d57ee5a` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `0c2e0822` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `aaeac70f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d6eac6f4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c8d818ad` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `150a61d6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fb95a729` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e0f3b2b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bc8cb133` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2519df71` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ca0f1fa1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 21 | `d9116f93` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `64dbe710` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 22 | `351e1563` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `aaece2e5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `69c319e4` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `e207a7c2` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `12ea9698` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 14 | `55b76f7f` | 4 | 4.00 | 1.00 | 1.00 | 4 | `cluster_design_effect` |
| — | `639c979b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e8b4670e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 23 | `01814eea` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `582a7bda` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5fc2c1aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0d47d045` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9c830c29` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7004323f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 15 | `cacbd449` | 4 | 4.00 | 1.00 | 1.00 | 4 | `cluster_design_effect` |
| — | `1461ef6e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 16 | `d046b9e4` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `0b031102` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `52f377fe` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `a1572b2d` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `2e402a40` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 29 | `4cd536cb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ddef12e2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c4ceca89` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c700423d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fadaa262` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 7 | `4c777be9` | 4 | 3.03 | 0.76 | 0.68 | 3 | `cluster_design_effect` |
| — | `ccadc07f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d2966533` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9a8dc35b` | 2 | 1.04 ⚠ | 0.52 | 0.04 | 1 | `cluster_design_effect` |
| — | `11b88b4f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c59d4723` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `34a9cab8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 17 | `2dec0223` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `9f0d2f7f` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `43326b48` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1a02e066` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e0f9b981` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ba75f10e` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `ea75365c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2c75d9f7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f22d739` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 18 | `ff2bbbb1` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `7f1e90cf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6e320570` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `771ca5e7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `187db106` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5ca656f0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fd85ee7b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e861359f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dac72bb2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1556a3f0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ba7dfca3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bfe5acac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `55370552` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ed8cf716` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7189d3b2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a8241f22` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `8453a9f2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `946b4b60` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `8c880e6c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0625ab28` | 2 | 1.04 ⚠ | 0.52 | 0.04 | 1 | `cluster_design_effect` |
| — | `fa4f1055` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `73015bba` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3b22ab63` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `6e29f3a8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7cefce6e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0e4feece` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e80e3b16` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `10c5cffb` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `6b0ebec7` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `1cdb6117` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1a56aa5d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `33c93f7d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8a0d937a` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `dc70e6c4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2fb9e9cb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `21ca9324` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6b1f56b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `88c7283b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4585dbd6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ef2682b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ac3878dd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9381e2fd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f70b032f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `774597d5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8c94f8fb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1671c85d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `783ce60c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a9be4d72` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c7d5f4ed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a9698069` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `786892e0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `749aef9d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9be7f3ef` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `a7c9b7a7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `52008e3e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0915e532` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8974109d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `745dcd53` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1fc9e91b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c79989f8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7ae3af62` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b3208e78` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `c851cb30` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a297ab21` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `67c4074a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `edd3a597` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `43b35be7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7673ac64` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `bd565aca` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `f5a1a053` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `24d4b8ea` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5d6fdda3` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `06b13f3e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `89fc0474` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `94fea131` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f5319f34` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6b81180a` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `fcd434ef` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8c8407de` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f50922c7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b3d5af6e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d7b7019` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `48f502ad` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `23d28cac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `08117da4` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `eddc96b4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2417cf05` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8a992956` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `259bd74c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f80531aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cd2c8f59` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d8865270` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8c026051` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `63a48997` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6eabbf13` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `58a48adf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6e0706dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9cd06fff` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9a424285` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6e69d3a0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `be8c73b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `79a8b179` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `adf07050` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ce719f37` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7c11bc49` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a9bea789` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `83d8d1de` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `31ddd3f3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a7c02e9b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `303a3e25` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `676671d6` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `7409dc2d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `07fbfad2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a814fb5a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fd499889` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5a63ffce` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `960b6e32` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7cd9548d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `da904763` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ec155def` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b007fd6c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8c7243a0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1d30b273` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6022397a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8a53f64e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6ae043f6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `91516ca0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `59a303c3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a0c42914` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `18bdeefe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `36a05940` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `56b0f298` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b7bf5fb9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3a3a98f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `709366fd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8b3a1c18` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `072795cb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `06a07599` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a5457fe4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e72bd298` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fd24f37a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9d404228` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8f475670` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `48e613bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0cb6ecdd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `605fe7cf` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `129cf8f0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `14be32c6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e57106e9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3f7f66de` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2c57cce0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8f2df333` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `85b3ad55` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `edf655fd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9fc05d75` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `770efe48` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2aa3def2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4df4499a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5998c9f4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `96903410` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2ffc3e2a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `01c782a9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e45b67b2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c2cda329` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d71d1dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `18ab266b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4faaf226` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d4211b5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `50540197` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b16d3786` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `db9a8488` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bab1521c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 35 | `9ad77627` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 36 | `e1dda966` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `00206a3a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6b16a937` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0ed6a213` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81e59713` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d6eb3081` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e9f03bd8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c73493ca` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f89e563b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `443e921a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d04a753b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2279ba07` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |

Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi trừ phần phụ thuộc; `EIR` = EEC/n. Nhận định có `EEC` < 3 bị đánh dấu ⚠ vì thực tế dựa trên chưa tới 3 nguồn độc lập.

### Phân rã cụm phụ thuộc

Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ thuộc trung bình trong cụm.

- Nhận định 1 (`b865ae37`), 5 cụm / 5 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f845ef2d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `714c2f55`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c68e8ca8`
  - 1 bằng chứng, w̄ = 0.00, đại diện `af5f40d0`
  - 1 bằng chứng, w̄ = 0.00, đại diện `baf7da85`
- Nhận định 8 (`dcb38bca`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `25b4d831`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ad736a47`
- Nhận định (không có trong báo cáo) (`666270e1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fddc6ab3`
- Nhận định (không có trong báo cáo) (`dbff150b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8413a43b`
- Nhận định (không có trong báo cáo) (`39449695`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `daefa87a`
- Nhận định (không có trong báo cáo) (`1ea08648`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e236cfd9`
- Nhận định (không có trong báo cáo) (`ad61aa73`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `51ad65ae`
- Nhận định 19 (`dd3d6d72`), 7 cụm / 7 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6418617e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d879b151`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d328188`
  - 1 bằng chứng, w̄ = 0.00, đại diện `11959568`
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc5025d1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `29db2392`
  - 1 bằng chứng, w̄ = 0.00, đại diện `cf8bfa21`
- Nhận định 32 (`c7eb79c2`), 8 cụm / 10 bằng chứng:
  - 3 bằng chứng, w̄ = 0.94, đại diện `34095057` — nối bởi `near_duplicate_same_language`×3
  - 1 bằng chứng, w̄ = 0.00, đại diện `38af693c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5aa7fab3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `77cd37f5`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6685bcb2`
  - 1 bằng chứng, w̄ = 0.00, đại diện `1d0049cb`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0c7189c7`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0e04fa46`
- Nhận định (không có trong báo cáo) (`efe8e140`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fdca7eb2`
- Nhận định 24 (`7d726e09`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b248c97`
- Nhận định 25 (`d549f227`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ce07389e`
- Nhận định (không có trong báo cáo) (`ebe127f8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a4e09b31`
- Nhận định (không có trong báo cáo) (`2c82eff0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b9ac0214`
- Nhận định (không có trong báo cáo) (`fd218e9e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c9e29c65`
- Nhận định (không có trong báo cáo) (`96c94165`), 11 cụm / 12 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fa3360fa`
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a3df3f6`
  - 2 bằng chứng, w̄ = 0.97, đại diện `01e29f99` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `37dcd20c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f46ca408`
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc6fd15e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `44c7fde8`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ee3c5d91`
  - 1 bằng chứng, w̄ = 0.00, đại diện `cdf30e36`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fc59df13`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e97645da`
- Nhận định (không có trong báo cáo) (`4b7237b2`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6fe75ee6`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d6027474`
- Nhận định 11 (`77f9b43a`), 8 cụm / 14 bằng chứng:
  - 6 bằng chứng, w̄ = 0.93, đại diện `34a4402b` — nối bởi `near_duplicate_same_language`×7
  - 1 bằng chứng, w̄ = 0.00, đại diện `5be2bfe7`
  - 1 bằng chứng, w̄ = 0.00, đại diện `522619d9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3daa01cb`
  - 1 bằng chứng, w̄ = 0.00, đại diện `99f1121f`
  - 2 bằng chứng, w̄ = 0.93, đại diện `4a2b11f1` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `73be6f94`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2aa82458`
- Nhận định 12 (`d6501d18`), 4 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `12f93b35`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2f1f2778`
  - 1 bằng chứng, w̄ = 0.00, đại diện `907d8976`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3291c3d6`
- Nhận định 13 (`959865c9`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f039d64e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `17052476`
  - 1 bằng chứng, w̄ = 0.00, đại diện `1dd64b86`
- Nhận định (không có trong báo cáo) (`0f54775e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e3fce69`
- Nhận định (không có trong báo cáo) (`a0cdb50d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2c94d7d9`
- Nhận định (không có trong báo cáo) (`a4143af4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `36272084`
- Nhận định (không có trong báo cáo) (`1f2c1055`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `85dbb5cf`
- Nhận định 31 (`c54d2e9e`), 7 cụm / 8 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05985939`
  - 2 bằng chứng, w̄ = 0.98, đại diện `2592cea8` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `94efc3f1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2ce6940c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `535d51e3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fbc0ac0e`
  - 2 bằng chứng, w̄ = 0.90, đại diện `bf1002e2` — nối bởi `near_duplicate_same_language`
- Nhận định 33 (`c2f0953b`), 6 cụm / 6 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6dc93b0a`
  - 2 bằng chứng, w̄ = 1.00, đại diện `3e15c84c` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `109905b9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e398aafe`
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f8f1577`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6294da85`
- Nhận định 34 (`0c6584c6`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8e72d000`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fec9a860`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c3b276f6`
- Nhận định 26 (`b9a55a4c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `50bf6c8d`
- Nhận định 27 (`bc2d2930`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0d51385c`
- Nhận định (không có trong báo cáo) (`ab026e10`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ca439ca0`
- Nhận định (không có trong báo cáo) (`7121959a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9da95ff0`
- Nhận định 2 (`d5765972`), 5 cụm / 5 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a464ad3b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `753df51f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `efe8d907`
  - 1 bằng chứng, w̄ = 0.00, đại diện `9595f543`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4a302780`
- Nhận định (không có trong báo cáo) (`0bc018dd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff728877`
- Nhận định (không có trong báo cáo) (`1e5cc68c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e29b6d38`
- Nhận định (không có trong báo cáo) (`eaeba0e6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1982d725`
- Nhận định (không có trong báo cáo) (`c41c32ba`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `22117aaa`
- Nhận định (không có trong báo cáo) (`30f87c34`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dcbd1a80`
- Nhận định (không có trong báo cáo) (`12bd7121`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b334f4d2`
- Nhận định (không có trong báo cáo) (`5ff551e2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f2f1b501`
- Nhận định (không có trong báo cáo) (`2c295544`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `500b4031`
- Nhận định 20 (`86038727`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `65f1fb58`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e9dea75`
- Nhận định (không có trong báo cáo) (`59ecd17f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1354327a`
- Nhận định (không có trong báo cáo) (`7dd01c74`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `88215d26` — nối bởi `near_duplicate_same_language`, `republish_or_syndication`, `citation_or_quote`
- Nhận định 3 (`ec1b5294`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4bdd8267`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6325d01f`
- Nhận định (không có trong báo cáo) (`165c5e50`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a5365b90`
- Nhận định 9 (`4a10391f`), 6 cụm / 6 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `648f550c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `39b0171b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d13f4e35`
  - 1 bằng chứng, w̄ = 0.00, đại diện `78cff217`
  - 1 bằng chứng, w̄ = 0.00, đại diện `8398a58f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `b80c42ce`
- Nhận định (không có trong báo cáo) (`a3346b35`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `10441283`
- Nhận định (không có trong báo cáo) (`92aba1d1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `76c18483`
- Nhận định (không có trong báo cáo) (`9d633438`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `883a3967`
- Nhận định (không có trong báo cáo) (`416bd657`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `970b5de8`
- Nhận định (không có trong báo cáo) (`dda5e1ca`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7169eda1`
- Nhận định (không có trong báo cáo) (`3a33a170`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8542765`
- Nhận định (không có trong báo cáo) (`e37fa4f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f6a667f`
- Nhận định (không có trong báo cáo) (`c9097796`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `abcbf8c3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c52372c3`
- Nhận định (không có trong báo cáo) (`b12d1444`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f405d26`
- Nhận định (không có trong báo cáo) (`5d8af515`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6217c86b`
- Nhận định (không có trong báo cáo) (`aaa15e96`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ab35bd73`
- Nhận định 5 (`74a014a9`), 14 cụm / 14 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9feb4d82`
  - 1 bằng chứng, w̄ = 0.00, đại diện `763fcbea`
  - 1 bằng chứng, w̄ = 0.00, đại diện `664c4f55`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f560a7d3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f125157c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff3b26dc`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ac527ca9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `031435f5`
  - 1 bằng chứng, w̄ = 0.00, đại diện `9155ac82`
  - 1 bằng chứng, w̄ = 0.00, đại diện `25e4845a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `868c1d75`
  - 1 bằng chứng, w̄ = 0.00, đại diện `891c3ad1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `039a930a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `834323cb`
- Nhận định (không có trong báo cáo) (`1338fc20`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fba60177`
- Nhận định (không có trong báo cáo) (`b181be7d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `126fe6cf`
- Nhận định (không có trong báo cáo) (`c4de8889`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2d8dde02`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4bb415e6`
- Nhận định (không có trong báo cáo) (`7a838261`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8c6bf33a`
- Nhận định (không có trong báo cáo) (`f6d891f2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fbdb170e`
- Nhận định (không có trong báo cáo) (`c5785384`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aa002943`
- Nhận định 6 (`a6cf93c4`), 3 cụm / 4 bằng chứng:
  - 2 bằng chứng, w̄ = 0.93, đại diện `03fe40c8` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `07c21779`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e459eaa1`
- Nhận định (không có trong báo cáo) (`dffd26b3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `70d937c8`
- Nhận định (không có trong báo cáo) (`c6487727`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `76cf1db0`
- Nhận định (không có trong báo cáo) (`4c93913e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fe8515a1`
- Nhận định (không có trong báo cáo) (`5dee2185`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5497aac6`
- Nhận định (không có trong báo cáo) (`f09e9da8`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1819e2ec`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c9396e40`
- Nhận định (không có trong báo cáo) (`bfe18394`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f4d7dcf`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2c3c0c46`
- Nhận định (không có trong báo cáo) (`6c40c3ab`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `489ce024`
- Nhận định (không có trong báo cáo) (`357b5417`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c7f17087`
- Nhận định (không có trong báo cáo) (`d2115515`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `568ef278`
- Nhận định (không có trong báo cáo) (`77502350`), 1 cụm / 1 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `ad9b31f9` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`688cd4db`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13738ea9`
- Nhận định (không có trong báo cáo) (`8b373635`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `393b49bc`
- Nhận định (không có trong báo cáo) (`bc482d24`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `464239c5`
- Nhận định (không có trong báo cáo) (`8f44cff8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a5d3bae1`
- Nhận định (không có trong báo cáo) (`7bbf6435`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c4aad1df`
- Nhận định (không có trong báo cáo) (`44293aa5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9fc057f5`
- Nhận định (không có trong báo cáo) (`6ea0899d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6417750`
- Nhận định 28 (`cf564147`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bfbab056`
- Nhận định (không có trong báo cáo) (`5d57ee5a`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d3d2da04`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5df2a3db`
- Nhận định (không có trong báo cáo) (`0c2e0822`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bcf16e8b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef9f6705`
- Nhận định (không có trong báo cáo) (`aaeac70f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0693c389`
- Nhận định (không có trong báo cáo) (`d6eac6f4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ecdfed05`
- Nhận định (không có trong báo cáo) (`c8d818ad`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4fda692f`
- Nhận định (không có trong báo cáo) (`150a61d6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a67a8c5a`
- Nhận định (không có trong báo cáo) (`fb95a729`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `29d30dc0`
- Nhận định (không có trong báo cáo) (`e0f3b2b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d3e3f282`
- Nhận định (không có trong báo cáo) (`bc8cb133`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c7a565b3`
- Nhận định (không có trong báo cáo) (`2519df71`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b055d141`
- Nhận định (không có trong báo cáo) (`ca0f1fa1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bbd1da2e`
- Nhận định 21 (`d9116f93`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a8feb8a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4d2d3239`
- Nhận định (không có trong báo cáo) (`64dbe710`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `28e7736e`
- Nhận định 22 (`351e1563`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5db47b67`
  - 1 bằng chứng, w̄ = 0.00, đại diện `8103a05b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a6384d63`
- Nhận định (không có trong báo cáo) (`aaece2e5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `272c9185`
- Nhận định (không có trong báo cáo) (`69c319e4`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c40619b4`
  - 1 bằng chứng, w̄ = 0.00, đại diện `33fbe805`
- Nhận định (không có trong báo cáo) (`e207a7c2`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `35e17b2c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ad4bba7d`
- Nhận định (không có trong báo cáo) (`12ea9698`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `04f01b3a`
- Nhận định 14 (`55b76f7f`), 4 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `932ccb20`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ca879124`
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc9fcfd6`
  - 1 bằng chứng, w̄ = 0.00, đại diện `28239fd6`
- Nhận định (không có trong báo cáo) (`639c979b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `54107ad7`
- Nhận định (không có trong báo cáo) (`e8b4670e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `abd9817b`
- Nhận định 23 (`01814eea`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `adb16b9e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `72e44e02`
- Nhận định (không có trong báo cáo) (`582a7bda`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f34eba3a`
- Nhận định (không có trong báo cáo) (`5fc2c1aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ab8ec827`
- Nhận định (không có trong báo cáo) (`0d47d045`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `08715ea6`
- Nhận định (không có trong báo cáo) (`9c830c29`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `db4311c1`
- Nhận định (không có trong báo cáo) (`7004323f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7567bef6`
- Nhận định 15 (`cacbd449`), 4 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8622eb4d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `00e5cd7e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2a17f57d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f140935a`
- Nhận định (không có trong báo cáo) (`1461ef6e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1b2527a2`
- Nhận định 16 (`d046b9e4`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `47ea3157`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e2fa2610`
- Nhận định (không có trong báo cáo) (`0b031102`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4a03580c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `790d8c50`
- Nhận định (không có trong báo cáo) (`52f377fe`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f87f1f84`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e618fe60`
- Nhận định (không có trong báo cáo) (`a1572b2d`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8c022209`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d89113e3`
- Nhận định (không có trong báo cáo) (`2e402a40`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d6d19d8`
- Nhận định 29 (`4cd536cb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e0ddcc65`
- Nhận định (không có trong báo cáo) (`ddef12e2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `18899b48`
- Nhận định (không có trong báo cáo) (`c4ceca89`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `27387013`
- Nhận định (không có trong báo cáo) (`c700423d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `af29225c`
- Nhận định (không có trong báo cáo) (`fadaa262`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `57dee0c1`
- Nhận định 7 (`4c777be9`), 3 cụm / 4 bằng chứng:
  - 2 bằng chứng, w̄ = 0.95, đại diện `0004eeeb` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ba6d151e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4d1604bf`
- Nhận định (không có trong báo cáo) (`ccadc07f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `962bbc17`
- Nhận định (không có trong báo cáo) (`d2966533`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c1adf86a`
- Nhận định (không có trong báo cáo) (`9a8dc35b`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.93, đại diện `416c07b6` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`11b88b4f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `444fe89c`
- Nhận định (không có trong báo cáo) (`c59d4723`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `afb75215`
- Nhận định (không có trong báo cáo) (`34a9cab8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2851a95a`
- Nhận định 17 (`2dec0223`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `08c156c7`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2c96e3e9`
- Nhận định (không có trong báo cáo) (`9f0d2f7f`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b1b826b4`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f15e107e`
- Nhận định (không có trong báo cáo) (`43326b48`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `36a822ed`
- Nhận định (không có trong báo cáo) (`1a02e066`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2be60533`
- Nhận định (không có trong báo cáo) (`e0f9b981`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c75e6c3e`
- Nhận định (không có trong báo cáo) (`ba75f10e`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `86c1fed9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `837b3477`
- Nhận định (không có trong báo cáo) (`ea75365c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eef10af6`
- Nhận định (không có trong báo cáo) (`2c75d9f7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f5d6901`
- Nhận định (không có trong báo cáo) (`7f22d739`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6ce48831`
- Nhận định 18 (`ff2bbbb1`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a9e7512`
  - 1 bằng chứng, w̄ = 0.00, đại diện `20c3bc53`
- Nhận định (không có trong báo cáo) (`7f1e90cf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `908ff073`
- Nhận định (không có trong báo cáo) (`6e320570`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f22c1977`
- Nhận định (không có trong báo cáo) (`771ca5e7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `21201bb2`
- Nhận định (không có trong báo cáo) (`187db106`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cb25ded3`
- Nhận định (không có trong báo cáo) (`5ca656f0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5a26fa28`
- Nhận định (không có trong báo cáo) (`fd85ee7b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f5548fc`
- Nhận định (không có trong báo cáo) (`e861359f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6c39e90c`
- Nhận định (không có trong báo cáo) (`dac72bb2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `55a04e54`
- Nhận định (không có trong báo cáo) (`1556a3f0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3fb40289`
- Nhận định (không có trong báo cáo) (`ba7dfca3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `98cc27f0`
- Nhận định (không có trong báo cáo) (`bfe5acac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `48247a03`
- Nhận định (không có trong báo cáo) (`55370552`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b95913da`
- Nhận định (không có trong báo cáo) (`ed8cf716`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b0b0d20f`
- Nhận định (không có trong báo cáo) (`7189d3b2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6d78e30c`
- Nhận định (không có trong báo cáo) (`a8241f22`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b6c07955`
  - 1 bằng chứng, w̄ = 0.00, đại diện `b62c1cab`
- Nhận định (không có trong báo cáo) (`8453a9f2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f68df33`
- Nhận định (không có trong báo cáo) (`946b4b60`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `793bcfa4`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5df4a8e9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f656cb6f`
- Nhận định (không có trong báo cáo) (`8c880e6c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a2ff9f83`
- Nhận định (không có trong báo cáo) (`0625ab28`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.92, đại diện `80c9011a` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`fa4f1055`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d0c49328`
- Nhận định (không có trong báo cáo) (`73015bba`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4fda7820`
- Nhận định (không có trong báo cáo) (`3b22ab63`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ebe91e49`
  - 1 bằng chứng, w̄ = 0.00, đại diện `dc98bb27`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f78f503`
- Nhận định (không có trong báo cáo) (`6e29f3a8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f41541d2`
- Nhận định (không có trong báo cáo) (`7cefce6e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `314836d5`
- Nhận định (không có trong báo cáo) (`0e4feece`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `591ee7b7`
- Nhận định (không có trong báo cáo) (`e80e3b16`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d071a54`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2df901d3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `67cfa6d9`
- Nhận định (không có trong báo cáo) (`10c5cffb`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e6274004`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef026535`
- Nhận định (không có trong báo cáo) (`6b0ebec7`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `41070330`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0869e81a`
- Nhận định (không có trong báo cáo) (`1cdb6117`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf875133`
- Nhận định (không có trong báo cáo) (`1a56aa5d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5ecb9647`
- Nhận định (không có trong báo cáo) (`33c93f7d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8ac92d12`
- Nhận định (không có trong báo cáo) (`8a0d937a`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `76dfaec9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fc0c6131`
- Nhận định (không có trong báo cáo) (`dc70e6c4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `76a5fd67`
- Nhận định (không có trong báo cáo) (`2fb9e9cb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `399c954f`
- Nhận định (không có trong báo cáo) (`21ca9324`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `169f3d89`
- Nhận định (không có trong báo cáo) (`6b1f56b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6031df02`
- Nhận định (không có trong báo cáo) (`88c7283b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `252f81d9`
- Nhận định (không có trong báo cáo) (`4585dbd6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05d5ca3e`
- Nhận định (không có trong báo cáo) (`ef2682b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `89a363b9`
- Nhận định (không có trong báo cáo) (`ac3878dd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `14ec9cd4`
- Nhận định (không có trong báo cáo) (`9381e2fd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `739c7bff`
- Nhận định (không có trong báo cáo) (`f70b032f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9088972e`
- Nhận định (không có trong báo cáo) (`774597d5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `abfea74e`
- Nhận định (không có trong báo cáo) (`8c94f8fb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a0348a40`
- Nhận định (không có trong báo cáo) (`1671c85d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc7b5b64`
- Nhận định (không có trong báo cáo) (`783ce60c`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a0cf48e0`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ec165ed5`
- Nhận định (không có trong báo cáo) (`a9be4d72`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e8c4439`
- Nhận định (không có trong báo cáo) (`c7d5f4ed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `755d736a`
- Nhận định (không có trong báo cáo) (`a9698069`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `450ca8dd`
- Nhận định (không có trong báo cáo) (`786892e0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f5f39bce`
- Nhận định (không có trong báo cáo) (`749aef9d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05ac2836`
- Nhận định (không có trong báo cáo) (`9be7f3ef`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f8c996d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d6b99a99`
- Nhận định (không có trong báo cáo) (`a7c9b7a7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b2f7038`
- Nhận định (không có trong báo cáo) (`52008e3e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `61074dc5`
- Nhận định (không có trong báo cáo) (`0915e532`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8596d0a8`
- Nhận định (không có trong báo cáo) (`8974109d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `18805c7a`
- Nhận định (không có trong báo cáo) (`745dcd53`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a2c96593`
- Nhận định (không có trong báo cáo) (`1fc9e91b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `556b5c7f`
- Nhận định (không có trong báo cáo) (`c79989f8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `56923561`
- Nhận định (không có trong báo cáo) (`7ae3af62`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0a62d2d0`
- Nhận định (không có trong báo cáo) (`b3208e78`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `39c2ec86`
  - 1 bằng chứng, w̄ = 0.00, đại diện `63075c1e`
- Nhận định (không có trong báo cáo) (`c851cb30`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bb230e06`
- Nhận định (không có trong báo cáo) (`a297ab21`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `90c0d247`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a494ac96`
- Nhận định (không có trong báo cáo) (`67c4074a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3cfe1482`
- Nhận định (không có trong báo cáo) (`edd3a597`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b06e86e`
- Nhận định (không có trong báo cáo) (`43b35be7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8d8eb8d`
- Nhận định (không có trong báo cáo) (`7673ac64`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `be815569`
  - 1 bằng chứng, w̄ = 0.00, đại diện `aea803b7`
- Nhận định (không có trong báo cáo) (`bd565aca`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f5a97bfe`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2670d9b0`
- Nhận định (không có trong báo cáo) (`f5a1a053`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8d4fb277`
- Nhận định (không có trong báo cáo) (`24d4b8ea`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `55018aa3`
- Nhận định (không có trong báo cáo) (`5d6fdda3`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9cd20b6a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `cdd4295f`
- Nhận định (không có trong báo cáo) (`06b13f3e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c654c856`
- Nhận định (không có trong báo cáo) (`89fc0474`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `293a5333`
- Nhận định (không có trong báo cáo) (`94fea131`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a4bd287`
- Nhận định (không có trong báo cáo) (`f5319f34`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ca91a3b7`
- Nhận định (không có trong báo cáo) (`6b81180a`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e78452e7`
  - 1 bằng chứng, w̄ = 0.00, đại diện `88e252fc`
- Nhận định (không có trong báo cáo) (`fcd434ef`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e661d698`
- Nhận định (không có trong báo cáo) (`8c8407de`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3d67639`
- Nhận định (không có trong báo cáo) (`f50922c7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2c47356a`
- Nhận định (không có trong báo cáo) (`b3d5af6e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c52f6afc`
- Nhận định (không có trong báo cáo) (`6d7b7019`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ada2d7d1`
- Nhận định (không có trong báo cáo) (`48f502ad`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `47ee9b4c`
- Nhận định (không có trong báo cáo) (`23d28cac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fe8128ba`
- Nhận định (không có trong báo cáo) (`08117da4`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7139cbfd`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d82fdf5e`
- Nhận định (không có trong báo cáo) (`eddc96b4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f4e1f62d`
- Nhận định (không có trong báo cáo) (`2417cf05`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0ce42f40`
- Nhận định (không có trong báo cáo) (`8a992956`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d798de9d`
- Nhận định (không có trong báo cáo) (`259bd74c`), 1 cụm / 1 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `74531604` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`f80531aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `99ff5cf7`
- Nhận định (không có trong báo cáo) (`cd2c8f59`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `94b208b9`
- Nhận định (không có trong báo cáo) (`d8865270`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e24e08a8`
- Nhận định (không có trong báo cáo) (`8c026051`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c180efb0`
- Nhận định (không có trong báo cáo) (`63a48997`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b9344f4`
- Nhận định (không có trong báo cáo) (`6eabbf13`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c039a886`
- Nhận định (không có trong báo cáo) (`58a48adf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `507ec8a8`
- Nhận định (không có trong báo cáo) (`6e0706dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fad6fe52`
- Nhận định (không có trong báo cáo) (`9cd06fff`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d959e2c9`
- Nhận định (không có trong báo cáo) (`9a424285`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `087bbcb8`
- Nhận định (không có trong báo cáo) (`6e69d3a0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `963d5abb`
- Nhận định (không có trong báo cáo) (`be8c73b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `62e8df1e`
- Nhận định (không có trong báo cáo) (`79a8b179`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aa13d519`
- Nhận định (không có trong báo cáo) (`adf07050`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `00292148`
- Nhận định (không có trong báo cáo) (`ce719f37`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2456f4bd`
- Nhận định (không có trong báo cáo) (`7c11bc49`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9c84b1c8`
- Nhận định (không có trong báo cáo) (`a9bea789`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `06252a37`
- Nhận định (không có trong báo cáo) (`83d8d1de`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aeea36ba`
- Nhận định (không có trong báo cáo) (`31ddd3f3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e68132c1`
- Nhận định (không có trong báo cáo) (`a7c02e9b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f446f206`
- Nhận định (không có trong báo cáo) (`303a3e25`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9c071518`
- Nhận định (không có trong báo cáo) (`676671d6`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ffda5512`
  - 1 bằng chứng, w̄ = 0.00, đại diện `313105d8`
- Nhận định (không có trong báo cáo) (`7409dc2d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6395008b`
- Nhận định (không có trong báo cáo) (`07fbfad2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `188fe972`
- Nhận định (không có trong báo cáo) (`a814fb5a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ec8810b1`
- Nhận định (không có trong báo cáo) (`fd499889`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9c587947`
- Nhận định (không có trong báo cáo) (`5a63ffce`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3bc0c730`
- Nhận định (không có trong báo cáo) (`960b6e32`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c545c357`
- Nhận định (không có trong báo cáo) (`7cd9548d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cecc0e81`
- Nhận định (không có trong báo cáo) (`da904763`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c7a3ee19`
- Nhận định (không có trong báo cáo) (`ec155def`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ca7c7b22`
- Nhận định (không có trong báo cáo) (`b007fd6c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c332e938`
- Nhận định (không có trong báo cáo) (`8c7243a0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6960ec15`
- Nhận định (không có trong báo cáo) (`1d30b273`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0cbd3736`
- Nhận định (không có trong báo cáo) (`6022397a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a4eb9aa7`
- Nhận định (không có trong báo cáo) (`8a53f64e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a7c799a9`
- Nhận định (không có trong báo cáo) (`6ae043f6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5fffddaa`
- Nhận định (không có trong báo cáo) (`91516ca0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0d09d719`
- Nhận định (không có trong báo cáo) (`59a303c3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dc342466`
- Nhận định (không có trong báo cáo) (`a0c42914`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f5837901`
- Nhận định (không có trong báo cáo) (`18bdeefe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `37ee717f`
- Nhận định (không có trong báo cáo) (`36a05940`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c27121c1`
- Nhận định (không có trong báo cáo) (`56b0f298`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dfa6b9ab`
- Nhận định (không có trong báo cáo) (`b7bf5fb9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `66f0b746`
- Nhận định (không có trong báo cáo) (`3a3a98f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e536dae3`
- Nhận định (không có trong báo cáo) (`709366fd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d9b54272`
- Nhận định (không có trong báo cáo) (`8b3a1c18`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `83e88585`
- Nhận định (không có trong báo cáo) (`072795cb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8d9b3ee2`
- Nhận định (không có trong báo cáo) (`06a07599`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b7eaa83`
- Nhận định (không có trong báo cáo) (`a5457fe4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cd903a71`
- Nhận định (không có trong báo cáo) (`e72bd298`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `60eae6c9`
- Nhận định (không có trong báo cáo) (`fd24f37a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `54920245`
- Nhận định (không có trong báo cáo) (`9d404228`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05ff692d`
- Nhận định (không có trong báo cáo) (`8f475670`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5457a832`
- Nhận định (không có trong báo cáo) (`48e613bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f4942cc`
- Nhận định (không có trong báo cáo) (`0cb6ecdd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5cab5337`
- Nhận định (không có trong báo cáo) (`605fe7cf`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0da53e87`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f66ed620`
- Nhận định (không có trong báo cáo) (`129cf8f0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9bd3982b`
- Nhận định (không có trong báo cáo) (`14be32c6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `774bb1c9`
- Nhận định (không có trong báo cáo) (`e57106e9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ad35f311`
- Nhận định (không có trong báo cáo) (`3f7f66de`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3576eda7`
- Nhận định (không có trong báo cáo) (`2c57cce0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `214b8693`
- Nhận định (không có trong báo cáo) (`8f2df333`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0c00136e`
- Nhận định (không có trong báo cáo) (`85b3ad55`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `47abf095`
- Nhận định (không có trong báo cáo) (`edf655fd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `59c4485d`
- Nhận định (không có trong báo cáo) (`9fc05d75`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8b267df7`
- Nhận định (không có trong báo cáo) (`770efe48`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `479a1531`
- Nhận định (không có trong báo cáo) (`2aa3def2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5508eaad`
- Nhận định (không có trong báo cáo) (`4df4499a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9c71a144`
- Nhận định (không có trong báo cáo) (`5998c9f4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b94c44c7`
- Nhận định (không có trong báo cáo) (`96903410`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `916fe0a8`
- Nhận định (không có trong báo cáo) (`2ffc3e2a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f8b5b52`
- Nhận định (không có trong báo cáo) (`01c782a9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a1cd5142`
- Nhận định (không có trong báo cáo) (`e45b67b2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e54c7391`
- Nhận định (không có trong báo cáo) (`c2cda329`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ae8ed772`
- Nhận định (không có trong báo cáo) (`7d71d1dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f81437e2`
- Nhận định (không có trong báo cáo) (`18ab266b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `439eafc0`
- Nhận định (không có trong báo cáo) (`4faaf226`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fd7e5573`
- Nhận định (không có trong báo cáo) (`7d4211b5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f409c5d`
- Nhận định (không có trong báo cáo) (`50540197`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b9c8728a`
- Nhận định (không có trong báo cáo) (`b16d3786`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ebf3329e`
- Nhận định (không có trong báo cáo) (`db9a8488`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c008dfc3`
- Nhận định (không có trong báo cáo) (`bab1521c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `67d748f4`
- Nhận định 35 (`9ad77627`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `de24b629`
- Nhận định 36 (`e1dda966`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0d4af84a`
- Nhận định (không có trong báo cáo) (`00206a3a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `86724e4a`
- Nhận định (không có trong báo cáo) (`6b16a937`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `86e79d69`
- Nhận định (không có trong báo cáo) (`0ed6a213`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `87c1c720`
- Nhận định (không có trong báo cáo) (`81e59713`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f4d178f`
- Nhận định (không có trong báo cáo) (`d6eb3081`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2ecd011f`
- Nhận định (không có trong báo cáo) (`e9f03bd8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c96240a8`
- Nhận định (không có trong báo cáo) (`c73493ca`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f8cdf93`
- Nhận định (không có trong báo cáo) (`f89e563b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e1d9db6`
- Nhận định (không có trong báo cáo) (`443e921a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7c35521a`
- Nhận định (không có trong báo cáo) (`d04a753b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c0823ceb`
- Nhận định (không có trong báo cáo) (`2279ba07`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6636b6e1`

## Thuật ngữ đã dùng

`bằng chứng`, `năm tài chính`, `an ninh mạng`, `doanh nghiệp`, `nghiêm trọng`, `Có hiệu lực`, `khách hàng`, `thị trường`, `Quyết định`, `hành chính`, `thành phẩm`, `thực hành`, `doanh thu`, `phiên bản`, `phần cứng`, `quy trình`, `nhập khẩu`, `phân phối`, `thiết yếu`, `tài chính`, `hiện hành`, `thiệt hại`, `trình báo`, `đối tượng`, `phê duyệt`, `cập nhật`, `nền tảng`, `phần mềm`, `thiết kế`, `thu thập`, `tác động`, `vận hành`, `danh mục`, `ngắn hạn`, `phục hồi`, `riêng lẻ`, `sản xuất`, `Quy định`, `khai báo`, `nghĩa vụ`, `ngoại lệ`, `thời hạn`, `tài liệu`, `vật liệu`, `bảo mật`, `công cụ`, `tự động`, `độc hại`, `lỗ hổng`, `cơ quan`, `vi phạm`, `khả thi`, `phạm vi`, `thu hồi`, `đòi hỏi`, `rủi ro`, `yếu tố`, `bán lẻ`, `Điều`, `Điểm`

