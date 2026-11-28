# Đạo luật Khả năng chống chịu không gian mạng của EU (Cyber Resilience Act) đặt nghĩa vụ báo cáo lỗ hổng và sự cố từ năm 2026 như thế nào, và doanh nghiệp phần mềm Việt Nam có sản phẩm bán vào EU cần chuẩn bị gì?

*Tạo lúc 2026-11-15 07:20 UTC*

## Tóm tắt

Đạo luật Khả năng chống chịu không gian mạng EU (CRA) áp dụng cho mọi nhà sản xuất, nhập khẩu, phân phối sản phẩm có yếu tố số bán vào thị trường EU bất kể trụ sở ở đâu, dựa trên tiêu chí thị trường chứ không phải địa lý. Nghĩa vụ báo cáo theo Điều 14 (lỗ hổng bị khai thác tích cực và sự cố nghiêm trọng) có hiệu lực sớm từ 11/9/2026 – kể cả với sản phẩm đã có mặt trên thị trường theo Điều 69(3) – trong khi phần lớn các yêu cầu khác (yêu cầu thiết yếu, đánh giá sự phù hợp, dấu CE, SBOM, thời hạn hỗ trợ tối thiểu 5 năm...) chỉ áp dụng đầy đủ từ 11/12/2027; riêng nghĩa vụ báo cáo của nhà quản lý phần mềm mã nguồn mở theo Điều 24(3) cũng bắt đầu từ 11/12/2027. ENISA vận hành Nền tảng Báo cáo Duy nhất từ 11/9/2026 và có helpdesk hỗ trợ, đặc biệt cho doanh nghiệp vừa và nhỏ. Về thời hạn báo cáo cụ thể theo Điều 14, các nguồn chưa thống nhất: có nguồn nêu cảnh báo sớm trong 24 giờ và thông báo chi tiết trong 72 giờ, nguồn khác lại nêu thông báo lỗ hổng trong 72 giờ; tương tự có nguồn nêu báo cáo cuối cùng nộp trong 14 ngày sau khắc phục, nguồn khác nêu mốc 72 giờ cho báo cáo chi tiết/đầy đủ. Đối với sự cố nghiêm trọng, báo cáo cuối cùng nộp trong 1 tháng sau thông báo 72 giờ. Không tuân thủ có thể bị phạt tới 15 triệu euro hoặc 2,5% doanh thu toàn cầu (vi phạm nghiêm trọng), 10 triệu euro/2% (nghĩa vụ khác), hoặc 5 triệu euro/1% (cung cấp thông tin sai lệch), cùng các biện pháp như yêu cầu khắc phục, hạn chế hoặc rút sản phẩm khỏi thị trường. Rủi ro thương mại chính với doanh nghiệp là mất quyền tiếp cận thị trường EU nếu không đáp ứng yêu cầu, đòi hỏi chuẩn bị công cụ cho SBOM, giám sát lỗ hổng, phân loại sự cố và thông báo khách hàng.

## Summary

The EU Cyber Resilience Act (CRA) applies to any manufacturer, importer, or distributor placing digital-element products on the EU market regardless of headquarters location, based on market rather than geographic criteria. The Article 14 reporting obligation (actively exploited vulnerabilities and severe incidents) takes effect early, from 11 September 2026 — covering even products already placed on the market under Article 69(3) — while most other requirements (essential requirements, conformity assessment, CE marking, SBOM, minimum 5-year support period, etc.) apply fully only from 11 December 2027; open-source software stewards' reporting obligation under Article 24(3) also starts on 11 December 2027. ENISA operates the Single Reporting Platform from 11 September 2026 and provides helpdesk support, with particular attention to SMEs. Regarding specific Article 14 reporting deadlines, sources disagree: some state an early warning within 24 hours and a detailed notification within 72 hours, while others cite 72 hours for the vulnerability notification itself; similarly, some sources give 14 days after remediation for the final report, while others cite 72 hours for the detailed/full report. For severe incidents, the final report is due within 1 month after the 72-hour notification. Non-compliance can result in fines up to €15 million or 2.5% of global annual turnover (serious violations), €10 million/2% (other obligations), or €5 million/1% (providing misleading information), alongside measures such as corrective action orders, restrictions, or market withdrawal. The main commercial risk for businesses is loss of EU market access if requirements are not met, requiring preparation of tools for SBOM, vulnerability monitoring, incident classification, and customer notification.

## Độ tin cậy tổng thể

Báo cáo trình bày **33/315 nhận định** thu được — mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có trong log lần chạy.

| Mức xác nhận | Số nhận định |
|---|---|
| Từ 3 nguồn độc lập trở lên | 19 |
| Khoảng 2 nguồn độc lập (dưới 3) | 7 |
| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 0 |
| Chỉ một nguồn | 7 |

Được xác nhận rộng nhất: #14 (≈11.0 nguồn độc lập), #23 (≈9.0 nguồn độc lập), #36 (≈8.4 nguồn độc lập).

"Chỉ một nguồn" không có nghĩa là sai — nghĩa là chưa có nguồn thứ hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp.

## Nhận định và bằng chứng

### Điều 14 CRA: yêu cầu báo cáo sự cố 24/72 giờ

#### 1. Nhận định

Theo Điều 14 của CRA, nhà sản xuất phải gửi cảnh báo sớm trong vòng 24 giờ kể từ khi biết về lỗ hổng bị khai thác hoặc sự cố nghiêm trọng, thông báo chi tiết hơn trong 72 giờ, và báo cáo cuối cùng trong 14 ngày sau khi có biện pháp khắc phục hoặc 1 tháng sau thông báo ban đầu đối với sự cố nghiêm trọng. [7][8][9][10≡13][15][17][18][19]

*EN:* Under Article 14 of the CRA, manufacturers must submit an early warning within 24 hours of becoming aware of an actively exploited vulnerability or severe incident, a fuller notification within 72 hours, and a final report within either 14 days after a corrective measure is available or 1 month after the initial incident notification for severe incidents. [7][8][9][10≡13][15][17][18][19]

Độ tin cậy của nhận định: 9 nguồn, tương đương 8.0 nguồn độc lập.

#### 2. Nhận định

Thời hạn cảnh báo 24 giờ bắt đầu tính từ lúc nhà sản xuất nhận thức được lỗ hổng đang bị khai thác chủ động hoặc sự cố nghiêm trọng; thông báo 72 giờ phải cung cấp thông tin chung và đánh giá ban đầu. [4][7][11][14][20][23][29][30]

*EN:* The 24-hour early warning period starts from the moment the manufacturer becomes aware of an actively exploited vulnerability or severe incident; the 72-hour notification must provide general information and an initial assessment. [4][7][11][14][20][23][29][30]

Độ tin cậy của nhận định: 8 nguồn, tương đương 8.0 nguồn độc lập.

#### 3. Nhận định

Đối với lỗ hổng bị khai thác, báo cáo cuối cùng phải nộp chậm nhất 14 ngày sau khi bản vá hoặc biện pháp khắc phục khác có sẵn; đối với sự cố nghiêm trọng, báo cáo cuối cùng nộp trong 1 tháng sau khi gửi thông báo 72 giờ. [2≡3][4≡23][5][7≡10≡13][11][14][15][30]

*EN:* For actively exploited vulnerabilities, the final report is due no later than 14 days after a patch or other corrective measure becomes available; for severe incidents, the final report is due within 1 month after the 72-hour submission. [2≡3][4≡23][5][7≡10≡13][11][14][15][30]

Độ tin cậy của nhận định: 12 nguồn, tương đương 8.1 nguồn độc lập.

#### 4. Nhận định

Theo Điều 14/2b, trong vòng 72 giờ, nhà sản xuất phải cung cấp thông báo về lỗ hổng bao gồm thông tin chung về sản phẩm bị ảnh hưởng và bản chất của việc khai thác cũng như lỗ hổng. [4≡5≡9][14][29]

*EN:* Under Article 14/2b, within 72 hours, manufacturers must provide a vulnerability notification including general information about the affected product and the nature of the exploit and vulnerability. [4≡5≡9][14][29]

Độ tin cậy của nhận định: 5 nguồn, tương đương 3.3 nguồn độc lập.

#### 5. Nhận định

Báo cáo cuối cùng phải được nộp trong vòng 14 ngày sau khi có bản sửa lỗi hoàn chỉnh hoặc biện pháp khắc phục/giảm thiểu, chứ không chỉ khi phát hành bản vá vĩnh viễn. [16][21][29]

*EN:* The final report must be submitted within 14 days after a full fix or a corrective/mitigating measure becomes available, not only when a permanent patch is issued. [16][21][29]

Độ tin cậy của nhận định: 3 nguồn, tương đương 3.0 nguồn độc lập.

#### 6. Nhận định

Đối với sự cố nghiêm trọng, thông báo sự cố phải được gửi muộn nhất 72 giờ sau khi nhận biết, và báo cáo cuối cùng phải nộp muộn nhất một tháng sau khi đã gửi thông báo sự cố. [4][5][11][18]

*EN:* For severe incidents, the incident notification must be sent no later than 72 hours after becoming aware, and the final report must be submitted no later than one month after the incident notification has been sent. [4][5][11][18]

Độ tin cậy của nhận định: 4 nguồn, tương đương 4.0 nguồn độc lập.

#### 7. Nhận định

Hai nguồn nêu thời hạn khác nhau cho việc thông báo lỗ hổng đang bị khai thác: một nguồn nêu trong vòng 24 giờ kể từ khi biết, nguồn khác nêu trong vòng 72 giờ. [4][24]

*EN:* Two sources state different deadlines for notifying an actively exploited vulnerability: one source states within 24 hours of becoming aware, while another states within 72 hours. [4][24]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 8. Nhận định

Hai nguồn nêu thời hạn khác nhau để nộp báo cáo chi tiết/đầy đủ: một nguồn nêu trong vòng 14 ngày sau khi có biện pháp khắc phục, nguồn khác nêu trong vòng 72 giờ. [4][21]

*EN:* Two sources state different deadlines for submitting a detailed/full report: one source states within 14 days after a corrective or mitigating measure is available, while another states within 72 hours. [4][21]

Độ tin cậy của nhận định: 12 nguồn (câu trên trích 2), tương đương 8.1 nguồn độc lập.

### Lộ trình nghĩa vụ báo cáo lỗ hổng CRA từ 2026 (ENISA)

#### 9. Nhận định

Nghĩa vụ báo cáo theo Điều 14 của CRA là phần đầu tiên có hiệu lực từ ngày 11 tháng 9 năm 2026, sớm hơn nhiều so với thời điểm áp dụng toàn bộ quy định vào tháng 12 năm 2027, và áp dụng ngay cả cho các sản phẩm đã có mặt trên thị trường. [1][2][3][4][5][6]

*EN:* The CRA Article 14 reporting obligations are the first to take effect, from 11 September 2026, well ahead of the full regulation's application in December 2027, and they apply even to products already on the market. [1][2][3][4][5][6]

Độ tin cậy của nhận định: 6 nguồn, tương đương 6.0 nguồn độc lập.

#### 10. Nhận định

Nghĩa vụ báo cáo lỗ hổng bị khai thác chủ động và sự cố bảo mật nghiêm trọng theo Đạo luật Khả năng chống chịu không gian mạng EU bắt đầu có hiệu lực từ ngày 11 tháng 9 năm 2026, trước khi các quy định an ninh sản phẩm chính thức áp dụng vào ngày 11 tháng 12 năm 2027. [7][8]

*EN:* The obligation to report actively exploited vulnerabilities and severe security incidents under the EU Cyber Resilience Act takes effect from 11 September 2026, before the broader product security rules formally apply on 11 December 2027. [7][8]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 11. Nhận định

Từ ngày 11 tháng 9 năm 2026, các nhà sản xuất phải sẵn sàng báo cáo các lỗ hổng đang bị khai thác tích cực theo đúng thời hạn của quy định. [9][10≡13][11][12]

*EN:* As of 11 September 2026, manufacturers must already be prepared to report actively exploited vulnerabilities in line with the regulation's deadlines. [9][10≡13][11][12]

Độ tin cậy của nhận định: 5 nguồn, tương đương 4.0 nguồn độc lập.

#### 12. Nhận định

Theo Điều 71(2) của CRA, những người quản lý phần mềm mã nguồn mở (open-source software stewards) phải tuân thủ nghĩa vụ báo cáo quy định tại Điều 24(3) từ ngày 11 tháng 12 năm 2027. [10]

*EN:* In accordance with Article 71(2) of the CRA, open-source software stewards are subject to the reporting obligations under Article 24(3) from 11 December 2027. [10]

Độ tin cậy của nhận định: 3 nguồn (câu trên trích 1), tương đương 3.0 nguồn độc lập.

#### 13. Nhận định

Nghĩa vụ báo cáo lỗ hổng bị khai thác tích cực và sự cố nghiêm trọng theo Điều 14 của CRA bắt đầu có hiệu lực từ ngày 11 tháng 9 năm 2026, sớm hơn phần lớn các điều khoản khác của quy định vốn áp dụng từ ngày 11 tháng 12 năm 2027, và ENISA đã mở Nền tảng Báo cáo Duy nhất (Single Reporting Platform) vào cùng ngày đó. [12][14][15][16][17][18][19]

*EN:* The Article 14 obligation to report actively exploited vulnerabilities and severe incidents under the CRA takes effect from 11 September 2026, earlier than most other provisions of the regulation which apply from 11 December 2027, and ENISA opened the Single Reporting Platform on that same date. [12][14][15][16][17][18][19]

Độ tin cậy của nhận định: 7 nguồn, tương đương 7.0 nguồn độc lập.

#### 14. Nhận định

Các nguồn ghi nhận rằng nghĩa vụ báo cáo của CRA đã có hiệu lực từ ngày 11 tháng 9 năm 2026, bao gồm cả với những sản phẩm đã được đưa ra thị trường trước đó, trong khi các nghĩa vụ chính (bao gồm dán nhãn CE) sẽ bắt buộc thực thi đầy đủ từ ngày 11 tháng 12 năm 2027; đồng thời các cơ quan đánh giá sự phù hợp (Conformity Assessment Bodies) phải được các Quốc gia Thành viên thông báo trước ngày 11 tháng 6 năm 2026. [6][12][20][21][22][23][24][25][26][27][28]

*EN:* Sources note that the CRA's reporting obligations have applied since 11 September 2026, including for products already placed on the market, while the principal obligations (including CE marking) become fully enforceable from 11 December 2027; in addition, Member States must notify Conformity Assessment Bodies by 11 June 2026. [6][12][20][21][22][23][24][25][26][27][28]

Độ tin cậy của nhận định: 11 nguồn, tương đương 11.0 nguồn độc lập.

### Nghĩa vụ doanh nghiệp phần mềm xuất khẩu theo Đạo luật CRA

#### 15. Nhận định

Theo cơ chế loại trừ quy định tại Điều 69(3), nghĩa vụ báo cáo của Điều 14 được áp dụng ngược lại cho tất cả sản phẩm có yếu tố số thuộc phạm vi của Quy định đã được đưa ra thị trường trước ngày 11 tháng 12 năm 2027, bất kể sản phẩm đó có từng bị sửa đổi hay không. [4][5][14][30]

*EN:* Under the derogation set out in Article 69(3), the Article 14 reporting obligations are carved back in to apply to all products with digital elements within the scope of the Regulation that were placed on the market before 11 December 2027, whether or not they are ever modified. [4][5][14][30]

Độ tin cậy của nhận định: 4 nguồn, tương đương 4.0 nguồn độc lập.

#### 16. Nhận định

Quy định CRA áp dụng cho bất kỳ công ty nào bán sản phẩm, phần mềm hoặc phần cứng có yếu tố kỹ thuật số trên thị trường EU, bất kể trụ sở chính của công ty đặt ở đâu. [29]

*EN:* The regulation applies to any company selling products, software or hardware with digital elements on the EU market, regardless of the company's headquarters location. [29]

Độ tin cậy của nhận định: 3 nguồn (câu trên trích 1), tương đương 3.0 nguồn độc lập.

#### 17. Nhận định

CRA áp dụng cho các nhà sản xuất, nhà nhập khẩu và nhà phân phối ở bất kỳ đâu trên thế giới, với nghĩa vụ báo cáo bắt đầu từ ngày 11 tháng 9 năm 2026 và các yêu cầu đầy đủ có hiệu lực từ ngày 11 tháng 12 năm 2027. [12]

*EN:* CRA applies to manufacturers, importers, and distributors anywhere in the world, with reporting obligations starting September 11, 2026, and full requirements from December 11, 2027. [12]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 18. Nhận định

Vì Đạo luật áp dụng cho các sản phẩm được bán trong thị trường EU bất kể vị trí của nhà sản xuất, các nhà sản xuất thiết bị gốc (OEM) và đối tác của họ từ các quốc gia khác cũng sẽ bị ảnh hưởng. [31]

*EN:* Because the Act applies to products sold within the EU market, regardless of the manufacturer's location, OEMs and their partners from other countries will also be affected. [31]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 19. Nhận định

Một sản phẩm chỉ được phép cung cấp trên thị trường EU nếu đáp ứng các yêu cầu thiết yếu nêu tại Phụ lục I, và sự tuân thủ được chứng minh thông qua đánh giá sự phù hợp, tuyên bố hợp quy của EU và dấu CE. [2][12]

*EN:* In practice, a product may only be made available on the EU market if it meets the essential requirements set out in Annex I; compliance is demonstrated through a conformity assessment, an EU declaration of conformity and the CE marking. [2][12]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 20. Nhận định

CRA áp dụng bất kể nhà sản xuất đặt trụ sở ở đâu; một công ty ngoài EU bán hàng vào Liên minh châu Âu đều thuộc phạm vi điều chỉnh và phải đảm bảo có một chủ thể kinh tế tại EU chịu trách nhiệm về các nghĩa vụ liên quan. [2]

*EN:* The CRA applies regardless of where the manufacturer is established: a company outside the EU that sells into the Union is in scope and must ensure an economic operator in the EU is responsible for the relevant obligations. [2]

Độ tin cậy của nhận định: 3 nguồn (câu trên trích 1), tương đương 3.0 nguồn độc lập.

#### 21. Nhận định

Phạm vi áp dụng của CRA được xác định theo thị trường chứ không theo địa lý: nếu một công ty sản xuất, nhập khẩu hoặc phân phối một sản phẩm kết nối ở bất kỳ đâu trên thế giới và bán vào EU thì gần như chắc chắn thuộc phạm vi điều chỉnh, với cùng nghĩa vụ như một công ty Đức. [21][32]

*EN:* The regulation is scoped by market, not by geography: if a company makes, imports, or distributes a connected product anywhere in the world and sells it into the EU, it almost certainly covers you, carrying the same obligations as a German one. [21][32]

Độ tin cậy của nhận định: 3 nguồn (câu trên trích 2), tương đương 3.0 nguồn độc lập.

#### 22. Nhận định

CRA, có hiệu lực từ ngày 10 tháng 12 năm 2024, nhằm thiết lập một khung pháp lý thống nhất của EU về các yêu cầu an ninh mạng áp dụng cho các sản phẩm có yếu tố số khi các sản phẩm đó được đưa vào thị trường EU và trong suốt vòng đời của chúng. [22]

*EN:* The CRA, which entered into force on December 10, 2024, is intended to establish a uniform EU legal framework for cybersecurity requirements applicable to products with digital elements when those products are placed on the EU market and throughout their life cycle. [22]

Độ tin cậy của nhận định: 3 nguồn (câu trên trích 1), tương đương 3.0 nguồn độc lập.

### Danh mục tuân thủ CRA cho nhà sản xuất phần mềm ngoài EU

#### 23. Nhận định

Phần còn lại của CRA, bao gồm các yêu cầu thiết yếu, đánh giá sự phù hợp, dấu CE và tài liệu kỹ thuật, sẽ áp dụng đầy đủ từ ngày 11 tháng 12 năm 2027. [1][3][8][17][21][23][25][26][32]

*EN:* The rest of the CRA, including essential requirements, conformity assessment, CE marking and technical documentation, applies in full from 11 December 2027. [1][3][8][17][21][23][25][26][32]

Độ tin cậy của nhận định: 9 nguồn, tương đương 9.0 nguồn độc lập.

#### 24. Nhận định

Theo Điều 16 của CRA, ENISA đã thiết lập Nền tảng Báo cáo Đơn lẻ CRA (SRP), hoạt động từ ngày 11 tháng 9 năm 2026, và nhà sản xuất chỉ cần báo cáo một lần duy nhất qua nền tảng này. [10][13]

*EN:* Pursuant to Article 16 of the CRA, ENISA has established the CRA Single Reporting Platform (SRP), operational as of 11 September 2026, and manufacturers report only once through this platform. [10][13]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 25. Nhận định

Thông báo của nhà sản xuất được gửi đến Đội Ứng cứu Sự cố An ninh Máy tính (CSIRT) nơi họ có cơ sở chính, và đồng thời thông tin này cũng được cung cấp cho ENISA, trừ khi có trường hợp đặc biệt ngoại lệ. [13]

*EN:* The notification is addressed to the Computer Security Incident Response Team (CSIRT) where the manufacturer has its main establishment, and the information is made available simultaneously to ENISA, unless particularly exceptional circumstances apply. [13]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 26. Nhận định

Đối với nhà sản xuất không có cơ sở chính tại Liên minh, thứ tự xác định CSIRT tiếp nhận báo cáo dựa trên thông tin sẵn có là: quốc gia thành viên của đại diện được ủy quyền đại diện cho số lượng sản phẩm nhiều nhất, sau đó là quốc gia thành viên của nhà nhập khẩu đưa ra thị trường số lượng sản phẩm nhiều nhất, tiếp theo là quốc gia thành viên của nhà phân phối cung cấp sẵn số lượng sản phẩm nhiều nhất, và cuối cùng là quốc gia thành viên có số lượng người dùng sản phẩm nhiều nhất. [14][30]

*EN:* For a manufacturer without a main establishment in the Union, using the information available to it, the order to determine the receiving CSIRT runs: the Member State of the authorized representative acting for the highest number of its products, then the Member State of the importer placing the highest number of its products on the market, then the Member State of the distributor making the highest number of its products available, then the Member State with the highest number of its product users. [14][30]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 27. Nhận định

Thời gian hỗ trợ sản phẩm phải tối thiểu là 5 năm; nếu thời gian sử dụng dự kiến ngắn hơn thì thời gian hỗ trợ phải khớp với thời gian đó, nhưng nhà sản xuất cần lập tài liệu giải thích lý do tại sao thời gian lại ngắn hơn, theo các tiêu chí tại Điều 13(8), trong đó 5 năm là mức sàn chứ không phải mặc định cho mọi sản phẩm công nghiệp. [20][33]

*EN:* The product's support period must be at least five years; if expected use is shorter, the support period must match it, but the manufacturer must document the reasoning for why it would be shorter, determined according to the criteria in Article 13(8), with five years being a floor rather than a default support period for all industrial products. [20][33]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 28. Nhận định

CRA yêu cầu nhà sản xuất phải xác định và lập tài liệu về các lỗ hổng và thành phần của sản phẩm, bao gồm việc xây dựng Bảng danh mục phần mềm (SBOM) ở định dạng máy đọc được và thông dụng, bao gồm ít nhất các phụ thuộc cấp cao nhất, và lưu giữ trong tài liệu kỹ thuật của mình. [2][8][12][21][32]

*EN:* The CRA requires manufacturers to identify and document the vulnerabilities and components of the product, including by drawing up a software bill of materials (SBOM) in a commonly used, machine-readable format covering at least the top-level dependencies, and keep it in their technical documentation. [2][8][12][21][32]

Độ tin cậy của nhận định: 3 nguồn, tương đương 3.0 nguồn độc lập.

#### 29. Nhận định

SBOM mà nhà sản xuất phải duy trì là một bản kiểm kê có thể đọc được bằng máy, bao gồm ít nhất cấp cao nhất trong sản phẩm, trong đó có các phụ thuộc mã nguồn mở, thư viện của bên thứ ba và các thành phần phần mềm khác. [21]

*EN:* The SBOM manufacturers must maintain is a machine-readable inventory covering at least the top level in a product, including open-source dependencies, third-party libraries, and any other software elements. [21]

Độ tin cậy của nhận định: 3 nguồn (câu trên trích 1), tương đương 3.0 nguồn độc lập.

### Doanh nghiệp CNTT Việt Nam chuẩn bị tuân thủ an ninh mạng EU

#### 30. Nhận định

Rủi ro thương mại lớn nhất đối với doanh nghiệp công nghệ thông tin là mất quyền tiếp cận thị trường, vì các sản phẩm không đáp ứng nghĩa vụ CRA sau ngày áp dụng toàn diện có thể bị hạn chế bán tại EU, và tác động thực tế này lan tới cả các nhà sản xuất ngoài EU khi đưa sản phẩm vào thị trường Liên minh. [7]

*EN:* The biggest commercial risk for information technology enterprises is loss of market access, because products that do not meet CRA obligations after the full application date may face sales restrictions in the EU, with the practical effect reaching non-EU manufacturers that place products on the Union market. [7]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 31. Nhận định

Để chuẩn bị tuân thủ, các nhà sản xuất có thể cần công cụ mới cho SBOM, thông tin tình báo về khai thác lỗ hổng, kiểm kê sản phẩm, công bố lỗ hổng phối hợp, phân loại sự cố, thông báo khách hàng và theo dõi bản vá. [7]

*EN:* To prepare for compliance, manufacturers may need new tooling for SBOMs, exploit intelligence, product inventory, coordinated vulnerability disclosure, incident triage, customer notification, and patch tracking. [7]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 32. Nhận định

Nhà nhập khẩu và nhà phân phối đối mặt với rủi ro khi bán các sản phẩm không tuân thủ hoặc không hành động sau khi biết về các lỗ hổng bảo mật. [7]

*EN:* Importers and distributors face risk when they sell non-compliant products or fail to act after they learn of vulnerabilities. [7]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 33. Nhận định

ENISA vận hành một bàn trợ giúp (helpdesk) đặc biệt chú ý đến các doanh nghiệp vừa và nhỏ (SME), và các CSIRT được chỉ định làm điều phối viên cũng được yêu cầu cung cấp hỗ trợ về các nghĩa vụ theo Điều 14. [14]

*EN:* ENISA operates a helpdesk, with particular attention to SMEs, and the CSIRTs designated as coordinators are required to provide helpdesk support on the Article 14 duties as well. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 34. Nhận định

Thách thức thực tế mà doanh nghiệp gặp phải khi tuân thủ CRA là trong một sự cố an ninh điển hình, các tổ chức thường lo lắng về danh tiếng hơn là tuân thủ, với các câu hỏi như khách hàng sẽ nhìn nhận sự cố như thế nào và làm sao để giảm thiểu thiệt hại tiềm tàng, khiến khía cạnh này trở nên phức tạp hơn. [34]

*EN:* A practical challenge for enterprises complying with the CRA is that during a typical security incident, organizations are more worried about their reputation than compliance, considering how their customers will perceive the whole incident and how to minimize the potential damage, which makes that aspect more complex. [34]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 35. Nhận định

Theo Điều 69(3), nghĩa vụ báo cáo từ ngày 11 tháng 9 năm 2026 áp dụng cho các sản phẩm có yếu tố số thuộc phạm vi điều chỉnh đã được đưa ra thị trường EU trước khi CRA áp dụng đầy đủ, chứ không phải chỉ các sản phẩm được đưa ra thị trường sau thời hạn này — tức là các sản phẩm đã có mặt trên thị trường. [8]

*EN:* Under Article 69(3), the reporting obligations from September 11, 2026 apply to in-scope products with digital elements that were made available on the EU market before the CRA applies in full, not products placed on the market after the deadline — that is, products already out there. [8]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Chế tài xử phạt CRA và tác động đến doanh nghiệp nhỏ

#### 36. Nhận định

Đối với các vi phạm nghiêm trọng CRA liên quan đến các yêu cầu an ninh mạng thiết yếu và nghĩa vụ của nhà sản xuất, bao gồm nghĩa vụ báo cáo theo Điều 14, mức phạt hành chính có thể lên tới 15 triệu euro hoặc 2,5% tổng doanh thu hàng năm trên toàn cầu, tùy theo mức nào cao hơn. [1≡27≡28][2][3][4][7][8][9][15][17][21][35][36][37][38]

*EN:* For serious CRA breaches involving essential cybersecurity requirements and manufacturer obligations, including Article 14 reporting obligations, administrative fines can reach up to 15 million euros or 2.5% of total worldwide annual turnover, whichever is higher. [1≡27≡28][2][3][4][7][8][9][15][17][21][35][36][37][38]

Độ tin cậy của nhận định: 10 nguồn, tương đương 8.4 nguồn độc lập.

#### 37. Nhận định

Theo văn bản CRA Điều 53, việc không tuân thủ các nghĩa vụ khác ngoài các nghĩa vụ nêu trên bị phạt hành chính tới 10.000.000 EUR hoặc, nếu bên vi phạm là doanh nghiệp, tới 2% tổng doanh thu hàng năm trên toàn cầu của năm tài chính trước đó, tùy theo mức nào cao hơn. [4][5][7][8][35][37][38]

*EN:* Under the CRA text Article 53, non-compliance with any other obligations under the Regulation shall be subject to administrative fines of up to 10,000,000 EUR or, if the offender is an undertaking, up to 2% of its total worldwide annual turnover for the preceding financial year, whichever is higher. [4][5][7][8][35][37][38]

Độ tin cậy của nhận định: 10 nguồn (câu trên trích 7), tương đương 8.4 nguồn độc lập.

#### 38. Nhận định

Việc cung cấp thông tin sai lệch, không đầy đủ hoặc gây hiểu lầm cho các tổ chức được thông báo và cơ quan giám sát thị trường khi được yêu cầu bị phạt hành chính tới 5.000.000 EUR hoặc, nếu bên vi phạm là doanh nghiệp, tới 1% tổng doanh thu hàng năm trên toàn cầu của năm tài chính trước đó, tùy theo mức nào cao hơn. [4][7][35][37≡39]

*EN:* Supplying incorrect, incomplete or misleading information to notified bodies and market surveillance authorities in reply to a request shall be subject to administrative fines of up to EUR 5,000,000 or, if the offender is an undertaking, up to 1% of its total worldwide annual turnover for the preceding financial year, whichever is higher. [4][7][35][37≡39]

Độ tin cậy của nhận định: 5 nguồn, tương đương 4.0 nguồn độc lập.

#### 39. Nhận định

Ngoài tiền phạt, cơ quan giám sát thị trường có thể yêu cầu tài liệu kỹ thuật, đánh giá sản phẩm có rủi ro an ninh mạng đáng kể, yêu cầu hành động khắc phục, hạn chế khả năng cung cấp sản phẩm hoặc ra lệnh rút khỏi thị trường, và theo Điều 64(9), tiền phạt có thể được áp dụng thêm chứ không thay thế cho lệnh thu hồi hoặc rút sản phẩm đối với cùng một vi phạm. [5][7][8][19]

*EN:* In addition to fines, market surveillance authorities can request technical documentation, evaluate products that present significant cybersecurity risk, require corrective action, restrict product availability, or order market withdrawal, and under Article 64(9), a fine can be imposed on top of a recall or withdrawal order for the same infringement, not instead of one. [5][7][8][19]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

## Các điểm nguồn không thống nhất

- **thông tin đã cập nhật** — Bên A dự kiến thời hạn báo cáo lỗ hổng là tháng 8/2026, trong khi bên B nêu ngày chính thức/cụ thể là ngày 11/9/2026. _(3 cặp nguồn)_
  - [31] (cũ hơn): With final adoption by the Council expected in November 2024, manufacturers will have a 36-month grace period to comply with the new regulations, except for incident and vulnerability reporting which requires a shorter 21-month window. **This means manufacturers must have systems in place to report these issues by August 2026, with all other CRA requirements coming into effect by November 2027
  - [9] (mới hơn): In practice, this means that **on September 11, 2026**, **manufacturers must already be prepared to report actively exploited vulnerabilities** in line with the regulation’s deadlines
  - [32] (mới hơn): Since **11 September 2026**, a manufacturer that learns one of its products is being attacked through a software flaw has **24 hours** to file an early warning with the authorities. Not 24 hours to fix it. Twenty-four hours to report it. That deadline, set by Article 14 of the EU Cyber Resilience Act, is the first hard obligation product companies face under the new law
  - [4] (mới hơn): The CRA introduces mandatory reporting obligations that apply from **11 September 2026** — the first substantive compliance deadline

- **mốc thời gian khác nhau** — Hai bên nêu thời hạn khác nhau để nộp báo cáo chi tiết/đầy đủ: bên A là trong vòng 14 ngày sau khi có biện pháp khắc phục, còn bên B là trong vòng 72 giờ.
  - [4]: Final report**: within **14 days** after a corrective or mitigating measure is available, including: (i) description of the vulnerability (severity and impact); (ii) information on any malicious actor exploiting the vulnerability (as available); and (iii) details of security updates or corrective measures
  - [21]: **Full Notification (72 Hours):** Within 72 hours, you must provide a detailed report including an initial assessment of the vulnerability's impact and any corrective measures taken.

- **mốc thời gian khác nhau** — Hai bên nêu thời hạn thông báo lỗ hổng đang bị khai thác khác nhau: bên A là trong vòng 24 giờ kể từ khi biết, còn bên B là trong vòng 72 giờ.
  - [24]: Under Article 14, actively exploited vulnerabilities and severe incidents must be notified within 24 hours of the manufacturer becoming aware.
  - [4]: Vulnerability notification**: within **72 hours** of becoming aware of the actively exploited vulnerability, including general information about the product, nature of the exploit and vulnerability, corrective or mitigating measures taken or available to users and any sensitivity concerns

- **mốc thời gian khác nhau** — Hai bên đưa ra mốc thời gian bắt đầu áp dụng nghĩa vụ báo cáo lỗ hổng/sự cố khác nhau (tháng 8/2026 so với ngày 11/9/2026).
  - [31]: With final adoption by the Council expected in November 2024, manufacturers will have a 36-month grace period to comply with the new regulations, except for incident and vulnerability reporting which requires a shorter 21-month window. **This means manufacturers must have systems in place to report these issues by August 2026, with all other CRA requirements coming into effect by November 2027
  - [21]: **September 11, 2026** - Article 14 vulnerability and incident reporting obligations apply. This is the date most engineering teams need to be planning around.

## Nhận định khác chưa đưa vào thân bài

279 nhận định dưới đây có bằng chứng nhưng không được viết thành câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần kiểm thêm, không phải kết luận.

**Lộ trình nghĩa vụ báo cáo lỗ hổng CRA từ 2026 (ENISA)**

- Cập nhật chính thức mới nhất của Ủy ban Châu Âu vào ngày 8 tháng 6 năm 2026 đã xác nhận các thời hạn báo cáo và vai trò của Nền tảng Báo cáo Đơn nhất do ENISA quản lý. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nền tảng báo cáo của ENISA phải đi vào hoạt động trước ngày 11 tháng 9 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Đạo luật CRA chính thức có hiệu lực vào tháng 11 năm 2024, phần lớn yêu cầu áp dụng sau giai đoạn chuyển tiếp 36 tháng, nhưng quy định báo cáo lỗ hổng có hiệu lực sớm hơn, chỉ 21 tháng sau khi có hiệu lực. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements), [2](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- ENISA đã mở Nền tảng Báo cáo Đơn nhất (Single Reporting Platform) vào đúng ngày 11 tháng 9 năm 2026 để tiếp nhận các báo cáo theo Điều 14. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html), [2](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Từ ngày 11 tháng 9 năm 2026, các nhà sản xuất phần mềm, sản phẩm IoT và các sản phẩm có yếu tố số sẽ bắt đầu chịu các nghĩa vụ đầu tiên theo Đạo luật Khả năng chống chịu không gian mạng (CRA). — EEC 2.0 ⚠, 2 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice), [2](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Nghĩa vụ báo cáo của nhà sản xuất theo Điều 14 áp dụng từ ngày 11 tháng 9 năm 2026, bao gồm cả các sản phẩm đã được cung cấp ra thị trường trước khi các yêu cầu chính bắt đầu có hiệu lực. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Các quy định về cơ quan đánh giá sự phù hợp của CRA bắt đầu áp dụng từ ngày 11 tháng 6 năm 2026. — EEC 2.0 ⚠, 2 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e), [2](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Cơ quan An ninh Mạng Liên minh Châu Âu (ENISA) đang xây dựng Nền tảng Báo cáo Đơn nhất (SRP) của CRA để tập trung hóa việc tiếp nhận báo cáo. Doanh nghiệp chỉ cần nộp một lần, nền tảng sẽ chuyển thông báo đến CSIRT nơi doanh nghiệp đặt trụ sở chính và đồng thời gửi cho ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act)
- Từ ngày 11 tháng 9 năm 2026, các lỗ hổng hoặc sự cố phải được báo cáo đồng thời cho CSIRT điều phối và ENISA thông qua nền tảng báo cáo duy nhất. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline), [2](https://www.cyberresilienceact.eu/explained.html)
- Nghĩa vụ báo cáo bắt đầu từ 11/9/2026 đi trước 15 tháng so với việc áp dụng phần cốt lõi của Quy định vào 11/12/2027, bao gồm các yêu cầu an ninh mạng theo thiết kế, tài liệu kỹ thuật, tuyên bố phù hợp EU và dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Nghĩa vụ báo cáo vào tháng 9 năm 2026 áp dụng cho cả các sản phẩm đã có mặt trên thị trường EU, không chỉ riêng các bản phát hành mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Ủy ban Châu Âu đã công bố hướng dẫn triển khai thực tế vào tháng 7 năm 2026, bao gồm phạm vi sản phẩm, sửa đổi đáng kể, thời gian hỗ trợ và báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Kể từ ngày 11 tháng 9 năm 2026, các nhà sản xuất phải báo cáo các lỗ hổng đang bị khai thác tích cực và các sự cố nghiêm trọng theo Đạo luật Khả năng chống chịu không gian mạng của EU (CRA). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Đạo luật CRA đã chính thức có hiệu lực vào ngày 10 tháng 12 năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- Vào ngày 27 tháng 7 năm 2026, Ủy ban Châu Âu đã công bố hướng dẫn thực hành nhằm giúp các nhà sản xuất, nhà phát triển phần mềm và doanh nghiệp áp dụng CRA, bao gồm cả nghĩa vụ báo cáo liên quan. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act), [2](https://www.european-cyber-resilience-act.com)
- Từ ngày 11 tháng 9 năm 2026, Điều 14 của CRA thiết lập quy trình báo cáo ba giai đoạn bắt buộc đối với các lỗ hổng đang bị khai thác tích cực và các sự cố nghiêm trọng. Thông báo phải được gửi tới ENISA và CSIRT quốc gia liên quan thông qua một nền tảng báo cáo duy nhất của EU (SRP). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- ENISA đã triển khai năng lực vận hành ban đầu của nền tảng báo cáo duy nhất vào ngày 11 tháng 9 năm 2026 và nâng cấp lên phiên bản 1.1 vào ngày 12 tháng 10 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Quy định CRA (Regulation (EU) 2024/2847) được công bố ngày 20 tháng 11 năm 2024 và có hiệu lực vào ngày 11 tháng 12 năm 2024. — EEC 2.0 ⚠, 2 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview), [2](https://www.cyberresilienceact.eu)
- Các Quốc gia Thành viên EU phải thông báo về các Tổ chức Đánh giá Sự phù hợp trước ngày 11 tháng 6 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- Nghĩa vụ báo cáo lỗ hổng bị khai thác tích cực được kích hoạt khi nhà sản xuất nhận thức được sự việc từ ngày 11 tháng 9 năm 2026 trở đi, ngay cả khi lỗ hổng đó đã được biết đến trước đó; không yêu cầu báo cáo hồi tố cho các trường hợp đã biết trước mốc này. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- CRA giới thiệu danh mục pháp lý mới là 'người quản lý phần mềm mã nguồn mở' (open-source software stewards), bao gồm các pháp nhân hỗ trợ liên tục cho việc phát triển sản phẩm nhằm mục đích thương mại và đảm bảo khả năng tồn tại của chúng, chịu một chế độ quản lý nhẹ nhàng và phù hợp riêng. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Kể từ ngày 11 tháng 9 năm 2026, nhà sản xuất phát hiện sản phẩm bị tấn công qua lỗ hổng phần mềm phải nộp cảnh báo sớm cho cơ quan chức năng trong vòng 24 giờ theo Điều 14 của Đạo luật CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Các báo cáo nghĩa vụ theo Điều 14 hiện được thực hiện thông qua Nền tảng Báo cáo Đơn nhất (Single Reporting Platform) đang hoạt động của ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nghĩa vụ báo cáo theo Điều 14 và Nền tảng Báo cáo Đơn nhất của ENISA đã chính thức có hiệu lực từ ngày 11 tháng 9 năm 2026, yêu cầu doanh nghiệp phải sẵn sàng quy trình báo cáo 24h/72h và tiêu chí xác định sự cố cần báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nghĩa vụ báo cáo theo Điều 14 của CRA đã có hiệu lực, yêu cầu cảnh báo sớm trong 24 giờ tới ENISA và CSIRT quốc gia khi phát hiện lỗ hổng đang bị khai thác hoặc sự cố nghiêm trọng, thông qua Nền tảng Báo cáo Đơn nhất mới của ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Tính đến thời điểm bài viết, 66% tổ chức hoàn toàn không biết về các yêu cầu sắp tới của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Quy định về cơ quan thông báo (notified bodies) áp dụng từ ngày 11 tháng 6 năm 2026, nghĩa vụ báo cáo theo Điều 14 từ ngày 11 tháng 9 năm 2026, và toàn bộ quy định bao gồm cả dấu CE áp dụng từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Các thông báo theo Điều 14 được gửi đến CSIRT điều phối viên và ENISA; ENISA có thể sử dụng các thông báo nhận được để đề xuất rà soát toàn bộ các danh mục sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Nghĩa vụ báo cáo sự cố và lỗ hổng theo CRA có thời hạn chuyển tiếp ngắn hơn là 21 tháng, yêu cầu nhà sản xuất phải có hệ thống báo cáo sẵn sàng vào tháng 8 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)

**Điều 14 CRA: yêu cầu báo cáo sự cố 24/72 giờ**

- Việc báo cáo tuân theo quy trình phân tầng: cảnh báo sớm trong vòng 24 giờ kể từ khi nhận biết, thông báo đầy đủ trong 72 giờ, và báo cáo cuối cùng trong 14 ngày đối với lỗ hổng hoặc một tháng đối với sự cố nghiêm trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Đồng hồ đếm ngược thời hạn báo cáo bắt đầu chạy từ thời điểm nhà sản xuất nhận biết được việc khai thác lỗ hổng hoặc sự cố nghiêm trọng, và không tạm dừng vì bất kỳ lý do hành chính nào như đăng ký nền tảng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Các báo cáo theo CRA được nộp qua Nền tảng Báo cáo Duy nhất (Single Reporting Platform) của ENISA, hệ thống này gửi thông báo đồng thời đến ENISA và CSIRT quốc gia liên quan, thay thế các kênh báo cáo phân tán. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra), [2](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Nghĩa vụ báo cáo áp dụng cho cả các sản phẩm đã được đưa ra thị trường EU trước ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Theo Điều 14/2c, trong vòng 14 ngày, nhà sản xuất phải nộp báo cáo cuối cùng với đầy đủ chi tiết về sự cố, mức độ nghiêm trọng và các hành động khắc phục. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Thông báo về lỗ hổng hoặc sự cố phải được gửi đồng thời cho CSIRT liên quan và Cơ quan An ninh mạng Liên minh Châu Âu (ENISA). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Ngoài việc báo cáo cơ quan chức năng, CRA yêu cầu nhà sản xuất phải thông báo cho tất cả người dùng sản phẩm bị ảnh hưởng bởi sự cố nghiêm trọng, và khi thích hợp, cả về lỗ hổng đang bị khai thác, kèm theo các biện pháp giảm thiểu rủi ro. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice), [2](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- CRA quy định khung thời gian báo cáo gồm cảnh báo sớm trong 24 giờ, thông báo chi tiết hơn trong 72 giờ và báo cáo cuối cùng trong 14 ngày. — EEC 2.0 ⚠, 2 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements), [2](https://www.dataguard.com/cyber-resilience-act)
- Cảnh báo sớm 24 giờ được nộp qua Nền tảng Báo cáo Đơn lẻ (SRP) của ENISA, chỉ cần nêu rằng sản phẩm có lỗ hổng đang bị khai thác tích cực và các quốc gia thành viên EU nơi sản phẩm được bán. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Trong vòng 72 giờ kể từ khi nhận biết, tổ chức phải nộp thông báo chi tiết hơn về bản chất lỗ hổng, cách thức khai thác và đánh giá tác động ban đầu, đồng thời theo Điều 14(8) phải thông báo cho người dùng bị ảnh hưởng. — EEC 2.0 ⚠, 2 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements), [2](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- CRA thiết lập hai yếu tố kích hoạt chính cho nghĩa vụ báo cáo là lỗ hổng đang bị khai thác tích cực và sự cố nghiêm trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Cả hai tuyến báo cáo (lỗ hổng và sự cố) đều yêu cầu cảnh báo sớm trong vòng 24 giờ và thông báo trong vòng 72 giờ kể từ khi nhận thức được vấn đề. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Điều 14(5) quy định phạm vi sự cố bao gồm các sự cố ảnh hưởng hoặc có thể ảnh hưởng đến việc bảo vệ dữ liệu/chức năng nhạy cảm hoặc quan trọng, hoặc đưa mã độc vào sản phẩm hay hệ thống người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Điều 14(8) yêu cầu nhà sản xuất phải thông báo cho người dùng bị ảnh hưởng, và khi thích hợp là tất cả người dùng, sau khi nhận biết sự cố, bao gồm các biện pháp cần thiết mà họ có thể thực hiện. — EEC 2.0 ⚠, 2 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting), [2](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Điều 14 của Quy định (EU) 2024/2847 bắt đầu có hiệu lực từ ngày 11 tháng 9 năm 2026, yêu cầu cảnh báo sớm trong vòng 24 giờ và thông báo trong vòng 72 giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.noze.it/en/insights/cyber-resilience-act-24-hours-start-today)
- Nhà cung cấp phải gửi cảnh báo ban đầu qua Nền tảng Báo cáo Đơn nhất (SRP) của ENISA trong vòng 24 giờ kể từ khi có dấu hiệu hợp lý về sự cố, và trong vòng 72 giờ (tính gộp cả 24 giờ đầu) phải cung cấp thông báo chi tiết hơn bao gồm mức độ nghiêm trọng, tác động và các bước giảm thiểu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Ngay khi có bản vá, nhà cung cấp có vài tuần để nộp báo cáo an ninh chính thức ghi nhận bản vá đó, và một tháng để nộp báo cáo cuối cùng toàn diện mô tả toàn bộ bức tranh sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Điều 14 quy định các mốc thời gian báo cáo: 24 giờ để cảnh báo sớm, 72 giờ để thông báo đầy đủ, 14 ngày để nộp báo cáo cuối cùng khi đã có bản vá, và 1 tháng đối với báo cáo cuối cùng về sự cố nghiêm trọng. — EEC 2.0 ⚠, 2 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e), [2](https://cycode.com/blog/cyber-resilience-act)
- Nhà sản xuất phải báo cáo các lỗ hổng đang bị khai thác chủ động và sự cố bảo mật nghiêm trọng cho ENISA và CSIRT quốc gia liên quan thông qua Nền tảng Báo cáo Đơn nhất (Single Reporting Platform) của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e)
- Nghĩa vụ báo cáo áp dụng cho các sản phẩm đủ điều kiện đã được cung cấp trên thị trường Liên minh, bao gồm cả những sản phẩm được đưa ra thị trường trước ngày CRA áp dụng toàn diện. — EEC 1.0 ⚠, 1 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e)
- Điều 14 của CRA quy định ba thời hạn báo cáo đối với các lỗ hổng đang bị khai thác tích cực: trong vòng 24 giờ, 72 giờ và 14 ngày. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Cảnh báo sớm về lỗ hổng phải được nộp qua Nền tảng Báo cáo Duy nhất của ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Theo Điều 14, nhà sản xuất phải báo cáo cho Cơ quan An ninh mạng EU (ENISA) và đội ứng cứu sự cố an ninh mạng quốc gia (CSIRT) liên quan khi phát hiện lỗ hổng trong sản phẩm đang bị khai thác tích cực hoặc xảy ra sự cố nghiêm trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- Đối với các sự cố nghiêm trọng ảnh hưởng tiêu cực đến khả năng bảo vệ tính toàn vẹn hoặc bảo mật dữ liệu của sản phẩm, hoặc dẫn đến việc đưa mã độc vào, thời hạn cảnh báo sớm và thông báo vẫn giữ nguyên nhưng báo cáo cuối cùng được kéo dài thành một tháng kể từ khi nộp thông báo sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- Doanh nghiệp cần chuẩn bị Bảng danh mục phần mềm (SBOM) vì với cửa sổ báo cáo cảnh báo sớm 24 giờ, việc có SBOM giúp xác định mức độ ảnh hưởng trong vài phút thay vì vài ngày, quyết định việc tuân thủ thời hạn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act)
- Báo cáo theo CRA và thông báo vi phạm dữ liệu theo Điều 33 GDPR là hai nghĩa vụ khác nhau với các cơ quan tiếp nhận khác nhau, dù cùng một sự kiện có thể kích hoạt cả hai. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Doanh nghiệp cần tổ chức diễn tập quy mô đầy đủ để xác minh rằng thời hạn báo cáo 24 giờ có thể được đáp ứng trong điều kiện thực tế, kể cả ngoài giờ làm việc bình thường. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Mốc thời gian 24 giờ được tính từ lúc doanh nghiệp nhận thức được vấn đề, chứ không phải từ khi hoàn tất phân loại hay xác nhận bản vá, đòi hỏi doanh nghiệp phải có sẵn năng lực kiểm kê thành phần để xác định nhanh lỗ hổng có ảnh hưởng đến sản phẩm hay không. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Lỗ hổng đang bị khai thác chủ động là lỗ hổng có bằng chứng đáng tin cậy rằng kẻ xấu đã khai thác nó trong hệ thống mà không có sự cho phép của chủ sở hữu; các lỗi thông thường và bản vá định kỳ không thuộc phạm vi báo cáo này. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Sự cố nghiêm trọng theo Điều 14 là khi khả năng bảo vệ tính khả dụng, xác thực, toàn vẹn hoặc bảo mật thông tin nhạy cảm của sản phẩm bị xâm phạm, hoặc khi mã độc được đưa vào sản phẩm và có thể thực thi. — EEC 1.0 ⚠, 2 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act), [2](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Điều 14 yêu cầu nhà sản xuất phải báo cáo các lỗ hổng đang bị khai thác tích cực lên Nền tảng Báo cáo Đơn nhất (SRP) của ENISA và các CSIRT quốc gia. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Trong vòng 24 giờ kể từ khi biết về một lỗ hổng đang bị khai thác tích cực hoặc một sự cố nghiêm trọng, doanh nghiệp phải gửi "cảnh báo sớm" tới ENISA. — EEC 2.0 ⚠, 2 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant), [2](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Quy trình báo cáo bắt buộc theo CRA yêu cầu thiết lập chuỗi báo cáo 24 giờ, 72 giờ và báo cáo cuối cùng gửi tới CSIRT quốc gia và ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Đối với sự cố nghiêm trọng, nhà sản xuất phải gửi cảnh báo sớm trong vòng 24 giờ kể từ khi biết về sự cố, bao gồm cả việc liệu sự cố có bị nghi ngờ do hành vi bất hợp pháp hoặc độc hại gây ra hay không. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Cảnh báo sớm trong 24 giờ phải nêu rõ sự kiện đã xảy ra và nếu có, sản phẩm đã được cung cấp tại những Quốc gia Thành viên nào. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Thông báo trong 72 giờ phải nêu tên sản phẩm, bản chất chung của việc khai thác hoặc sự cố, các biện pháp khắc phục/giảm thiểu đã thực hiện, biện pháp người dùng có thể làm, và mức độ nhạy cảm của thông tin theo đánh giá của nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Nhà sản xuất phải báo cáo đồng thời cho CSIRT được chỉ định làm điều phối viên và cho ENISA thông qua nền tảng báo cáo duy nhất; thời điểm tính giờ bắt đầu từ lúc 'biết' sự việc chứ không phải lúc công bố hay xác nhận. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Điều 64 khoản 10(a) đề cập đến các thời hạn báo cáo sự cố tại Điều 14(2)(a) và Điều 14(4)(a), đồng thời miễn trừ phạt hành chính cho doanh nghiệp siêu nhỏ và doanh nghiệp nhỏ nếu vi phạm các thời hạn này. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_64.html)
- Theo Điều 14, các lỗ hổng đang bị khai thác tích cực và các sự cố nghiêm trọng phải được thông báo trong vòng 24 giờ kể từ khi nhà sản xuất biết được sự việc. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Các lỗ hổng bị khai thác tích cực và sự cố nghiêm trọng ảnh hưởng đến an ninh sản phẩm phải được báo cáo cho CSIRT điều phối và ENISA theo các mốc thời gian 24 giờ, 72 giờ và một báo cáo cuối cùng. — EEC 3.0, 3 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act), [2](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties), [3](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)
- Thông báo tiếp theo phải được gửi trong vòng 72 giờ kể từ khi nhận thức được sự việc, cung cấp thông tin chung về sản phẩm, lỗ hổng, sự cố, đánh giá ban đầu và các biện pháp khắc phục. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Thời hạn 24 giờ và 72 giờ là giới hạn tối đa tính từ thời điểm nhận thức được sự kiện liên quan, và khoảng thời gian 72 giờ không bắt đầu tính từ lúc gửi cảnh báo sớm. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Đạo luật CRA yêu cầu nhà sản xuất phải tiết lộ trong vòng 24 giờ bất kỳ lỗ hổng nào đang bị khai thác chủ động có trong sản phẩm của họ. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html), [2](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Người quản lý phần mềm mã nguồn mở phải tuân thủ nghĩa vụ tại Điều 24, bao gồm thiết lập chính sách an ninh mạng, hợp tác với cơ quan giám sát thị trường, và báo cáo các lỗ hổng đang bị khai thác chủ động cũng như các sự cố nghiêm trọng ảnh hưởng đến an ninh sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Quy trình báo cáo 24 giờ và 72 giờ là yêu cầu bắt buộc đối với người dùng đã đăng ký trên nền tảng kể từ ngày 11 tháng 9 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Báo cáo gửi cho CSIRT và ENISA mang tính bảo mật, không công khai; tuy nhiên Điều 14(8) yêu cầu riêng việc thông báo cho người dùng bằng định dạng có cấu trúc, máy có thể đọc được, trong đó khách hàng có quan hệ trực tiếp phải được thông báo trực tiếp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Đồng hồ đếm ngược thời hạn báo cáo theo Điều 14 bắt đầu chạy từ lúc nhà sản xuất nhận thức được vấn đề, chứ không phải khi họ hoàn tất việc điều tra. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Mọi báo cáo lỗ hổng và sự cố theo CRA đều phải được thực hiện thông qua Nền tảng Báo cáo Đơn nhất (Single Reporting Platform) của ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- ENISA đã công bố bản FAQ cập nhật về Nền tảng Báo cáo Đơn nhất của CRA, trong đó cung cấp thông tin về các thủ tục báo cáo theo Điều 14 của CRA và các trường dữ liệu cần điền khi báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Việc tuân thủ các yêu cầu quản lý lỗ hổng bảo mật của CRA đòi hỏi nhà sản xuất phải căn chỉnh vòng đời bảo mật sản phẩm theo Điều 13 và Điều 14 của đạo luật này. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brinqa.com/resources/eu-cra-compliance-checklist)
- Từ ngày 11 tháng 9 năm 2026, các nhà sản xuất sản phẩm có yếu tố số bán vào thị trường EU phải báo cáo các lỗ hổng bị khai thác chủ động và sự cố nghiêm trọng cho ENISA và CSIRT quốc gia liên quan theo lộ trình cảnh báo sớm 24 giờ, thông báo 72 giờ và báo cáo cuối cùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Nhà sản xuất nộp cảnh báo sớm, thông báo 72 giờ và báo cáo cuối cùng qua Nền tảng Báo cáo Duy nhất (Single Reporting Platform), và một lần nộp sẽ đồng thời đến CSIRT điều phối và ENISA theo Điều 14(7). — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Yêu cầu cảnh báo sớm trong 24 giờ đòi hỏi khả năng phát hiện nhanh chóng việc khai thác tích cực và các sự cố nghiêm trọng, nghĩa là cần có giám sát liên tục và quản lý lỗ hổng trước khi quy định có hiệu lực. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)

**Nghĩa vụ doanh nghiệp phần mềm xuất khẩu theo Đạo luật CRA**

- Nghĩa vụ báo cáo áp dụng cho nhà sản xuất các sản phẩm có yếu tố số, bao gồm cả phần cứng và phần mềm có khả năng kết nối hoặc xử lý dữ liệu, từ bộ định tuyến mạng đến ứng dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Vì nghĩa vụ này bao trùm cả các sản phẩm đã có mặt trên thị trường EU, mọi sản phẩm có yếu tố số đang được hỗ trợ đều phải nằm trong quy trình giám sát và báo cáo, chứ không chỉ các dòng sản phẩm mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Phạm vi điều chỉnh của CRA bao trùm nhà sản xuất, đại diện được ủy quyền, nhà nhập khẩu, nhà phân phối và một số người quản lý phần mềm mã nguồn mở. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Các sản phẩm thuộc phạm vi bao gồm camera kết nối, đồng hồ thông minh, bộ định tuyến, ứng dụng, chương trình máy tính, đồ chơi kết nối, phần mềm công nghiệp, hệ thống nhúng và các giải pháp xử lý dữ liệu từ xa nếu sản phẩm phụ thuộc vào chúng để thực hiện chức năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nghĩa vụ báo cáo lỗ hổng theo CRA áp dụng cho các nhà sản xuất sản phẩm có yếu tố số (digital elements). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Yêu cầu báo cáo không chỉ giới hạn ở sản phẩm mới mà còn áp dụng cho các sản phẩm đã được đưa ra thị trường trước ngày CRA có hiệu lực áp dụng, miễn là sản phẩm vẫn đang được sử dụng và hỗ trợ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Đạo luật Khả năng chống chịu không gian mạng (CRA) nhằm đảm bảo tất cả các sản phẩm số được an toàn trước các mối đe dọa mạng, yêu cầu thiết bị và phần mềm phải được thiết kế, cập nhật và duy trì để bảo vệ người dùng. — EEC 1.0 ⚠, 2 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting), [2](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Một sản phẩm bán ra năm 2025 có thể không cần dán nhãn CE theo CRA, nhưng nếu lỗ hổng của nó bị khai thác tích cực và nhà sản xuất biết điều đó từ ngày 11 tháng 9 năm 2026 trở đi thì vẫn phải báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Các quản trị viên phần mềm mã nguồn mở cũng có nghĩa vụ báo cáo riêng trong phạm vi họ tham gia vào các sản phẩm có yếu tố số. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Nghĩa vụ mới áp dụng cho các nhà sản xuất sản phẩm có yếu tố số, bao gồm nhà sản xuất phần mềm, ngoại trừ phần mềm mã nguồn mở phi thương mại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Nghĩa vụ báo cáo chỉ áp dụng cho các lỗ hổng đang bị khai thác tích cực, yêu cầu bằng chứng đáng tin cậy rằng kẻ tấn công đã khai thác mà không có sự cho phép của chủ sở hữu hệ thống; CVE được công bố nhưng chưa bị khai thác thực tế không kích hoạt quy tắc 24 giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Người quản lý phần mềm mã nguồn mở có nghĩa vụ riêng theo Điều 24(3) từ ngày 11 tháng 12 năm 2027, liên quan đến các lỗ hổng bị khai thác trong phạm vi phát triển và sự cố nghiêm trọng ảnh hưởng đến hệ thống họ cung cấp cho việc phát triển đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Nghĩa vụ báo cáo đối với phần mềm mã nguồn mở không đặt mọi người đóng góp mã nguồn mở vào lịch trình báo cáo của nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Bất kỳ tổ chức nào phân phối sản phẩm có kết nối mạng tại EU đều chịu sự điều chỉnh của CRA, bao gồm cả phần cứng và phần mềm; doanh nghiệp không cần đặt trụ sở vật lý tại EU vẫn phải tuân thủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Các nhà sản xuất ngoài EU có thể chỉ định một đại diện được ủy quyền tại EU theo Điều 18, tuy nhiên việc này là tùy chọn vì nhà nhập khẩu vẫn phải chịu trách nhiệm xác minh tại EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Nhà sản xuất phải chịu trách nhiệm thực hiện đầy đủ các yêu cầu bảo mật nêu trong Phụ lục I của CRA đối với sản phẩm có yếu tố số bán vào EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Một nhóm phát triển phần mềm đặt tại Austin, Sydney hay Thượng Hải mà cung cấp sản phẩm được khách hàng EU sử dụng đều được coi là nhà sản xuất theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- Đạo luật CRA áp dụng cho các chủ thể kinh tế đưa sản phẩm có yếu tố số ra thị trường EU trong quá trình hoạt động thương mại, bao gồm cả phần mềm có kết nối dữ liệu trực tiếp hoặc gián tiếp tới thiết bị hay mạng lưới. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Nhà sản xuất chịu các nghĩa vụ chính, bao gồm nghĩa vụ báo cáo theo Điều 14; nhà nhập khẩu hoặc phân phối đặt sản phẩm trên thị trường dưới tên/nhãn hiệu riêng hoặc sửa đổi đáng kể sản phẩm sẽ bị coi là nhà sản xuất và phải gánh các nghĩa vụ này. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline), [2](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Các giải pháp xử lý dữ liệu từ xa cần thiết để sản phẩm thực hiện chức năng cũng được coi là một phần của sản phẩm đó và thuộc phạm vi điều chỉnh của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/explained.html)
- CRA đặt ra các yêu cầu an ninh mạng bắt buộc đối với nhà sản xuất sản phẩm phần cứng và phần mềm có yếu tố số, bao trùm toàn bộ chuỗi giá trị từ lập kế hoạch, thiết kế, phát triển đến bảo trì. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Một số sản phẩm được coi là đặc biệt quan trọng đối với an ninh mạng có thể cần được đánh giá bởi bên thứ ba (tổ chức được chỉ định) trước khi đưa ra thị trường EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Bất kỳ doanh nghiệp nào vận chuyển sản phẩm vào EU từ mọi nơi trên thế giới đều chịu sự điều chỉnh của CRA ngay khi sản phẩm tiếp cận thị trường, và phải chỉ định người đại diện được ủy quyền theo Điều 18. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Phạm vi của CRA được xác định theo chức năng, bao gồm phần cứng chứa phần mềm hoặc firmware, phần mềm độc lập, và các thành phần phần mềm/phần cứng bán riêng lẻ; phần mềm không bao giờ kết nối mạng vẫn nằm trong phạm vi. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Nhà sản xuất gánh trách nhiệm chính trong việc thiết kế sản phẩm, tuyên bố sự phù hợp và xử lý lỗ hổng trong suốt thời gian hỗ trợ; nhà nhập khẩu và phân phối có nghĩa vụ xác minh nhãn mác và tài liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Nếu sản phẩm có khả năng trao đổi thông tin kỹ thuật số, dù trực tiếp hay gián tiếp, thì cần mặc định coi sản phẩm đó thuộc phạm vi điều chỉnh của CRA cho đến khi chứng minh được điều ngược lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Hướng dẫn của Ủy ban Châu Âu làm rõ cách xử lý các nghĩa vụ báo cáo, quản lý lỗ hổng bảo mật và đánh giá rủi ro an ninh mạng theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- CRA có thể áp dụng bất kể nhà sản xuất được thành lập ở đâu, mang lại phạm vi tiếp cận toàn cầu tiềm năng cho quy định này. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Nhà sản xuất phải thông báo cho người dùng bị ảnh hưởng và, nếu thích hợp, tất cả người dùng. Nếu họ không làm điều này kịp thời, CSIRT liên quan có thể cung cấp thông tin đó trực tiếp cho người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Sản phẩm đáp ứng Quy định sẽ mang dấu CE; sản phẩm không đáp ứng có thể bị thu hồi hoặc rút khỏi thị trường và nhà sản xuất có thể bị phạt. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Phần mềm mã nguồn mở miễn phí chỉ chịu sự điều chỉnh của CRA khi được cung cấp trong khuôn khổ một hoạt động thương mại. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Nhà nhập khẩu hoặc nhà phân phối sẽ bị coi là nhà sản xuất và phải tuân thủ Điều 13 và Điều 14 nếu họ đưa sản phẩm có yếu tố số ra thị trường dưới tên hoặc nhãn hiệu của mình, hoặc thực hiện sửa đổi đáng kể đối với sản phẩm đã có trên thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Phạm vi áp dụng của CRA bao gồm các sản phẩm có yếu tố số được cung cấp trên thị trường mà mục đích sử dụng dự kiến hoặc có thể dự đoán hợp lý bao gồm kết nối dữ liệu logic hoặc vật lý trực tiếp hay gián tiếp với thiết bị hoặc mạng lưới; Ủy ban Châu Âu liệt kê ứng dụng di động trong danh sách sản phẩm thuộc phạm vi mặc định. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- CRA áp dụng cho tất cả các sản phẩm có yếu tố số, bao gồm cả phần cứng và phần mềm được thiết kế để kết nối trực tiếp hoặc gián tiếp với các thiết bị hoặc mạng khác. — EEC 2.0 ⚠, 2 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview), [2](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Nhà sản xuất bắt buộc phải thiết lập và duy trì các quy trình xử lý lỗ hổng bảo mật trong suốt vòng đời sản phẩm, bao gồm cung cấp bản cập nhật bảo mật và thông báo cho người dùng về các lỗ hổng cùng biện pháp khắc phục. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- Nhà nhập khẩu và nhà phân phối phải xác minh rằng sản phẩm tuân thủ CRA trước khi đưa ra thị trường EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- Bất kỳ nhà sản xuất nào hiện đang bán sản phẩm vào EU hoặc muốn thâm nhập thị trường này đều cần xem xét kỹ Đạo luật để xác định mình có bị ảnh hưởng hay không, vì có một số trường hợp được miễn trừ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html)
- CRA áp dụng cho cả nhà sản xuất phần cứng và phần mềm bán sản phẩm tại EU, buộc họ phải tăng cường kiểm soát bảo mật trong suốt chu kỳ phát triển nếu không sẽ đối mặt với chế tài hoặc tiền phạt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html)
- Đạo luật CRA chỉ áp dụng đối với phần mềm mã nguồn mở miễn phí được đưa ra thị trường, tức là được cung cấp để phân phối hoặc sử dụng trong quá trình hoạt động thương mại. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Việc cung cấp các sản phẩm có yếu tố số đủ điều kiện là phần mềm mã nguồn mở miễn phí mà không được nhà sản xuất kiếm tiền từ đó thì không bị coi là hoạt động thương mại theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- CRA không áp dụng cho các nhà phát triển đóng góp mã nguồn vào phần mềm mã nguồn mở miễn phí mà họ không chịu trách nhiệm. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Khi nhà sản xuất đưa ra thị trường một sản phẩm có yếu tố số là phần mềm mã nguồn mở miễn phí, sản phẩm đó phải tuân thủ các nghĩa vụ dành cho nhà sản xuất theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Đạo luật Khả năng chống chịu không gian mạng (Cyber Resilience Act) là đề xuất quy định về các yêu cầu an ninh mạng đối với sản phẩm có yếu tố số, nhằm tăng cường quy tắc an ninh mạng để đảm bảo các sản phẩm phần cứng và phần mềm an toàn hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Khung pháp lý hiện tại của EU chưa giải quyết vấn đề an ninh mạng của phần mềm không nhúng (non-embedded software), dù các cuộc tấn công ngày càng nhắm vào lỗ hổng trong những sản phẩm này gây ra chi phí lớn cho xã hội và kinh tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Một mục tiêu chính của Đạo luật là tạo điều kiện phát triển sản phẩm an toàn bằng cách đảm bảo phần cứng và phần mềm được đưa ra thị trường với ít lỗ hổng hơn, đồng thời buộc nhà sản xuất phải coi trọng bảo mật trong suốt vòng đời sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Ngay cả các sản phẩm không được phân loại (mặc định) cũng phải đáp ứng các yêu cầu an ninh mạng thiết yếu giống nhau và thường yêu cầu dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Nếu doanh nghiệp nhập khẩu một sản phẩm và đổi thương hiệu hoặc sửa đổi chức năng bảo mật của nó, họ sẽ phải chịu toàn bộ trách nhiệm của nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Nhà sản xuất ngoài EU không có cơ sở tại EU thường sẽ cần một nhà nhập khẩu có trụ sở tại EU và trong nhiều trường hợp cần một đại diện được ủy quyền để chịu trách nhiệm tuân thủ như lưu trữ tài liệu kỹ thuật cho cơ quan chức năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nghĩa vụ báo cáo theo Điều 14 áp dụng cho tất cả các sản phẩm thuộc phạm vi đã được đưa ra thị trường trước ngày 11 tháng 12 năm 2027, do đó lỗ hổng đang bị khai thác tích cực trên sản phẩm cũ nhưng vẫn được hỗ trợ cũng phải được báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Các nhà phát triển phần mềm phải tuân thủ nghĩa vụ về phát triển an toàn, xử lý lỗ hổng phối hợp và cung cấp danh mục thành phần phần mềm (SBOM). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu)
- Nhà sản xuất phải thực hiện đánh giá rủi ro an ninh mạng bao trùm toàn bộ sản phẩm có yếu tố số, bao gồm cả xử lý dữ liệu từ xa nếu thuộc phạm vi và các chức năng hỗ trợ đi kèm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Đồng hồ đếm ngược 24 giờ chỉ bắt đầu khi nhà sản xuất, sau đánh giá ban đầu, có thể giả định với mức độ chắc chắn hợp lý rằng lỗ hổng đang bị khai thác chủ động; việc xác minh nghi ngờ được phép thực hiện trước khi đồng hồ chạy, nhưng không được kéo dài vì các mốc thời gian cần được ghi nhận lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Kết quả quét lỗ hổng, CVE đã công bố nhưng chưa bị khai thác trong sản phẩm, tiết lộ có phối hợp hay kết quả kiểm thử xâm nhập nội bộ không kích hoạt thời hạn 24 giờ, và Điều 14 không buộc doanh nghiệp phải chủ động săn tìm việc khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Báo cáo từ nhà nghiên cứu phát hiện mã độc được cấy vào hoặc đường ống xây dựng bị xâm phạm được coi là sự cố nghiêm trọng theo Điều 14(5)(b) và phải báo cáo mà không cần chứng minh đã có khai thác thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Thời hạn 24 giờ và 72 giờ được tính theo giờ dương lịch, bao gồm cả cuối tuần và ngày lễ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Từ ngày 11 tháng 9 năm 2026, các sản phẩm đã được giao hàng từ nhiều năm trước sẽ chịu rủi ro phạt cao nhất theo CRA do nghĩa vụ báo cáo áp dụng cho toàn bộ đội sản phẩm cũ. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Nghĩa vụ báo cáo áp dụng cho cả các sản phẩm đã có mặt trên thị trường EU trước đó, không chỉ giới hạn ở sản phẩm mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Các công ty ngoài EU vẫn thuộc phạm vi điều chỉnh của CRA nếu họ bán hoặc phân phối sản phẩm có yếu tố số tại thị trường EU, khiến việc tuân thủ CRA là điều kiện tiên quyết để tiếp cận thị trường này. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- CRA bắt buộc tất cả các sản phẩm có yếu tố kỹ thuật số, bao gồm cả xử lý dữ liệu từ xa, được đưa vào thị trường châu Âu phải tuân thủ quy định này. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- CRA điều chỉnh các 'sản phẩm có yếu tố kỹ thuật số' (PDE), bao gồm nhiều loại phần cứng và phần mềm, nhưng loại trừ thiết bị y tế, ô tô và các loại sản phẩm khác đã có quy tắc an toàn riêng. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Đạo luật CRA áp đặt các yêu cầu bảo mật bắt buộc đối với các sản phẩm phần mềm và phần cứng có yếu tố số được bán tại Liên minh Châu Âu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brinqa.com/resources/eu-cra-compliance-checklist)
- Ngoài nghĩa vụ báo cáo Điều 14, mọi nghĩa vụ khác của CRA, bao gồm Điều 13, chỉ áp dụng từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Nghĩa vụ báo cáo áp dụng cho cả các sản phẩm đã có mặt trên thị trường EU, do đó các nhà sản xuất không thể trì hoãn đến năm 2027 mà phải chuẩn bị ngay cho danh mục sản phẩm hiện tại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)
- Để chuẩn bị cho nghĩa vụ báo cáo, doanh nghiệp cần ưu tiên khả năng phát hiện và báo cáo bằng cách giám sát sản phẩm trên thực địa, chuẩn bị sẵn runbook, xác định CSIRT phụ trách và đăng ký trên nền tảng báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)

**Danh mục tuân thủ CRA cho nhà sản xuất phần mềm ngoài EU**

- Để chuẩn bị tuân thủ, nhà sản xuất nên chuẩn bị sẵn mẫu báo cáo, xác định người có thẩm quyền phê duyệt trong vài giờ, nhận diện CSIRT phụ trách và thiết lập hệ thống giám sát ngay từ bây giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Việc đáp ứng thời hạn 24 giờ đòi hỏi nhà sản xuất phải thực hiện giám sát sản phẩm liên tục, thu thập thông tin tình báo mối đe dọa và quản lý lỗ hổng, chứ không chỉ đơn thuần có mẫu báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- Trước thời hạn 11 tháng 9 năm 2026, nhà sản xuất cần lập danh sách tất cả sản phẩm có yếu tố số được bán hoặc chào bán tại EU, xác định pháp nhân chịu trách nhiệm, lập bản đồ thời gian hỗ trợ và xác nhận sản phẩm nào phụ thuộc vào xử lý dữ liệu từ xa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Đội ngũ an ninh cần xây dựng hoặc cập nhật chính sách công bố lỗ hổng, quy trình tạo hóa đơn vật liệu phần mềm (SBOM), giám sát khai thác, quy trình phát hành bản vá và mẫu thông báo khách hàng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Đội ngũ pháp lý cần xem xét nghĩa vụ của nhà nhập khẩu, nhà phân phối và các thành phần mã nguồn mở trước khi kế hoạch phát hành sản phẩm tiến tới thời hạn năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nhà sản xuất cần thiết lập quy trình tiếp nhận lỗ hổng, quy tắc phân loại mức độ nghiêm trọng của sự cố, định tuyến cảnh báo 24 giờ, quy trình đánh giá 72 giờ, theo dõi bản vá và lưu trữ hồ sơ cho báo cáo cuối cùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown)
- Nhà sản xuất phải gửi thông báo lỗ hổng qua nền tảng báo cáo duy nhất của EU, sử dụng điểm thông báo điện tử của CSIRT được chỉ định làm điều phối viên tại Quốc gia Thành viên chính nơi họ đặt trụ sở. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Để tuân thủ CRA, nhà sản xuất cần xây dựng quy trình phân loại lỗ hổng rõ ràng, khả năng ứng phó sự cố đáp ứng thời hạn 24h/72h/14d, tích hợp với cơ sở dữ liệu lỗ hổng như KEV và EUVD, đồng thời chuẩn bị sẵn kênh liên lạc với CSIRT, cơ quan chức năng và người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Thông báo được gửi tới CSIRT nơi nhà sản xuất có cơ sở chính, và trừ trường hợp đặc biệt ngoại lệ, thông tin sẽ được cung cấp đồng thời cho ENISA. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- CSIRT nhận thông báo ban đầu sẽ chia sẻ ngay lập tức thông báo đó với tất cả các CSIRT khác trên lãnh thổ mà sản phẩm có yếu tố số đã được cung cấp. — EEC 1.0 ⚠, 2 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting), [2](https://www.european-cyber-resilience-act.com)
- Trong các trường hợp ngoại lệ và dựa trên cơ sở liên quan đến an ninh mạng có căn cứ, CSIRT có thể quyết định trì hoãn việc phổ biến thông báo cho các CSIRT khác; Ủy ban đã thông qua một đạo luật ủy quyền vào ngày 11 tháng 12 năm 2025 để quy định chi tiết điều kiện áp dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- Báo cáo được gửi đến ENISA và CSIRT được chỉ định làm điều phối viên thông qua một điểm truy cập duy nhất là Nền tảng Báo cáo Đơn nhất, thay vì nộp riêng cho từng cơ quan quốc gia. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Việc chuẩn bị sẵn sàng cho nghĩa vụ báo cáo không phải là dự án một lần mà là nhiệm vụ liên tục bắt đầu từ tháng 9 năm 2026; doanh nghiệp cần xây dựng quy trình phát hiện và báo cáo nội bộ ngay từ bây giờ dù công cụ chưa hoàn thiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Để tuân thủ thời hạn 24 giờ và 72 giờ, nhà sản xuất cần thiết lập cơ chế tiếp nhận báo cáo lỗ hổng, quy trình xác minh và đánh giá tác động, chuẩn bị bản vá bảo mật hoặc biện pháp giảm thiểu tạm thời, cũng như quy trình báo cáo CSIRT/ENISA và truyền thông với người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Các nhà sản xuất phần mềm, phần cứng máy tính, sản phẩm IoT và các sản phẩm có yếu tố số khác không nên chờ đến năm 2027 mà cần đánh giá ngay xem tổ chức đã có các quy trình cần thiết để nhận, đánh giá báo cáo, thông báo cho cơ quan có thẩm quyền và giao tiếp hiệu quả với người dùng hay chưa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Việc sử dụng thành phần bên thứ ba hoặc mã nguồn mở không làm giảm trách nhiệm báo cáo; nếu lỗ hổng bị khai thác đến từ thành phần tích hợp, nhà sản xuất vẫn phải báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Các phụ thuộc phần mềm hết vòng đời (end-of-life dependencies) trở thành rủi ro pháp lý đối với SaaS và khách hàng phần mềm, vì nếu không ai duy trì thành phần đó nữa thì không thể tạo ra bản vá mà báo cáo cuối cùng 14 ngày yêu cầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Các yêu cầu báo cáo này tạo ra nghĩa vụ đáng kể đối với việc quản lý SBOM (Danh sách vật liệu phần mềm) và quản lý nhà cung cấp. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Điểm số mức độ nghiêm trọng từ máy quét hoặc bằng chứng khái niệm thiện chí không tự nó xác lập rằng lỗ hổng đang bị khai thác chủ động; Điều 3(42) yêu cầu bằng chứng đáng tin cậy về việc khai thác ác ý trong hệ thống mà không có sự cho phép của chủ sở hữu. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Các mốc thời hạn 24 giờ và 72 giờ đều được tính từ thời điểm nhận biết sự việc, và hai thời hạn này không cộng dồn vào nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://reqproof.com/topics/cyber-resilience-act-reporting)
- Từ ngày 11 tháng 12 năm 2027, nhà sản xuất không còn được phép đưa sản phẩm ra thị trường EU một cách hợp pháp nếu thiếu nhãn CE và sự phù hợp với CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e)
- Phụ lục I (Annex I) của CRA quy định các yêu cầu an ninh mạng thiết yếu, bao trùm cả các thuộc tính bảo mật của sản phẩm có yếu tố số và quy trình xử lý lỗ hổng của nhà sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e)
- Điều 30 của CRA quy định về việc gắn dấu CE cho sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Nhà sản xuất phần mềm phải lập Danh mục Vật liệu Phần mềm (SBOM), lưu trữ trong tài liệu kỹ thuật theo Phụ lục VII ít nhất 10 năm hoặc bằng thời gian hỗ trợ sản phẩm, tùy khoảng thời gian nào dài hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements)
- Nhà sản xuất phải công bố công khai các lỗ hổng đã được khắc phục sau khi bản cập nhật bảo mật khả dụng, bao gồm mô tả, thông tin nhận dạng sản phẩm bị ảnh hưởng, tác động, mức độ nghiêm trọng và hướng dẫn khắc phục rõ ràng. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements), [2](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Nhà sản xuất phải thiết lập và thực thi chính sách tiết lộ lỗ hổng phối hợp (CVD), cung cấp địa chỉ liên hệ để nhận báo cáo lỗ hổng và cơ chế chia sẻ thông tin. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.dataguard.com/cyber-resilience-act/requirements), [2](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nhà sản xuất phải xác định và lập tài liệu tất cả các thành phần trong một SBOM có thể đọc bằng máy, bao gồm ít nhất các phụ thuộc cấp cao nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- SBOM không cần phải công bố công khai nhưng phải có sẵn cho các cơ quan giám sát thị trường khi được yêu cầu và phải được sử dụng tích cực trong việc xử lý lỗ hổng. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- CRA yêu cầu nhà sản xuất phải ghi nhận lỗ hổng một cách có hệ thống khi biết đến chúng, áp dụng kiểm thử bảo mật hiệu quả và thường xuyên, đồng thời cung cấp sản phẩm không có lỗ hổng có thể bị khai thác đã biết. — EEC 2.0 ⚠, 2 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith), [2](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Từ ngày 11 tháng 12 năm 2027, sản phẩm có yếu tố số cần có dấu CE để tiếp cận thị trường EU, chứng tỏ nhà sản xuất đã đánh giá sản phẩm theo các yêu cầu thiết yếu của CRA, lập tài liệu kỹ thuật và ký Tuyên bố Phù hợp EU. — EEC 2.0 ⚠, 2 nguồn: [1](https://www.dataguard.com/cyber-resilience-act), [2](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)
- Để chuẩn bị tuân thủ nghĩa vụ báo cáo, doanh nghiệp cần đăng ký trên Nền tảng Báo cáo Đơn nhất (SRP) ngay từ bây giờ, chỉ định người phụ trách và người dự phòng do thời hạn 24 giờ không cho phép đường leo thang mơ hồ, đồng thời lập bản đồ tương tác giữa thông báo CRA với nghĩa vụ NIS2 và GDPR. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.dataguard.com/cyber-resilience-act)
- Các yêu cầu thiết yếu về an ninh mạng, đánh giá sự phù hợp, dấu CE và khung xử phạt theo Điều 64 sẽ bắt đầu áp dụng từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Việc báo cáo lỗ hổng trong 24 giờ đòi hỏi doanh nghiệp phải có sẵn năng lực phát hiện, xác định phiên bản bị ảnh hưởng và phân loại mức độ nghiêm trọng trước khi hết hạn 72 giờ — những năng lực vốn thuộc Phụ lục I Phần II và chỉ bắt buộc về mặt pháp lý vào năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Nền tảng Báo cáo Duy nhất (SRP) của ENISA tại địa chỉ portal.cra-srp.enisa.europa.eu đã đi vào hoạt động từ ngày 11 tháng 9 năm 2026 để tiếp nhận các thông báo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Thông báo trên nền tảng SRP phải được thực hiện bởi Đại diện được Chỉ định (AR) sử dụng tài khoản EU Login cá nhân có bật xác thực đa yếu tố, chứ không phải nhà sản xuất đăng nhập dưới tư cách công ty. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Nhà sản xuất phải lập hồ sơ kỹ thuật theo Phụ lục VII và lưu giữ trong mười năm sau khi sản phẩm được đưa ra thị trường, thực hiện đánh giá sự phù hợp, lập tuyên bố phù hợp EU và gắn dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/explained.html)
- Việc tham gia của bên thứ ba phụ thuộc vào danh mục sản phẩm và quy trình đánh giá sự phù hợp áp dụng; do đó chứng nhận không phải lúc nào cũng bắt buộc. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Để chuẩn bị tuân thủ, doanh nghiệp cần kiểm toán toàn diện để xác định tất cả sản phẩm kết nối, đánh giá sản phẩm nào thuộc phạm vi CRA, và cung cấp cơ sở pháp lý bằng văn bản cho mọi trường hợp loại trừ. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Nhà cung cấp quan trọng phải được kiểm toán và các thỏa thuận thương mại phải được cập nhật để phù hợp với nghĩa vụ minh bạch của CRA, tránh khoảng trống hợp đồng trở thành rủi ro pháp lý khi xảy ra sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Thực hiện lộ trình chuẩn bị này đòi hỏi sự kết hợp giữa năng lực pháp lý và kỹ thuật mà các tổ chức quy mô vừa hiếm khi duy trì nội bộ, tạo ra rào cản nguồn lực đáng kể. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Sản phẩm phải đáp ứng các yêu cầu thiết yếu tại Phụ lục I Phần I như không có lỗ hổng có thể khai thác đã biết khi phát hành, cấu hình an toàn mặc định, bề mặt tấn công tối thiểu, bảo vệ dữ liệu và cơ chế cập nhật bảo mật an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Hầu hết các nhóm xây dựng quy trình tiết lộ và xử lý lỗ hổng dựa trên tiêu chuẩn ISO/IEC 29147 và ISO/IEC 30111 vì chúng khớp với ngôn ngữ của Phụ lục I Phần II. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Mặc dù yêu cầu chính thức về SBOM thuộc giai đoạn 2027, việc sẵn sàng SBOM là cần thiết cho hạn chót năm 2026 để có thể báo cáo nhanh chóng khi có lỗ hổng bị khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Nhà sản xuất cần tích hợp việc tạo SBOM vào quy trình xây dựng (build pipeline) sao cho mỗi bản phát hành tự động tạo ra một SBOM cập nhật và chính xác, hỗ trợ các định dạng chuẩn như SPDX hoặc CycloneDX. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- CRA yêu cầu nhà sản xuất duy trì gói tài liệu kỹ thuật chi tiết bao gồm thiết kế, đánh giá rủi ro bảo mật, SBOM, kết quả kiểm thử và lịch sử bản vá, lưu giữ trong 10 năm và cung cấp cho cơ quan giám sát thị trường khi được yêu cầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- CRA phân loại sản phẩm thành bốn nhóm; phần lớn sản phẩm mặc định có thể tự đánh giá, trong khi sản phẩm Quan trọng Nhóm II và sản phẩm Quan trọng luôn cần đánh giá bởi bên thứ ba. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/ultimate-cra-guide-download)
- Hướng dẫn giải thích những sản phẩm nào thuộc phạm vi điều chỉnh của CRA, bao gồm một số giải pháp xử lý dữ liệu từ xa và phần mềm mã nguồn mở miễn phí. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- Khái niệm "sửa đổi đáng kể" theo Điều 3(30) của CRA có thể ảnh hưởng đến việc một sản phẩm có phải đánh giá lại sự tuân thủ hay không. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- CRA áp đặt nhiều nghĩa vụ lên nhà sản xuất, nhà nhập khẩu và nhà phân phối, bao gồm yêu cầu bảo mật ngay từ thiết kế, quản lý lỗ hổng liên tục, tài liệu kỹ thuật, đánh giá sự phù hợp và dán nhãn CE, cũng như báo cáo sự cố và lỗ hổng bắt buộc. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Nếu không có cơ sở chính nào tại EU, nhà sản xuất cần nộp thông báo dựa trên các yếu tố khác như vị trí của đại diện được ủy quyền, nhà nhập khẩu, nhà phân phối hoặc cơ sở người dùng lớn nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act)
- Nhà sản xuất phải thực hiện đánh giá rủi ro an ninh mạng có tài liệu hóa, thẩm định các thành phần của bên thứ ba, duy trì thời hạn hỗ trợ ít nhất 5 năm và lập danh mục vật liệu phần mềm (SBOM). — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Sản phẩm khi đưa ra thị trường phải không có lỗ hổng có thể khai thác đã biết, bảo mật theo mặc định, cập nhật bảo mật tự động theo mặc định (có tùy chọn tắt), kiểm soát truy cập, tối thiểu hóa dữ liệu và ghi nhật ký. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Các yêu cầu thiết yếu về bảo mật theo thiết kế và mặc định, quy trình xử lý lỗ hổng có tài liệu, đánh giá sự phù hợp và dấu CE sẽ bắt đầu áp dụng từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Đối với sản phẩm thuộc lớp mặc định (Default), lộ trình tuân thủ là Module A - kiểm soát nội bộ (tự đánh giá), bất kể có sử dụng tiêu chuẩn hài hòa hay không. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Nhà sản xuất phải đảm bảo tuân thủ các yêu cầu an ninh mạng và duy trì tài liệu kỹ thuật theo quy định của CRA. — EEC 2.0 ⚠, 2 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview), [2](https://www.cyberresilienceact.eu)
- Quy định trao quyền cho các cơ quan chức năng tiến hành giám sát thị trường để đảm bảo việc tuân thủ và thực hiện các hành động khắc phục khi cần thiết. — EEC 1.0 ⚠, 1 nguồn: [1](https://cyberstand.eu/cyber-resilience-act-overview)
- ENISA cảnh báo rằng thông báo gửi sai CSIRT có thể bị vô hiệu hóa và phải gửi lại, do đó doanh nghiệp cần ghi nhận đánh giá định tuyến trước khi xảy ra sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Người đại diện được chỉ định trên nền tảng SRP sử dụng tài khoản EU Login cá nhân có xác thực đa yếu tố (MFA), và một nhà sản xuất có thể có một Đại diện Chính và tối đa 20 Đại diện Phụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements)
- Để tuân thủ CRA, nhà sản xuất phải tuyên bố sản phẩm phù hợp với Đạo luật, cung cấp tài liệu kỹ thuật, gắn dấu hợp chuẩn và lập bản tuyên bố hợp chuẩn EU bằng văn bản. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html)
- CRA yêu cầu các nhà sản xuất tích hợp bảo mật vào toàn bộ vòng đời phát triển sản phẩm (security-by-design) để đảm bảo sản phẩm an toàn nhất có thể trước khi đưa ra thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html)
- Đạo luật đặt ra mục tiêu cụ thể là đảm bảo các nhà sản xuất cải thiện bảo mật cho sản phẩm có yếu tố số ngay từ giai đoạn thiết kế, phát triển và trong suốt toàn bộ vòng đời sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Đạo luật hướng tới việc đảm bảo một khung an ninh mạng nhất quán, tạo thuận lợi cho việc tuân thủ đối với các nhà sản xuất phần cứng và phần mềm. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act)
- Để tuân thủ CRA, doanh nghiệp cần thiết lập kênh hoạt động 24/7 nhằm đảm bảo đáp ứng được yêu cầu cảnh báo sớm sự cố trong vòng 24 giờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Nhà sản xuất ngoài EU bắt buộc phải chỉ định một đại diện ủy quyền tại EU để xử lý các yêu cầu từ cơ quan chức năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Kỳ vọng cơ bản của CRA là sản phẩm phải được hỗ trợ cập nhật bảo mật tối thiểu trong 5 năm, và doanh nghiệp cần xác định rõ khoảng thời gian này. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Doanh nghiệp phải thực hiện thẩm định đối với tất cả các thành phần của bên thứ ba; nếu tích hợp và sửa đổi đáng kể một thành phần, họ sẽ trở thành nhà sản xuất theo quy định pháp luật. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Sản phẩm không được phép đưa ra thị trường khi còn tồn tại các lỗ hổng đã biết có thể bị khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Các bản cập nhật bảo mật nên được thiết lập tự động theo mặc định ở những nơi khả thi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- CRA bổ sung an ninh mạng vào chế độ dán nhãn CE, khiến sản phẩm không tuân thủ an ninh mạng sẽ không được phép bán hợp pháp trên thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nhà sản xuất phải khắc phục lỗ hổng không chậm trễ bằng cách cung cấp bản cập nhật bảo mật, tự động phân phối nếu khả thi về mặt kỹ thuật với tùy chọn từ chối rõ ràng, đồng thời công khai thông tin về các lỗ hổng đã sửa kèm hướng dẫn khắc phục khi có bản cập nhật. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Nhà nhập khẩu và phân phối có nghĩa vụ thẩm định, xác minh dấu CE và lưu giữ hồ sơ đối với các sản phẩm thuộc phạm vi CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu)
- Điều 13(2) yêu cầu nhà sản xuất phải tính đến kết quả đánh giá rủi ro an ninh mạng trong các giai đoạn lập kế hoạch, thiết kế, phát triển, sản xuất, phân phối và bảo trì sản phẩm nhằm giảm thiểu rủi ro và ngăn ngừa sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Nhà sản xuất có thể thực hiện một đánh giá rủi ro duy nhất đáp ứng nhu cầu của nhiều luật khác nhau, nhưng phải chứng minh được sự tuân thủ đối với từng luật riêng lẻ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Theo đoạn 218 của hướng dẫn, nghĩa vụ báo cáo chỉ áp dụng nếu lỗ hổng trong thành phần bên thứ ba thực sự bị khai thác trong sản phẩm của doanh nghiệp; nếu không thể khai thác trong sản phẩm đó thì nghĩa vụ theo Điều 14 không phát sinh, dù CVE đó đang bị khai thác ở sản phẩm khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Việc bỏ lỡ thời hạn báo cáo theo Điều 14 nằm ở bậc phạt cao nhất, lên tới 15 triệu euro hoặc 2,5% doanh thu hàng năm trên toàn thế giới, tùy theo mức nào cao hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Nhà sản xuất phần mềm phải thiết kế và duy trì sản phẩm theo yêu cầu CRA, thực hiện đánh giá sự phù hợp, lưu giữ tài liệu kỹ thuật, cung cấp bản cập nhật bảo mật và xử lý lỗ hổng sau khi đưa ra thị trường. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Nhà nhập khẩu và nhà phân phối phải xác minh rằng sản phẩm đã tuân thủ, có tài liệu kỹ thuật đầy đủ và được gắn dấu CE trước khi lưu hành tại EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Doanh nghiệp cần quản lý bên thứ ba bằng các điều khoản rõ ràng về nghĩa vụ SBOM, tiết lộ lỗ hổng có phối hợp và quy trình báo cáo sự cố để duy trì tuân thủ toàn diện theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)
- Chuỗi cung ứng phần mềm đã đạt mức độ phức tạp khiến việc giám sát thủ công không còn khả thi cho an ninh hay tuân thủ pháp lý, do đó các phương pháp tiếp cận dựa trên giấy tờ để thẩm định trở nên phi thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://openssf.org/public-policy/eu-cyber-resilience-act)
- Để đáp ứng các yêu cầu quản lý lỗ hổng của CRA, doanh nghiệp cần thực hiện các phương pháp tốt nhất bao gồm phát triển an toàn ngay từ thiết kế, tạo SBOM, lập hồ sơ rủi ro và theo dõi việc khắc phục. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brinqa.com/resources/eu-cra-compliance-checklist)
- Nếu không tuân thủ CRA, nhà sản xuất, nhà nhập khẩu và nhà phân phối có thể đối mặt với hình phạt, lệnh cấm tiếp cận thị trường hoặc bị trì hoãn trong việc cấp dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.brinqa.com/resources/eu-cra-compliance-checklist)
- Khi CRA áp dụng đầy đủ, các nhà sản xuất phải hoàn thành đánh giá sự phù hợp trước khi đưa sản phẩm ra thị trường, bao gồm tuân thủ các yêu cầu an ninh mạng thiết yếu ở Phụ lục I, chính sách tiết lộ lỗ hổng phối hợp, đánh giá sự phù hợp theo Điều 32 và gắn dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- ENISA đã công bố Hướng dẫn Kỹ thuật về Danh mục Vật tư Phần mềm (SBOM), mô tả mô hình dữ liệu SBOM, vòng đời tích hợp CI/CD và các khuyến nghị bảo mật dành cho nhà sản xuất phần mềm. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- ENISA đã mở tham vấn công khai về dự thảo Hướng dẫn Kỹ thuật liên quan đến tệp security.txt, chính sách tiết lộ lỗ hổng phối hợp (CVD) và cố vấn bảo mật, cung cấp các mẫu liên kết với yêu cầu xử lý lỗ hổng ở Phụ lục I Phần II và nghĩa vụ báo cáo Điều 14. — EEC 1.0 ⚠, 1 nguồn: [1](https://cvdportal.com/cra-tracker)
- Từ ngày 11 tháng 12 năm 2027, sản phẩm cần hoàn thành đánh giá sự phù hợp, có dấu CE, tuyên bố sự phù hợp của EU và tài liệu kỹ thuật theo Phụ lục VII; thiếu dấu CE hoặc tài liệu không đầy đủ sẽ bị coi là không tuân thủ chính thức theo Điều 58. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Song song với việc chuẩn bị báo cáo, các nhà sản xuất cần hướng tới các yêu cầu an ninh mạng thiết yếu áp dụng đầy đủ vào tháng 12 năm 2027 bằng cách thiết kế bảo mật vào sản phẩm, chuẩn bị tài liệu kỹ thuật và lên kế hoạch đánh giá sự phù hợp cùng dấu CE theo các tiêu chuẩn hài hòa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates)
- Nhà sản xuất phải liên tục đánh giá và giảm thiểu rủi ro liên quan đến sản phẩm có thành phần số (PDE) trong suốt vòng đời sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Sau khi đưa ra thị trường, nhà sản xuất phải giám sát rủi ro an ninh mạng và phát hành bản cập nhật miễn phí kịp thời trong ít nhất năm năm; nếu phát hiện lỗ hổng thì phải hành động ngay lập tức. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Nhà sản xuất phải cung cấp tài liệu kỹ thuật toàn diện và hướng dẫn thân thiện với người dùng để đảm bảo người dùng cuối hiểu rõ các tính năng bảo mật của sản phẩm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Đối với danh mục mặc định (khoảng 90% sản phẩm có thành phần số), nhà sản xuất có thể đạt tuân thủ thông qua tự đánh giá và lập hồ sơ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)
- Các đại diện ủy quyền, nhà bán lại và nhà phân phối sẽ cần triển khai quy trình để xác minh rằng sản phẩm họ xử lý tuân thủ các quy định của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know)

**Doanh nghiệp CNTT Việt Nam chuẩn bị tuân thủ an ninh mạng EU**

- Doanh nghiệp cần xác định những sản phẩm đã xuất xưởng nào nằm trong phạm vi điều chỉnh và thành phần thực sự bên trong chúng trước ngày 11 tháng 9, bởi việc phân tích mã nguồn không bao phủ được firmware của nhà cung cấp hay các blob nhị phân của bên thứ ba không có bản dựng trên hạ tầng của doanh nghiệp. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/eu-cyber-resilience-act)
- Doanh nghiệp cần ưu tiên xây dựng quy trình báo cáo sự cố ngay lập tức vì đây là nghĩa vụ đã có hiệu lực, trong khi việc chuẩn bị tuân thủ đầy đủ về kỹ thuật sản phẩm và tài liệu sẽ kéo dài đến năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Doanh nghiệp cần duy trì danh mục kiểm kê các sản phẩm đang được hỗ trợ cùng thời hạn hỗ trợ của chúng để nhanh chóng xác định sản phẩm nào thuộc phạm vi áp dụng khi xảy ra sự cố. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide)
- Để tuân thủ thời hạn báo cáo lỗ hổng 24 giờ, doanh nghiệp cần giải quyết bài toán kiểm kê để biết chính xác những gì nằm trong firmware của sản phẩm đã giao, vì không thể báo cáo nếu không nắm được thành phần phần mềm bên trong. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Để đáp ứng thời hạn báo cáo 24 giờ, doanh nghiệp cần duy trì SBOM cập nhật cho mọi sản phẩm và tự động hóa việc ánh xạ thông tin lỗ hổng, thay vì kiểm tra cây phụ thuộc thủ công. — EEC 1.0 ⚠, 1 nguồn: [1](https://cycode.com/blog/cyber-resilience-act)

**Chế tài xử phạt CRA và tác động đến doanh nghiệp nhỏ**

- Mức phạt lớn khiến việc không tuân thủ CRA trở thành rủi ro kinh doanh ở cấp hội đồng quản trị, tương đương với các chế tài quản lý lớn khác của EU, biến nghĩa vụ báo cáo thành vấn đề rủi ro kinh doanh chứ không chỉ kỹ thuật. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra)
- CRA miễn trừ nghĩa vụ báo cáo lỗ hổng cho các doanh nghiệp siêu nhỏ và nhỏ theo định nghĩa của EU (doanh nghiệp nhỏ dưới 50 nhân viên và doanh thu/tổng bảng cân đối kế toán ≤ 10 triệu euro; doanh nghiệp siêu nhỏ dưới 10 nhân viên và doanh thu/tổng bảng cân đối kế toán ≤ 2 triệu euro). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- Ngoài tiền phạt, hậu quả của việc không tuân thủ có thể bao gồm thu hồi sản phẩm, đình chỉ khỏi thị trường EU hoặc mất dấu CE. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tributech.io/blog/cra-vulnerability-reporting-requirements)
- ENISA đặc biệt chú ý hỗ trợ các doanh nghiệp vừa và nhỏ (SME) thông qua dịch vụ bàn trợ giúp liên quan đến nghĩa vụ báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu/reporting.html)
- Mặc dù các quy định về phạt hành chính chưa áp dụng cho đến ngày 11 tháng 12 năm 2027, việc không triển khai quy trình phù hợp từ ngày 11 tháng 9 năm 2026 vẫn cấu thành vi phạm yêu cầu pháp lý, có thể gây hậu quả về kiểm toán, quản trị doanh nghiệp, bảo vệ người tiêu dùng và bảo vệ dữ liệu cá nhân. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice)
- Báo cáo lỗ hổng sẽ là lĩnh vực đầu tiên bị phạt và là hành vi không tuân thủ dễ bị phát hiện nhất theo CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements)
- Các siêu doanh nghiệp (dưới 10 nhân viên, doanh thu dưới 2 triệu euro) và doanh nghiệp nhỏ (dưới 50 người, doanh thu dưới 10 triệu euro) được miễn phạt nếu bỏ lỡ thời hạn báo cáo 24 giờ, và việc đánh giá sự phù hợp cũng được thực hiện theo tỷ lệ tương ứng khi áp dụng hình phạt tài chính cho doanh nghiệp vừa và nhỏ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Theo Điều 16(2) của CRA, trong những trường hợp ngoại lệ và đặc biệt theo yêu cầu của nhà sản xuất dựa trên mức độ nhạy cảm của thông tin, việc phổ biến thông báo có thể bị trì hoãn vì lý do an ninh mạng chính đáng trong khoảng thời gian thực sự cần thiết. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements)
- Tương tự như GDPR, việc không tuân thủ CRA sẽ phải chịu các hình phạt được điều chỉnh để tạo sức nặng ở quy mô lớn. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith)
- Khi quyết định mức phạt hành chính trong từng trường hợp cụ thể, cần xem xét quy mô và thị phần của nhà khai thác vi phạm cùng với tính chất, mức độ nghiêm trọng, thời gian và hậu quả của vi phạm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_53_15.9.2022.html)
- Các quốc gia thành viên EU phải ban hành quy định về hình phạt áp dụng đối với các vi phạm của các chủ thể kinh tế theo CRA, đảm bảo các hình phạt này hiệu quả, tương xứng và có tính răn đe. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_53_15.9.2022.html)
- Phạt hành chính có thể được áp dụng bổ sung cho bất kỳ biện pháp khắc phục hoặc hạn chế nào khác do cơ quan giám sát thị trường thực hiện đối với cùng một vi phạm. — EEC 1.0 ⚠, 2 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_53_15.9.2022.html), [2](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_64.html)
- Khung xử phạt theo Điều 64 của Đạo luật CRA sẽ bắt đầu có hiệu lực cùng với phần còn lại của Quy định từ ngày 11 tháng 12 năm 2027. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline)
- Nhà nhập khẩu hoặc phân phối thường không có nghĩa vụ báo cáo độc lập, trừ khi họ bán dưới thương hiệu riêng hoặc sửa đổi đáng kể sản phẩm, khi đó họ trở thành nhà sản xuất đối với sản phẩm đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Doanh nghiệp nhỏ và siêu nhỏ vẫn nằm hoàn toàn trong phạm vi áp dụng; nhượng bộ duy nhất được NCSC Hà Lan xác nhận là không có hình phạt nếu bỏ lỡ thời hạn 24 giờ nghiêm ngặt đối với nhóm này, nhưng đây là biện pháp giảm nhẹ chứ không phải miễn trừ. — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Chi phí quy định và tuân thủ hiện chiếm 11,6% giá sản phẩm đối với các nhà sản xuất hàng tiêu dùng trên toàn cầu, tương đương với biên lợi nhuận của nhà sản xuất (11,0%). — EEC 1.0 ⚠, 1 nguồn: [1](https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus)
- Ngoài hình phạt tài chính, các cơ quan giám sát thị trường có thể ra lệnh thu hồi sản phẩm, cấm bán trên thị trường và triệu hồi sản phẩm đối với các trường hợp không tuân thủ CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant)
- Hướng dẫn CRA được ban hành theo Điều 26, đặc biệt chú ý đến các siêu doanh nghiệp và doanh nghiệp vừa và nhỏ nhằm giảm bớt gánh nặng hành chính không cần thiết. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- Ủy ban Châu Âu nhấn mạnh rằng hướng dẫn này nhằm mục đích giảm thiểu gánh nặng hành chính không cần thiết, đặc biệt là đối với các tổ chức nhỏ hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act)
- Mức phạt trần cao nhất cho việc vi phạm Phụ lục I, Điều 13 hoặc Điều 14 là 15 triệu EUR hoặc 2,5% doanh thu toàn cầu, tùy theo mức nào cao hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Việc thực thi bao gồm giám sát thị trường với quyền thu hồi/rút sản phẩm và hệ thống tiền phạt chia làm ba bậc lên tới 15 triệu EUR hoặc 2,5%. — EEC 1.0 ⚠, 1 nguồn: [1](https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html)
- Việc không tuân thủ các nghĩa vụ quy định tại Điều 13 và Điều 14 của Đạo luật Khả năng chống chịu không gian mạng sẽ bị phạt hành chính lên tới 15.000.000 EUR, hoặc nếu vi phạm là một doanh nghiệp thì lên tới 2,5% tổng doanh thu hàng năm trên toàn thế giới của năm tài chính trước đó, tùy theo mức nào cao hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_64.html)
- Các khoản phạt hành chính quy định từ khoản 3 đến khoản 9 Điều 64 không áp dụng cho các nhà sản xuất đủ điều kiện là doanh nghiệp siêu nhỏ hoặc doanh nghiệp nhỏ khi họ không đáp ứng thời hạn báo cáo sự cố quy định tại Điều 14(2)(a) hoặc Điều 14(4)(a). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_64.html)
- Mức phạt hành chính theo Điều 64 được chia thành ba bậc: lên tới 15 triệu EUR hoặc 2,5% doanh thu hàng năm toàn cầu khi vi phạm yêu cầu Phụ lục I hoặc Điều 13, 14; lên tới 10 triệu EUR hoặc 2% cho hầu hết các nghĩa vụ khác; và lên tới 5 triệu EUR hoặc 1% khi cung cấp thông tin sai lệch. — EEC 1.0 ⚠, 2 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act), [2](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Các doanh nghiệp siêu nhỏ và nhỏ không bị phạt tiền nếu bỏ lỡ cảnh báo sớm trong vòng 24 giờ. — EEC 2.0 ⚠, 2 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act), [2](https://www.tributech.io/blog/cra-penalties-non-compliance)
- Người quản lý phần mềm mã nguồn mở (open-source software steward) không thể bị phạt tiền theo quy định của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://gencompl.ai/regulations/cyber-resilience-act)
- Theo Điều 64(10) của CRA, người quản lý phần mềm mã nguồn mở không bị phạt hành chính khi vi phạm đạo luật này. — EEC 1.0 ⚠, 1 nguồn: [1](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source)
- Việc tích hợp các yêu cầu của CRA ngay từ đầu giúp nhà sản xuất tránh được các khoản tiền phạt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cclab.com/news/cyber-resilience-act-the-complete-survival-guide-for-manufacturers)
- Đạo luật Thực thi CRA của Đức trao cho BSI vai trò thực thi duy nhất và áp dụng mức phạt lên tới 15 triệu euro. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu)
- Dự án SECURE đã mở đợt kêu gọi thứ hai trị giá 11,5 triệu euro nhằm hỗ trợ chi phí tuân thủ CRA cho các doanh nghiệp vừa và nhỏ (SMEs). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cyberresilienceact.eu)
- Vào ngày 13 tháng 7 năm 2026, ENISA đã công bố Mô hình Đánh giá Mức độ Trưởng thành về Khả năng Chống chịu Không gian mạng dành cho doanh nghiệp vừa và nhỏ (SME), giúp các tổ chức này đánh giá và tăng cường khả năng chống chịu theo yêu cầu của CRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Mô hình đánh giá của ENISA chủ yếu dành cho các tổ chức sản xuất và đưa sản phẩm có yếu tố số ra thị trường vì họ chịu sự điều chỉnh trực tiếp của CRA, nhưng cũng có thể được sử dụng bởi các tổ chức khác trong vòng đời sản phẩm như nhà tích hợp hoặc nhà cung cấp dịch vụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.european-cyber-resilience-act.com)
- Doanh nghiệp siêu nhỏ và doanh nghiệp nhỏ được miễn phạt do trễ hạn báo cáo, còn những người quản lý phần mềm mã nguồn mở hoàn toàn không bị phạt hành chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready)
- Phần trăm tính tiền phạt dựa trên tổng doanh thu hàng năm trên toàn thế giới của năm tài chính trước đó, chứ không chỉ tính riêng doanh thu tại EU. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Quy mô doanh nghiệp là yếu tố giảm nhẹ khi xác định số tiền phạt thực tế; cơ quan chức năng phải xem xét quy mô của nhà vận hành, đặc biệt gọi tên các siêu nhỏ, doanh nghiệp vừa và nhỏ (SMEs) và công ty khởi nghiệp. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Các nhà sản xuất siêu nhỏ và nhỏ được miễn giảm đối với các khoản phạt liên quan đến việc không đáp ứng thời hạn cảnh báo sớm 24 giờ theo Điều 14(2)(a) hoặc 14(4)(a). — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)
- Người quản lý phần mềm mã nguồn mở được loại trừ khỏi các khoản phạt hành chính đối với mọi vi phạm của quy định này, dù nghĩa vụ của họ vẫn tồn tại. — EEC 1.0 ⚠, 1 nguồn: [1](https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties)

## Nguồn

1. **CRA reporting obligations from 11 September 2026 - Teldat** · <https://www.teldat.com/glossary/cyber-resilience-act-new-requirements-reporting-obligations-2026-art-14-cra>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [27], [28] — nhóm này tính là một xác nhận, không phải nhiều.
2. **The Cyber Resilience Act Explained: Scope, Classes & Deadlines · cyberresilienceact.eu** · <https://www.cyberresilienceact.eu/explained.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [3] — nhóm này tính là một xác nhận, không phải nhiều.
3. **Ultimate EU Cyber Resilience Act Guide (2026 Edition)** · <https://www.tributech.io/blog/ultimate-cra-guide-download>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [2] — nhóm này tính là một xác nhận, không phải nhiều.
4. **The EU Cyber Resilience Act: Preparing for the New Reporting Obligations for “Products With Digital Elements” | Publications | Kirkland & Ellis LLP** · <https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [5], [9], [23] — nhóm này tính là một xác nhận, không phải nhiều.
5. **Cyber Resilience Act Fines and Penalties: What Non-Compliance Actually Costs** · <https://finitestate.io/blog/cyber-resilience-act-fines-and-penalties>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [4] — nhóm này tính là một xác nhận, không phải nhiều.
6. **CRA Timeline: Key Dates and Enforcement Tracker - CVD Portal** · <https://cvdportal.com/cra-tracker>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
7. **EU Cyber Resilience Act Starts 2026 Reporting Countdown** · <https://www.brightdefense.com/news/eu-cyber-resilience-act-starts-2026-reporting-countdown>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [10], [13] — nhóm này tính là một xác nhận, không phải nhiều.
8. **Cyber Resilience Act Compliance: What Is Required, and What Is Already Live** · <https://finitestate.io/blog/eu-cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [30] — nhóm này tính là một xác nhận, không phải nhiều.
9. **CRA Vulnerability Reporting: What to Do by September 2026** · <https://www.tributech.io/blog/cra-vulnerability-reporting-requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [4] — nhóm này tính là một xác nhận, không phải nhiều.
10. **Cyber Resilience Act - Reporting obligations | Shaping Europe’s digital future** · <https://digital-strategy.ec.europa.eu/en/policies/cra-reporting>
   - nguồn chính thức · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [7], [13] — nhóm này tính là một xác nhận, không phải nhiều.
11. **What does Cyber Resilience Act reporting require? · Proof** · <https://reqproof.com/topics/cyber-resilience-act-reporting>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
12. **Cyber Resilience Act (CRA): The Complete Compliance Guide** · <https://www.dataguard.com/cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
13. **Cyber Resilience Act (CRA) | Updates, Compliance, Training** · <https://www.european-cyber-resilience-act.com>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [7], [10] — nhóm này tính là một xác nhận, không phải nhiều.
14. **CRA Reporting: 24h, 72h & 14-Day Deadlines (Article 14) · cyberresilienceact.eu** · <https://www.cyberresilienceact.eu/reporting.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
15. **24 hours to report a vulnerability. What does Article 14 of the Cyber Resilience Act mean in practice? - TPA Poland** · <https://www.tpa-group.pl/news/24-hours-to-report-a-vulnerability-what-does-article-14-of-the-cyber-resilience-act-mean-in-practice>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
16. **Cyber Resilience Act: The 24/72/14 Reporting Rule Explained | Star Insights** · <https://star.global/insights/articles/cyber-resilience-act-article-14-reporting-requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
17. **EU Cyber Resilience Act Checklist: Requirements for Software & Digital Product Manufacturers** · <https://medium.com/@Qualysec.Europe/eu-cyber-resilience-act-checklist-requirements-for-software-digital-product-manufacturers-5802ec0ff52e>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
18. **Cyber Resilience Act: what applies from 11 September 2026 (Article 14 reporting) and the full CRA timeline | ISMS Copilot** · <https://www.ismscopilot.com/learn/cyber-resilience-act-obligations-and-timeline>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
19. **The first part of the EU Cyber Resiliency Act comes into effect on September 11th. Are you Ready? | Endor Labs** · <https://www.endorlabs.com/learn/the-first-part-of-the-eu-cyber-resiliency-act-comes-into-effect-on-september-11th-are-you-ready>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [24] — nhóm này tính là một xác nhận, không phải nhiều.
20. **Cyber Resilience Act Requirements: Compliance Checklist** · <https://www.dataguard.com/cyber-resilience-act/requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
21. **EU Cyber Resilience Act: CRA Requirements & Compliance 2026 | Cloudsmith** · <https://cloudsmith.com/blog/the-eu-cyber-resilience-act-what-engineering-teams-need-to-do-to-be-compliant>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
22. **European Commission Issues Guidance on the Cyber Resilience Act** · <https://www.hunton.com/privacy-and-cybersecurity-law-blog/european-commission-issues-guidance-on-the-cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
23. **The Cyber Resilience Act explained: Regulation (EU) 2024/2847 | Brubru** · <https://brubru.beresol.eu/eucanon/2024-2847_cra/index.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [4] — nhóm này tính là một xác nhận, không phải nhiều.
24. **Cyber Resilience Act (CRA) | GenCompl.ai** · <https://gencompl.ai/regulations/cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [19] — nhóm này tính là một xác nhận, không phải nhiều.
25. **The Cyber Resilience Act: an overview | Cyberstand** · <https://cyberstand.eu/cyber-resilience-act-overview>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
26. **EU Cyber Resilience Act (CRA): Guide, Full Text & Free Tools · cyberresilienceact.eu** · <https://www.cyberresilienceact.eu>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
27. **EU CRA Vulnerability Management Compliance Checklist | Brinqa** · <https://www.brinqa.com/resources/eu-cra-compliance-checklist>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [1] — nhóm này tính là một xác nhận, không phải nhiều.
28. **Cyber Resilience Act Timeline 2024-2027 - New laws - Teldat** · <https://www.teldat.com/glossary/cyber-resilience-act-timeline-2024-2027-key-dates>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [1] — nhóm này tính là một xác nhận, không phải nhiều.
29. **What the EU CRA means for your software supply chain | Cloudsmith** · <https://cloudsmith.com/blog/eu-cra-compliance-building-a-defensible-posture-with-cloudsmith>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
30. **EU Cyber Resilience Act Reporting Requirements | Meroi Security** · <https://meroisecurity.com/en/cyber-resilience-act/guides/cra-reporting-requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [8] — nhóm này tính là một xác nhận, không phải nhiều.
31. **Understanding the Cyber Resilience Act for Manufacturers** · <https://www.exein.io/blog/cyber-resilience-act-what-manufacturers-need-to-know>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
32. **EU Cyber Resilience Act: 2026 Manufacturer Compliance Guide** · <https://www.nis-2-templates.com/cyber-resilience-act-compliance-guide>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
33. **EU Cyber Resilience Act reporting rules take effect, putting vulnerability disclosure and product security in focus - Industrial Cyber** · <https://industrialcyber.co/regulation-standards-and-compliance/eu-cyber-resilience-act-reporting-rules-take-effect-putting-vulnerability-disclosure-and-product-security-in-focus>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
34. **EU Cyber Resilience Act to Enforce New Reporting Rules** · <https://www.darkreading.com/cybersecurity-operations/eu-cyber-resilience-act-reporting-requirements>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
35. **How the EU Cyber Resilience Act Impacts Manufacturers | Trend Micro (US)** · <https://www.trendmicro.com/en_us/research/23/l/how-the-eu-resilience-act-impacts-manufacturers.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
36. **Cyber Resilience Act Compliance Guide | Cycode** · <https://cycode.com/blog/cyber-resilience-act>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
37. **Cyber Resilience Act text, Article 53 (15.9.2022)** · <https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_53_15.9.2022.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [39] — nhóm này tính là một xác nhận, không phải nhiều.
38. **CRA Penalties: What Happens If You Are Not Compliant** · <https://www.tributech.io/blog/cra-penalties-non-compliance>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
39. **Cyber Resilience Act text, Article 64** · <https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_64.html>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [37] — nhóm này tính là một xác nhận, không phải nhiều.

## Phụ lục — cách đo độ độc lập của bằng chứng

Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói cùng nội dung bằng lời thường.

Trong danh sách trích dẫn, các nguồn nối bằng `≡` thuộc **cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. Ví dụ `[1≡2≡3][4]` = 4 nguồn nhưng chỉ 2 bằng chứng hữu hiệu.

| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `85749795` | 6 | 6.00 | 1.00 | 1.00 | 6 | `cluster_design_effect` |
| — | `d542be7d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `be3878f8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `87e638d1` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `08afb346` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `73e6eeda` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 23 | `ee32e5e3` | 9 | 9.00 | 1.00 | 1.00 | 9 | `cluster_design_effect` |
| — | `fd605408` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `26ff1e3a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 37 | `6ca6a80c` | 10 | 8.36 | 0.84 | 0.82 | 8 | `cluster_design_effect` |
| — | `ac6f1c0f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 2 | `a3287cd1` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `33e54e97` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0228e92e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 7 | `a769ffc9` | 9 | 8.01 | 0.89 | 0.88 | 8 | `cluster_design_effect` |
| 8 | `4cda13b1` | 8 | 8.00 | 1.00 | 1.00 | 8 | `cluster_design_effect` |
| 14 | `fa432c55` | 12 | 8.12 | 0.68 | 0.65 | 8 | `cluster_design_effect` |
| — | `929ad32b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e282cd1a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ac67eebc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `003e3350` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b6f513f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d5bf367c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `624a6c3f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c3f4c19c` | 7 | 7.00 | 1.00 | 1.00 | 7 | `cluster_design_effect` |
| 38 | `e1af8faa` | 5 | 4.00 | 0.80 | 0.75 | 4 | `cluster_design_effect` |
| 39 | `d2db54c0` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 30 | `23d44563` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 31 | `492a258f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 32 | `a15b55aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `358806de` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 3 | `c1f4618b` | 5 | 4.01 | 0.80 | 0.75 | 4 | `cluster_design_effect` |
| 10 | `0038dd0b` | 5 | 3.35 | 0.67 | 0.59 | 3 | `cluster_design_effect` |
| — | `24830f43` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c01a3609` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2708bfcc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f64ceb57` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `419f783e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a713a86f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c787476f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 4 | `3cc6573a` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| 25 | `e59aa9e7` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `13b631a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1fd8f03a` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `549dbbed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `485d2bfe` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 5 | `3c538163` | 7 | 7.00 | 1.00 | 1.00 | 7 | `cluster_design_effect` |
| — | `32567c16` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 15 | `501805cc` | 4 | 4.00 | 1.00 | 1.00 | 4 | `cluster_design_effect` |
| — | `4623dc26` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4fd8c9a4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 26 | `e2e74f72` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `0948e05b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6fe5a03f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 33 | `4ce99988` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a725c9a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `87c791e9` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `c221bafe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bcbe262b` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `b3c593ed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bf15a8a7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3921a37a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `de09339b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7c918c79` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `8b9849f8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d6047f05` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 11 | `d840469c` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `b7f4576e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b8dfd69a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d7d321fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d77dd4a0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a23e880c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b674a24c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `44d4b70d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 12 | `44648a3c` | 4 | 4.00 | 1.00 | 1.00 | 4 | `cluster_design_effect` |
| — | `65ad6bc6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `daab9e1e` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `d3589df3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e09449af` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6994e6b4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7df5bf1e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `692442be` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f880def4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a6adc26c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `04eaba70` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e12a7f72` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2c7a5d35` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `75e1aaa7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 34 | `e5f88ad0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f52cb252` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `308ded6e` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `431b3794` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c463c88c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0343904e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d5746cf3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 6 | `32dae9b0` | 11 | 11.00 | 1.00 | 1.00 | 11 | `cluster_design_effect` |
| — | `2ff924ec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1359f68a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0d58d81d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `53e9685d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `afd7e901` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `00e8231d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 27 | `03b84e1d` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `5c633a94` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `f452ffc4` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `8461d5ac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c3339434` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 16 | `9aa59790` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `9d61fae1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e531fa1f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `79344e83` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6a6631ce` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `04700683` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e67c436f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7dc6f5fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 18 | `e41ff4f0` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 19 | `335971f7` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `a9138232` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 29 | `806e354d` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `f82a1ee6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ca896512` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e3c2dd2b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `135a38a3` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `415cae49` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `9b2021bf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0ea03c94` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3ecebe82` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `dcd82b9e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e94a3f78` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b1baf045` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e89f6f8c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `46b8008b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 21 | `4b890745` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `45296099` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f1b069f6` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `62842b20` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f0313c20` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `47efe8b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `eedea339` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c0d426b8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e1dc6c4b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81f232eb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `528626f8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5ee58512` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3ecb8cf3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3155f16f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d5febe6a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bb5f6e90` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `02f6c8cb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4a657ea5` | 2 | 1.04 ⚠ | 0.52 | 0.04 | 1 | `cluster_design_effect` |
| — | `62565814` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c1b604ed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `add49c85` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1af61d81` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `850ded83` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3fc38072` | 4 | 4.00 | 1.00 | 1.00 | 4 | `cluster_design_effect` |
| — | `3dcb9fc5` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 35 | `75adff16` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f32f7257` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `98dbfd83` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5db6e180` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a58cb875` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a0c5a547` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `2c45c4a7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5bf30610` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b5bf8a9e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3845523f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `175a6055` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `87082ce8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d407720e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `33c8f5ab` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f88faee4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `84ecf923` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 22 | `e0bc8e6a` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `48c082b6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c08d4e17` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `156d4118` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9fde0cf6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b864c231` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d904f6c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `856f0e25` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d4082640` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b7542454` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0b6de5c4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `130a66c7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bd8af89c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a6053555` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d6ab225b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `074294b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `478247d8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `33648b9d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8c0499d8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `786c3474` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d0c3a8b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b3223edf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `41c75957` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `54cd11bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `db4a81e3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 13 | `d6d880ae` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `134667fb` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `dbac0587` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d3e93ee4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `169f8f7d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8bfc8836` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `95a4109f` | 2 | 1.04 ⚠ | 0.52 | 0.04 | 1 | `cluster_design_effect` |
| — | `f49c1ffd` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `6b14f5f5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7ba47b2f` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `26b716ed` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `c763fd0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d33ee50` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5bbfd314` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `28ca6000` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `36030e1d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0642824d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `93596008` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `13ef760a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `86730b7e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `28253daa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e9ac6ab7` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `7f389227` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `55bca712` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `83e34ad0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1da39dd5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `995fc62a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `30360e83` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8d934c44` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `29fffeef` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a83e1ecb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `52c58499` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0485a6fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3cd524f3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1ce0ff47` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d96e8e17` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3e76384a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0837837a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `037edf56` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `47a7f31c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ad05a0ab` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1a814890` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4bc5ac83` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `68776023` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `74cab9ea` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `67dbcffb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `08385351` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1507b2bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c4386e0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a66ad69f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2c633913` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5103b5a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0a575580` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c2e10b1b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a9cea228` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f73b99d7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9f68d126` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c0af8101` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b7a7fd75` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7b8725f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d5aad42d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `09b9f81e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f6d1a95c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `eada28c7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `894f6fb8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4a77dd6b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4cc50e4b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5f094db1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8848521e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4587ca3b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4993fe55` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cb127f89` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cff8db8c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `53404340` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `738e404c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6fbd86fb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `94028003` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `41281d4b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a61b27d3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2a37f866` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c363e11b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cdd76e76` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `694908b4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `52b890bc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `984e8dbe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4fcbf4e2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `807b5146` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `838b02c1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `88465c92` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d43b6be8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b6cfe2b5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `eb0fad64` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `715bbf67` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1077c68a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `191b5fab` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `77c833be` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `40c46efb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `889b3834` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b0443c7c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d8cf5c9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `da3fa0c5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7de5c743` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `af54c97a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `333f93c8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `83067338` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `be7d3945` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b0dedbe8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `11dfe448` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `66108a79` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `96f399a9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3edac878` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7edd3e65` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `83209045` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `30bfc3db` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4cfe2527` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d514eec0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `57c0a57a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |

Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi trừ phần phụ thuộc; `EIR` = EEC/n. Nhận định có `EEC` < 3 bị đánh dấu ⚠ vì thực tế dựa trên chưa tới 3 nguồn độc lập.

### Phân rã cụm phụ thuộc

Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ thuộc trung bình trong cụm.

- Nhận định 1 (`85749795`), 6 cụm / 6 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `63097164`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a246b30c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `83ff53f9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a692e485`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f402ea9c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c7e476b4`
- Nhận định (không có trong báo cáo) (`d542be7d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c8a01b7a`
- Nhận định (không có trong báo cáo) (`be3878f8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9718ad77`
- Nhận định (không có trong báo cáo) (`87e638d1`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `165bc9df`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f5a48cd`
- Nhận định (không có trong báo cáo) (`08afb346`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2be9283f`
- Nhận định (không có trong báo cáo) (`73e6eeda`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6eada36d`
- Nhận định 23 (`ee32e5e3`), 9 cụm / 9 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `10b2a0da`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0124292f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5a137759`
  - 1 bằng chứng, w̄ = 0.00, đại diện `da40d72b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3e986635`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5c5a6238`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3253df7b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0ce53e13`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ed3abdbe`
- Nhận định (không có trong báo cáo) (`fd605408`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fee0314c`
- Nhận định (không có trong báo cáo) (`26ff1e3a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `56804ee0`
- Nhận định 37 (`6ca6a80c`), 8 cụm / 10 bằng chứng:
  - 3 bằng chứng, w̄ = 0.91, đại diện `2b1b1877` — nối bởi `near_duplicate_same_language`×2
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc1bbce0`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3e0022e1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `706510be`
  - 1 bằng chứng, w̄ = 0.00, đại diện `2534865a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `172d7eef`
  - 1 bằng chứng, w̄ = 0.00, đại diện `06bcc8d2`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6bb55f7b`
- Nhận định (không có trong báo cáo) (`ac6f1c0f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `63e4797c`
- Nhận định 2 (`a3287cd1`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7da50bae`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4761b809`
- Nhận định (không có trong báo cáo) (`33e54e97`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `80c65464`
- Nhận định (không có trong báo cáo) (`0228e92e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0da71dde`
- Nhận định 7 (`a769ffc9`), 8 cụm / 9 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `afdead78`
  - 1 bằng chứng, w̄ = 0.00, đại diện `268c49c7`
  - 2 bằng chứng, w̄ = 0.97, đại diện `c5294a65` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fef6257f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `304404e0`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4312b03d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `40f83421`
  - 1 bằng chứng, w̄ = 0.00, đại diện `938f7405`
- Nhận định 8 (`4cda13b1`), 8 cụm / 8 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `04008a68`
  - 1 bằng chứng, w̄ = 0.00, đại diện `497a66bc`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d8018b03`
  - 1 bằng chứng, w̄ = 0.00, đại diện `bb5da304`
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e74b55e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `b40c2e51`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0649b006`
  - 1 bằng chứng, w̄ = 0.00, đại diện `63f8a618`
- Nhận định 14 (`fa432c55`), 8 cụm / 12 bằng chứng:
  - 3 bằng chứng, w̄ = 0.94, đại diện `3bd5059e` — nối bởi `near_duplicate_same_language`×3
  - 1 bằng chứng, w̄ = 0.00, đại diện `a19cc3f4`
  - 1 bằng chứng, w̄ = 0.00, đại diện `8ff1ed96`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5ee81af4`
  - 2 bằng chứng, w̄ = 0.93, đại diện `a41122e3` — nối bởi `near_duplicate_same_language`
  - 2 bằng chứng, w̄ = 0.92, đại diện `08132002` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `36a3b6e3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f2001bb`
- Nhận định (không có trong báo cáo) (`929ad32b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9a3a1f4e`
- Nhận định (không có trong báo cáo) (`e282cd1a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3a323fd9`
- Nhận định (không có trong báo cáo) (`ac67eebc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `202614a7`
- Nhận định (không có trong báo cáo) (`003e3350`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `256fb22d`
- Nhận định (không có trong báo cáo) (`b6f513f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b4ee80d8`
- Nhận định (không có trong báo cáo) (`d5bf367c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `60d8d225`
- Nhận định (không có trong báo cáo) (`624a6c3f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `56e6b13c`
- Nhận định (không có trong báo cáo) (`c3f4c19c`), 7 cụm / 7 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5efe8bfd`
  - 1 bằng chứng, w̄ = 0.00, đại diện `49bedd41`
  - 1 bằng chứng, w̄ = 0.00, đại diện `324b48cb`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3d653cef`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a66abb43`
  - 1 bằng chứng, w̄ = 0.00, đại diện `56cc906e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a074991a`
- Nhận định 38 (`e1af8faa`), 5 cụm / 5 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `78b9d9ec`
  - 2 bằng chứng, w̄ = 1.00, đại diện `0a544815` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e49cf4a6`
  - 1 bằng chứng, w̄ = 0.00, đại diện `af2ee84a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `32ee1159`
- Nhận định 39 (`d2db54c0`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `de68ef7c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f8f2d95`
- Nhận định 30 (`23d44563`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5292dc72`
- Nhận định 31 (`492a258f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `725640eb`
- Nhận định 32 (`a15b55aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `897de25b`
- Nhận định (không có trong báo cáo) (`358806de`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `25429605`
  - 1 bằng chứng, w̄ = 0.00, đại diện `76b2be5f`
- Nhận định 3 (`c1f4618b`), 4 cụm / 5 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e9efbb4a`
  - 2 bằng chứng, w̄ = 0.99, đại diện `a0b9510c` — nối bởi `near_duplicate_same_language`
  - 1 bằng chứng, w̄ = 0.00, đại diện `62a0856c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6adeb0b8`
- Nhận định 10 (`0038dd0b`), 3 cụm / 5 bằng chứng:
  - 3 bằng chứng, w̄ = 0.92, đại diện `8c0644f3` — nối bởi `near_duplicate_same_language`×2
  - 1 bằng chứng, w̄ = 0.00, đại diện `30d898af`
  - 1 bằng chứng, w̄ = 0.00, đại diện `17bc1e06`
- Nhận định (không có trong báo cáo) (`24830f43`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `264404bf`
- Nhận định (không có trong báo cáo) (`c01a3609`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3d4128c9`
- Nhận định (không có trong báo cáo) (`2708bfcc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f81269f`
- Nhận định (không có trong báo cáo) (`f64ceb57`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d9f34290`
- Nhận định (không có trong báo cáo) (`419f783e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `579278c4`
- Nhận định (không có trong báo cáo) (`a713a86f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6f905302`
- Nhận định (không có trong báo cáo) (`c787476f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `87fc0ade`
- Nhận định 4 (`3cc6573a`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d4dc30bb`
  - 1 bằng chứng, w̄ = 0.00, đại diện `be19e71d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f70e4b27`
- Nhận định 25 (`e59aa9e7`), 3 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9dcafba1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `87068c24`
  - 1 bằng chứng, w̄ = 0.00, đại diện `72d3ce27`
- Nhận định (không có trong báo cáo) (`13b631a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf98d145`
- Nhận định (không có trong báo cáo) (`1fd8f03a`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `09f219ff` — nối bởi `near_duplicate_same_language`, `republish_or_syndication`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`549dbbed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bce9f9c8`
- Nhận định (không có trong báo cáo) (`485d2bfe`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `79d042b9` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 5 (`3c538163`), 7 cụm / 7 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8a8163ff`
  - 1 bằng chứng, w̄ = 0.00, đại diện `79f340f5`
  - 1 bằng chứng, w̄ = 0.00, đại diện `dda299c8`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6d2a8190`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7453454`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5212832d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `03317c33`
- Nhận định (không có trong báo cáo) (`32567c16`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `452e9160`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6f5cf188`
- Nhận định 15 (`501805cc`), 4 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9eac1c3e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `7dc9e56a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `65ccc7e3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f491243`
- Nhận định (không có trong báo cáo) (`4623dc26`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4576181a`
- Nhận định (không có trong báo cáo) (`4fd8c9a4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8f8852dd`
- Nhận định 26 (`e2e74f72`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8e06512a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a6120383`
- Nhận định (không có trong báo cáo) (`0948e05b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f55a3d8`
- Nhận định (không có trong báo cáo) (`6fe5a03f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e970bf0`
- Nhận định 33 (`4ce99988`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6066246e`
- Nhận định (không có trong báo cáo) (`a725c9a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a6820ef0`
- Nhận định (không có trong báo cáo) (`87c791e9`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `19d1dd04`
  - 1 bằng chứng, w̄ = 0.00, đại diện `abdc8e89`
- Nhận định (không có trong báo cáo) (`c221bafe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fb71a6a4`
- Nhận định (không có trong báo cáo) (`bcbe262b`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `95e0cca1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `06411ed9`
- Nhận định (không có trong báo cáo) (`b3c593ed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9d662e8b`
- Nhận định (không có trong báo cáo) (`bf15a8a7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `75a4a644`
- Nhận định (không có trong báo cáo) (`3921a37a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d76fdc9a`
- Nhận định (không có trong báo cáo) (`de09339b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `73f58f2c`
- Nhận định (không có trong báo cáo) (`7c918c79`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `44615f25`
  - 1 bằng chứng, w̄ = 0.00, đại diện `60c8c059`
- Nhận định (không có trong báo cáo) (`8b9849f8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b39a2610`
- Nhận định (không có trong báo cáo) (`d6047f05`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3765e36e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f8e1ea6c`
- Nhận định 11 (`d840469c`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d92080d9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `415dc3b0`
  - 1 bằng chứng, w̄ = 0.00, đại diện `96d45582`
- Nhận định (không có trong báo cáo) (`b7f4576e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1c9b3ebc`
- Nhận định (không có trong báo cáo) (`b8dfd69a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e06541b9`
- Nhận định (không có trong báo cáo) (`d7d321fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `20f19a24`
- Nhận định (không có trong báo cáo) (`d77dd4a0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b2b6460b`
- Nhận định (không có trong báo cáo) (`a23e880c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9040ec17`
- Nhận định (không có trong báo cáo) (`b674a24c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `28ae2c20`
- Nhận định (không có trong báo cáo) (`44d4b70d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0eab1781`
- Nhận định 12 (`44648a3c`), 5 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3d16dc39`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6b4c2c96`
  - 1 bằng chứng, w̄ = 0.00, đại diện `efd19f51`
  - 1 bằng chứng, w̄ = 0.00, đại diện `48703524`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f5ca7b0e`
- Nhận định (không có trong báo cáo) (`65ad6bc6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2b360183`
- Nhận định (không có trong báo cáo) (`daab9e1e`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `60413d47`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f053ab8b`
- Nhận định (không có trong báo cáo) (`d3589df3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ccb9eacb`
- Nhận định (không có trong báo cáo) (`e09449af`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bced72ff`
- Nhận định (không có trong báo cáo) (`6994e6b4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8e8e0ea1`
- Nhận định (không có trong báo cáo) (`7df5bf1e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d8aa9d41`
- Nhận định (không có trong báo cáo) (`692442be`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dd9d480e`
- Nhận định (không có trong báo cáo) (`f880def4`), 1 cụm / 1 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `3f5fd673` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`a6adc26c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `74ad81e4`
- Nhận định (không có trong báo cáo) (`04eaba70`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e6e2b5d6`
- Nhận định (không có trong báo cáo) (`e12a7f72`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `701aa647`
- Nhận định (không có trong báo cáo) (`2c7a5d35`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d26c2846`
- Nhận định (không có trong báo cáo) (`75e1aaa7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f32478f3`
- Nhận định 34 (`e5f88ad0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b490c200`
- Nhận định (không có trong báo cáo) (`f52cb252`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef860528`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d0b5af09`
- Nhận định (không có trong báo cáo) (`308ded6e`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e9c165bf`
  - 1 bằng chứng, w̄ = 0.00, đại diện `101358a1`
- Nhận định (không có trong báo cáo) (`431b3794`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2a54a976`
- Nhận định (không có trong báo cáo) (`c463c88c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3fb93f0f`
- Nhận định (không có trong báo cáo) (`0343904e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a7922c7d`
- Nhận định (không có trong báo cáo) (`d5746cf3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `68a2edb5`
- Nhận định 6 (`32dae9b0`), 11 cụm / 11 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8c4cc0cf`
  - 1 bằng chứng, w̄ = 0.00, đại diện `05a6ba0f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d1cb32cb`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ebb88faf`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3f8d2487`
  - 1 bằng chứng, w̄ = 0.00, đại diện `b1bdbbec`
  - 1 bằng chứng, w̄ = 0.00, đại diện `8d673ffa`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d8baf5e1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `5e2cd76d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `8bfe2b3f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `b924da18`
- Nhận định (không có trong báo cáo) (`2ff924ec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c6f4a2dd`
- Nhận định (không có trong báo cáo) (`1359f68a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a699503`
- Nhận định (không có trong báo cáo) (`0d58d81d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8371d2bb`
- Nhận định (không có trong báo cáo) (`53e9685d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7502af69`
- Nhận định (không có trong báo cáo) (`afd7e901`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1acee2f0`
- Nhận định (không có trong báo cáo) (`00e8231d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bda1f1f6`
- Nhận định 27 (`03b84e1d`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `90e2d480`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3a6b437f`
- Nhận định (không có trong báo cáo) (`5c633a94`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `291715a8`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3425d2a3`
- Nhận định (không có trong báo cáo) (`f452ffc4`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e2f63ff`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a66482fc`
- Nhận định (không có trong báo cáo) (`8461d5ac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a672f0d0`
- Nhận định (không có trong báo cáo) (`c3339434`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e9351ac7`
- Nhận định 16 (`9aa59790`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `78a35474`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f8f62303`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f15cdff8`
- Nhận định (không có trong báo cáo) (`9d61fae1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6823b879`
- Nhận định (không có trong báo cáo) (`e531fa1f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `814371aa`
- Nhận định (không có trong báo cáo) (`79344e83`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f52206ca`
- Nhận định (không có trong báo cáo) (`6a6631ce`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9e7c5d1b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ed9574d0`
- Nhận định (không có trong báo cáo) (`04700683`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eb60f542`
- Nhận định (không có trong báo cáo) (`e67c436f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ce9f8043`
- Nhận định (không có trong báo cáo) (`7dc6f5fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a713de4`
- Nhận định 18 (`e41ff4f0`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d5314e01`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7527227`
- Nhận định 19 (`335971f7`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4e796e30`
  - 1 bằng chứng, w̄ = 0.00, đại diện `10469f9c`
- Nhận định (không có trong báo cáo) (`a9138232`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b85006c2`
  - 1 bằng chứng, w̄ = 0.00, đại diện `764c539d`
- Nhận định 29 (`806e354d`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9020401`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3a9bd9bb`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c0b6a456`
- Nhận định (không có trong báo cáo) (`f82a1ee6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8e3d5ff`
- Nhận định (không có trong báo cáo) (`ca896512`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `50d80d59`
- Nhận định (không có trong báo cáo) (`e3c2dd2b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `226bfb7a`
- Nhận định (không có trong báo cáo) (`135a38a3`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `16f471c9` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`415cae49`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a342cbc8`
  - 1 bằng chứng, w̄ = 0.00, đại diện `641753a0`
- Nhận định (không có trong báo cáo) (`9b2021bf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b3046b4`
- Nhận định (không có trong báo cáo) (`0ea03c94`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b17cae81`
- Nhận định (không có trong báo cáo) (`3ecebe82`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8c926c68`
  - 1 bằng chứng, w̄ = 0.00, đại diện `c0e7a79e`
- Nhận định (không có trong báo cáo) (`dcd82b9e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d470df5e`
- Nhận định (không có trong báo cáo) (`e94a3f78`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cbe18420`
- Nhận định (không có trong báo cáo) (`b1baf045`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `86e746f8`
- Nhận định (không có trong báo cáo) (`e89f6f8c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `459f9bc4`
- Nhận định (không có trong báo cáo) (`46b8008b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `622c8d5d`
- Nhận định 21 (`4b890745`), 4 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5664a34d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f8f6dad`
  - 1 bằng chứng, w̄ = 0.00, đại diện `30554ca5`
  - 1 bằng chứng, w̄ = 0.00, đại diện `9fbae154`
- Nhận định (không có trong báo cáo) (`45296099`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `274f12e0`
- Nhận định (không có trong báo cáo) (`f1b069f6`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f1f774be`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e39c08e1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0edb1eba`
- Nhận định (không có trong báo cáo) (`62842b20`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1760552f`
- Nhận định (không có trong báo cáo) (`f0313c20`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `46e5d3eb`
- Nhận định (không có trong báo cáo) (`47efe8b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d45b996c`
- Nhận định (không có trong báo cáo) (`eedea339`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8797ce42`
- Nhận định (không có trong báo cáo) (`c0d426b8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `43974016`
- Nhận định (không có trong báo cáo) (`e1dc6c4b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b1cabe88`
- Nhận định (không có trong báo cáo) (`81f232eb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3fd54640`
- Nhận định (không có trong báo cáo) (`528626f8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `651a1e67`
- Nhận định (không có trong báo cáo) (`5ee58512`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b1415543`
- Nhận định (không có trong báo cáo) (`3ecb8cf3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `39df2467`
- Nhận định (không có trong báo cáo) (`3155f16f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eb0931a6`
- Nhận định (không có trong báo cáo) (`d5febe6a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7c03bea`
- Nhận định (không có trong báo cáo) (`bb5f6e90`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f05ce28`
- Nhận định (không có trong báo cáo) (`02f6c8cb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ab9d1e18`
- Nhận định (không có trong báo cáo) (`4a657ea5`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.92, đại diện `91f261df` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`62565814`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3d2ebcc7`
- Nhận định (không có trong báo cáo) (`c1b604ed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `509d0bf6`
- Nhận định (không có trong báo cáo) (`add49c85`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b2ccc035`
- Nhận định (không có trong báo cáo) (`1af61d81`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a92ce721`
- Nhận định (không có trong báo cáo) (`850ded83`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3d101593`
- Nhận định (không có trong báo cáo) (`3fc38072`), 4 cụm / 4 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `09e52f9c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `be2a8143`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef55c72e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `4ea09de7`
- Nhận định (không có trong báo cáo) (`3dcb9fc5`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `244f908c`
  - 1 bằng chứng, w̄ = 0.00, đại diện `81dab3bd`
- Nhận định 35 (`75adff16`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9351723d`
- Nhận định (không có trong báo cáo) (`f32f7257`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b4040a7d`
- Nhận định (không có trong báo cáo) (`98dbfd83`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `71616bac`
- Nhận định (không có trong báo cáo) (`5db6e180`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2e977a38`
- Nhận định (không có trong báo cáo) (`a58cb875`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7ab66fe`
- Nhận định (không có trong báo cáo) (`a0c5a547`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f52db656`
  - 1 bằng chứng, w̄ = 0.00, đại diện `0e343da8`
- Nhận định (không có trong báo cáo) (`2c45c4a7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f5e18cec`
- Nhận định (không có trong báo cáo) (`5bf30610`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6a60aa03`
- Nhận định (không có trong báo cáo) (`b5bf8a9e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `00f6f887`
- Nhận định (không có trong báo cáo) (`3845523f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bfdafa88`
- Nhận định (không có trong báo cáo) (`175a6055`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6068aedc`
- Nhận định (không có trong báo cáo) (`87082ce8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6da9e9ad`
- Nhận định (không có trong báo cáo) (`d407720e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cf0e39a0`
- Nhận định (không có trong báo cáo) (`33c8f5ab`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8395086b`
- Nhận định (không có trong báo cáo) (`f88faee4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8de610dd`
- Nhận định (không có trong báo cáo) (`84ecf923`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7fd04711`
  - 1 bằng chứng, w̄ = 0.00, đại diện `3499c125`
- Nhận định 22 (`e0bc8e6a`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `649eda8a`
  - 1 bằng chứng, w̄ = 0.00, đại diện `66f6b87d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e1e544ab`
- Nhận định (không có trong báo cáo) (`48c082b6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f89f40b8`
- Nhận định (không có trong báo cáo) (`c08d4e17`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c266d860`
- Nhận định (không có trong báo cáo) (`156d4118`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eff6843b`
- Nhận định (không có trong báo cáo) (`9fde0cf6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e6d5774`
- Nhận định (không có trong báo cáo) (`b864c231`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c320fab1`
- Nhận định (không có trong báo cáo) (`7d904f6c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `57cf7623`
- Nhận định (không có trong báo cáo) (`856f0e25`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3ed5699d`
- Nhận định (không có trong báo cáo) (`d4082640`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `70b9735b`
- Nhận định (không có trong báo cáo) (`b7542454`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fbc42603`
- Nhận định (không có trong báo cáo) (`0b6de5c4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `44d62cb3`
- Nhận định (không có trong báo cáo) (`130a66c7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ccfc1c5b`
- Nhận định (không có trong báo cáo) (`bd8af89c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bb90e2f9`
- Nhận định (không có trong báo cáo) (`a6053555`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `882d4dc5`
- Nhận định (không có trong báo cáo) (`d6ab225b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `30d588a7`
- Nhận định (không có trong báo cáo) (`074294b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `edb37188`
- Nhận định (không có trong báo cáo) (`478247d8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `efc0c3f4`
- Nhận định (không có trong báo cáo) (`33648b9d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `756f99c6`
- Nhận định (không có trong báo cáo) (`8c0499d8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ccf75b67`
- Nhận định (không có trong báo cáo) (`786c3474`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0bbce25a`
- Nhận định (không có trong báo cáo) (`6d0c3a8b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6766d57c`
- Nhận định (không có trong báo cáo) (`b3223edf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8fc2a1a0`
- Nhận định (không có trong báo cáo) (`41c75957`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `178b3183`
- Nhận định (không có trong báo cáo) (`54cd11bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b2e142a8`
- Nhận định (không có trong báo cáo) (`db4a81e3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `57cff29d`
- Nhận định 13 (`d6d880ae`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `804491cd`
- Nhận định (không có trong báo cáo) (`134667fb`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cfa2460e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `45c715af`
  - 1 bằng chứng, w̄ = 0.00, đại diện `40184181`
- Nhận định (không có trong báo cáo) (`dbac0587`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `53f16029`
- Nhận định (không có trong báo cáo) (`d3e93ee4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0a70ab05`
- Nhận định (không có trong báo cáo) (`169f8f7d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c887ae73`
- Nhận định (không có trong báo cáo) (`8bfc8836`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `db31f9d5`
- Nhận định (không có trong báo cáo) (`95a4109f`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.93, đại diện `94d6a5e6` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`f49c1ffd`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7e9cad9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff33f4e3`
- Nhận định (không có trong báo cáo) (`6b14f5f5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2c18a434`
- Nhận định (không có trong báo cáo) (`7ba47b2f`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `95faa4d3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `df67eab9`
- Nhận định (không có trong báo cáo) (`26b716ed`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4cb5cbe3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fa3e564d`
- Nhận định (không có trong báo cáo) (`c763fd0d`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `95b1601f`
  - 1 bằng chứng, w̄ = 0.00, đại diện `84700f12`
- Nhận định (không có trong báo cáo) (`6d33ee50`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d37899f`
- Nhận định (không có trong báo cáo) (`5bbfd314`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf9209fe`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fb2db5dc`
- Nhận định (không có trong báo cáo) (`28ca6000`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `82c729a4`
- Nhận định (không có trong báo cáo) (`36030e1d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dba64464`
- Nhận định (không có trong báo cáo) (`0642824d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f61307aa`
- Nhận định (không có trong báo cáo) (`93596008`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf4d9239`
- Nhận định (không có trong báo cáo) (`13ef760a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `54e77cef`
- Nhận định (không có trong báo cáo) (`86730b7e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `af0f1b20`
- Nhận định (không có trong báo cáo) (`28253daa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `35e5fd24`
- Nhận định (không có trong báo cáo) (`e9ac6ab7`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `822717f9`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e65d079c`
- Nhận định (không có trong báo cáo) (`7f389227`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a733362d`
- Nhận định (không có trong báo cáo) (`55bca712`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `51129f11`
- Nhận định (không có trong báo cáo) (`83e34ad0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5cc89744`
- Nhận định (không có trong báo cáo) (`1da39dd5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6169cda4`
- Nhận định (không có trong báo cáo) (`995fc62a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e7a18c2a`
- Nhận định (không có trong báo cáo) (`30360e83`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1291dcaf`
- Nhận định (không có trong báo cáo) (`8d934c44`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `11c30b0c`
- Nhận định (không có trong báo cáo) (`29fffeef`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c6063876`
- Nhận định (không có trong báo cáo) (`a83e1ecb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ac8aeed2`
- Nhận định (không có trong báo cáo) (`52c58499`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f6b9f3f`
- Nhận định (không có trong báo cáo) (`0485a6fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05321296`
- Nhận định (không có trong báo cáo) (`3cd524f3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e9f055d`
- Nhận định (không có trong báo cáo) (`1ce0ff47`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fac968f7`
- Nhận định (không có trong báo cáo) (`d96e8e17`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4128f3b8`
- Nhận định (không có trong báo cáo) (`3e76384a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3628ef69`
- Nhận định (không có trong báo cáo) (`0837837a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7d76b105`
- Nhận định (không có trong báo cáo) (`037edf56`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5cf77d31`
- Nhận định (không có trong báo cáo) (`47a7f31c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a6fc5c60`
- Nhận định (không có trong báo cáo) (`ad05a0ab`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a1762f74`
- Nhận định (không có trong báo cáo) (`1a814890`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ece3ab12`
- Nhận định (không có trong báo cáo) (`4bc5ac83`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4315545b`
- Nhận định (không có trong báo cáo) (`68776023`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cd9a986d`
- Nhận định (không có trong báo cáo) (`74cab9ea`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ccf7846a`
- Nhận định (không có trong báo cáo) (`67dbcffb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5b20fc1f`
- Nhận định (không có trong báo cáo) (`08385351`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `af12d67f`
- Nhận định (không có trong báo cáo) (`1507b2bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cd1577f8`
- Nhận định (không có trong báo cáo) (`c4386e0d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `41f2a4b1`
- Nhận định (không có trong báo cáo) (`a66ad69f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4087c308`
- Nhận định (không có trong báo cáo) (`2c633913`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6a6e3441`
- Nhận định (không có trong báo cáo) (`5103b5a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `88c4ad15`
- Nhận định (không có trong báo cáo) (`0a575580`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f0997579`
- Nhận định (không có trong báo cáo) (`c2e10b1b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a4151e78`
- Nhận định (không có trong báo cáo) (`a9cea228`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d2ff043e`
- Nhận định (không có trong báo cáo) (`f73b99d7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a2d33504`
- Nhận định (không có trong báo cáo) (`9f68d126`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `97268387`
- Nhận định (không có trong báo cáo) (`c0af8101`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ad8c1273`
- Nhận định (không có trong báo cáo) (`b7a7fd75`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bff55c5d`
- Nhận định (không có trong báo cáo) (`7b8725f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b89d5cbe`
- Nhận định (không có trong báo cáo) (`d5aad42d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dedee1ab`
- Nhận định (không có trong báo cáo) (`09b9f81e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b1d53a7d`
- Nhận định (không có trong báo cáo) (`f6d1a95c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e68006c2`
- Nhận định (không có trong báo cáo) (`eada28c7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `292fee3a`
- Nhận định (không có trong báo cáo) (`894f6fb8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e2fc1b5d`
- Nhận định (không có trong báo cáo) (`4a77dd6b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `16b1963e`
- Nhận định (không có trong báo cáo) (`4cc50e4b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f69b716`
- Nhận định (không có trong báo cáo) (`5f094db1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a7e5f54b`
- Nhận định (không có trong báo cáo) (`8848521e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `abae6683`
- Nhận định (không có trong báo cáo) (`4587ca3b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1d1eed48`
- Nhận định (không có trong báo cáo) (`4993fe55`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d63331e8`
- Nhận định (không có trong báo cáo) (`cb127f89`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0fe82df0`
- Nhận định (không có trong báo cáo) (`cff8db8c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d3540b24`
- Nhận định (không có trong báo cáo) (`53404340`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d6d18109`
- Nhận định (không có trong báo cáo) (`738e404c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9ad2d685`
- Nhận định (không có trong báo cáo) (`6fbd86fb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c54aaf02`
- Nhận định (không có trong báo cáo) (`94028003`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9aa5ab6b`
- Nhận định (không có trong báo cáo) (`41281d4b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `521f90f4`
- Nhận định (không có trong báo cáo) (`a61b27d3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a02f89e7`
- Nhận định (không có trong báo cáo) (`2a37f866`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f3fe49b8`
- Nhận định (không có trong báo cáo) (`c363e11b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cd113f07`
- Nhận định (không có trong báo cáo) (`cdd76e76`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7fc10f64`
- Nhận định (không có trong báo cáo) (`694908b4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `022abf49`
- Nhận định (không có trong báo cáo) (`52b890bc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `032efc01`
- Nhận định (không có trong báo cáo) (`984e8dbe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2ae35733`
- Nhận định (không có trong báo cáo) (`4fcbf4e2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `054cd208`
- Nhận định (không có trong báo cáo) (`807b5146`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f9bb106`
- Nhận định (không có trong báo cáo) (`838b02c1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0aa751d6`
- Nhận định (không có trong báo cáo) (`88465c92`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8de7fe69`
- Nhận định (không có trong báo cáo) (`d43b6be8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5e8b009b`
- Nhận định (không có trong báo cáo) (`b6cfe2b5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1682d8d6`
- Nhận định (không có trong báo cáo) (`eb0fad64`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dcbd66d0`
- Nhận định (không có trong báo cáo) (`715bbf67`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e42099ea`
- Nhận định (không có trong báo cáo) (`1077c68a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `750f917b`
- Nhận định (không có trong báo cáo) (`191b5fab`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4ec9e851`
- Nhận định (không có trong báo cáo) (`77c833be`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `32043c9c`
- Nhận định (không có trong báo cáo) (`40c46efb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `97873e4c`
- Nhận định (không có trong báo cáo) (`889b3834`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `564bf30a`
- Nhận định (không có trong báo cáo) (`b0443c7c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `64efffac`
- Nhận định (không có trong báo cáo) (`7d8cf5c9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2b4484f9`
- Nhận định (không có trong báo cáo) (`da3fa0c5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b9495bc5`
- Nhận định (không có trong báo cáo) (`7de5c743`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3e121995`
- Nhận định (không có trong báo cáo) (`af54c97a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bd2d3041`
- Nhận định (không có trong báo cáo) (`333f93c8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b718f9ef`
- Nhận định (không có trong báo cáo) (`83067338`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9fbecdc`
- Nhận định (không có trong báo cáo) (`be7d3945`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f838092`
- Nhận định (không có trong báo cáo) (`b0dedbe8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `27e49939`
- Nhận định (không có trong báo cáo) (`11dfe448`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7968607`
- Nhận định (không có trong báo cáo) (`66108a79`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4869f6c4`
- Nhận định (không có trong báo cáo) (`96f399a9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f0f86a0`
- Nhận định (không có trong báo cáo) (`3edac878`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6d4d1a8`
- Nhận định (không có trong báo cáo) (`7edd3e65`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `97c7892c`
- Nhận định (không có trong báo cáo) (`83209045`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4fabd1cf`
- Nhận định (không có trong báo cáo) (`30bfc3db`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f54ba795`
- Nhận định (không có trong báo cáo) (`4cfe2527`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cbf4908e`
- Nhận định (không có trong báo cáo) (`d514eec0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `23636aef`
- Nhận định (không có trong báo cáo) (`57c0a57a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `66b2d225`

## Thuật ngữ đã dùng

`công nghệ thông tin`, `lỗ hổng bảo mật`, `năm tài chính`, `an ninh mạng`, `doanh nghiệp`, `nghiêm trọng`, `Có hiệu lực`, `khách hàng`, `thách thức`, `thị trường`, `hành chính`, `doanh thu`, `phân loại`, `phần cứng`, `nhập khẩu`, `phát hành`, `phân phối`, `thiết yếu`, `thiệt hại`, `bắt buộc`, `máy tính`, `nền tảng`, `phần mềm`, `thay thế`, `tác động`, `vận hành`, `danh mục`, `sản xuất`, `Quy định`, `nghĩa vụ`, `ngoại lệ`, `tài liệu`, `bảo mật`, `công cụ`, `cơ quan`, `vi phạm`, `phạm vi`, `đòi hỏi`, `rủi ro`, `yếu tố`, `Điều`

