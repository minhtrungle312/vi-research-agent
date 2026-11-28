# Các đánh giá công bố năm 2025–2026 cho thấy khoảng cách hiệu năng giữa mô hình ngôn ngữ lớn mã nguồn mở và mô hình đóng thay đổi thế nào, và kết luận có khác nhau tùy bộ đánh giá không?

*Tạo lúc 2026-11-15 07:36 UTC*

## Tóm tắt

Các nguồn không thống nhất về quy mô và hướng biến động của khoảng cách hiệu năng giữa mô hình mã nguồn mở và mô hình đóng: một số phân tích (Artificial Analysis, Epoch AI) cho thấy khoảng cách này đã nới rộng (từ 3 lên 12 điểm, hoặc khoảng tám điểm ECI, hoặc tới 26-27 điểm tùy chỉ số và thời điểm), trong khi các nguồn khác (State of AI 2025, một số so sánh Qwen/DeepSeek/Kimi) lại cho rằng khoảng cách đang thu hẹp nhanh, với mô hình mở chỉ kém vài điểm về suy luận và lập trình, thậm chí vượt trội trên một số benchmark cụ thể (ví dụ GLM-5 trên HLE w/Tools, DeepSeek-V4-Pro trên LiveCodeBench, Kimi K2.6 trên Humanity's Last Exam với công cụ). Trên các chỉ số tổng hợp như AA Intelligence Index hay GPQA Diamond, mô hình đóng (GPT-5.5, Claude Opus 4.7, Gemini) vẫn dẫn đầu rõ rệt so với mô hình mở (Kimi K2.6, DeepSeek), nhưng trên một số benchmark hẹp như lập trình (LiveCodeBench, SWE-Bench Verified) hoặc lĩnh vực chuyên biệt (y sinh, luật, quốc phòng), mô hình mở đã bắt kịp hoặc vượt qua. Nhiều nguồn cảnh báo rằng các bộ benchmark công khai có thể bị thiên lệch hoặc được tối ưu hóa chọn lọc, và sự ngang bằng trên benchmark không đồng nghĩa với hiệu năng tương đương trong môi trường sản xuất thực tế, do đó khuyến nghị đánh giá nên dựa vào thiết kế hệ thống, chi phí, độ tin cậy vận hành và mức độ phù hợp với tổ chức, thay vì chỉ dựa vào một điểm số hay vị trí xếp hạng duy nhất. Xu hướng chung được nhiều nguồn ghi nhận là nhiều tổ chức đang chuyển sang kiến trúc lai, kết hợp cả mô hình đóng và mô hình mở tùy theo nhu cầu.

## Summary

Sources disagree on the size and direction of the performance gap between open-source and closed-source LLMs: some analyses (Artificial Analysis, Epoch AI) report the gap widening (from 3 to 12 points, about eight ECI points, or up to 26-27 points depending on the index and time period), while others (State of AI 2025, some Qwen/DeepSeek/Kimi comparisons) claim the gap is narrowing rapidly, with open models trailing by only a few points in reasoning and coding, and even surpassing closed models on specific benchmarks (e.g., GLM-5 on HLE w/Tools, DeepSeek-V4-Pro on LiveCodeBench, Kimi K2.6 on Humanity's Last Exam with tools). On composite indices like the AA Intelligence Index or GPQA Diamond, closed models (GPT-5.5, Claude Opus 4.7, Gemini) remain clearly ahead of open models (Kimi K2.6, DeepSeek), but on narrower benchmarks such as coding (LiveCodeBench, SWE-Bench Verified) or specialized domains (biomedicine, law, defense), open models have caught up or taken the lead. Multiple sources warn that public benchmark suites may be biased or selectively optimized, and that parity on benchmarks does not imply equivalent production performance, recommending that evaluation instead consider system design, cost, operational reliability, and organizational fit rather than a single score or leaderboard rank. A common trend noted across sources is that many organizations are adopting hybrid architectures, combining both closed and open models depending on use case.

## Độ tin cậy tổng thể

Báo cáo trình bày **40/199 nhận định** thu được — mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có trong log lần chạy.

| Mức xác nhận | Số nhận định |
|---|---|
| Từ 3 nguồn độc lập trở lên | 0 |
| Khoảng 2 nguồn độc lập (dưới 3) | 1 |
| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 0 |
| Chỉ một nguồn | 39 |

Được xác nhận rộng nhất: #24 (≈2.0 nguồn độc lập).

"Chỉ một nguồn" không có nghĩa là sai — nghĩa là chưa có nguồn thứ hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp.

## Nhận định và bằng chứng

### Bảng xếp hạng LMSYS Chatbot Arena mô hình mã nguồn mở 2025

#### 1. Nhận định

Bảng xếp hạng Elo của LMSYS Chatbot Arena công bố tháng 5 năm 2023 dựa trên dữ liệu 27.000 lượt bình chọn ẩn danh thu thập ngoài thực tế (in the wild) trong khoảng thời gian từ 24/4 đến 22/5/2023. [5]

*EN:* The LMSYS Chatbot Arena Elo rating leaderboard released in May 2023 is based on 27K anonymous voting data collected in the wild between April 24 and May 22, 2023. [5]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 2. Nhận định

Trên bảng xếp hạng này, mô hình đứng trên tất cả các chatbot mã nguồn mở khác, ngoại trừ Vicuna-13B, có điểm Elo cao hơn PaLM 2 là 12 điểm (Vicuna 1054 so với PaLM 2 1042), mức chênh lệch gần như hòa về điểm Elo. [5]

*EN:* It ranks above all other open-source chatbots, except for Vicuna-13B, whose Elo is 12 scores higher than PaLM 2 (Vicuna 1054 vs. PaLM 2 1042), which in terms of ELO rating is nearly a virtual tie. [5]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 3. Nhận định

Các mô hình nhỏ hơn như vicuna-7B và mpt-7b-chat đạt được điểm xếp hạng cao trên bảng xếp hạng, và những mô hình nhỏ này có hiệu năng tốt khi so sánh với các mô hình lớn hơn có số tham số gấp đôi. [5]

*EN:* Several smaller models, including vicuna-7B and mpt-7b-chat, have achieved high ratings on the leaderboard, and these smaller models perform favorably when compared against larger models with doubled parameters. [5]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 4. Nhận định

Llama 4 Scout của Meta được báo cáo tạo ra hơn 2.600 token mỗi giây trên phần cứng được tối ưu hoá, khiến nó trở thành một trong những mô hình nhanh nhất tính đến giữa năm 2026 — nhanh hơn nhiều so với các mô hình suy luận tiên phong, vốn ưu tiên chất lượng câu trả lời hơn thông lượng thô. [6]

*EN:* Meta's Llama 4 Scout is reported to generate over 2,600 tokens per second on optimized hardware, making it one of the fastest models available as of mid-2026 — far faster than frontier reasoning models, which prioritize answer quality over raw throughput. [6]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 5. Nhận định

Khi so sánh hiệu năng giữa các mô hình, khuyến nghị là nên bao gồm cả các trường hợp thất bại, thời gian phản hồi và chi phí, thay vì chỉ dựa vào một vị trí duy nhất trên bảng xếp hạng. [7]

*EN:* Include failure cases, response time and cost rather than relying on a single leaderboard position. [7]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 6. Nhận định

Một kịch bản được nêu là một phòng thí nghiệm Trung Quốc vượt qua phòng thí nghiệm Mỹ đang thống trị biên giới công nghệ trên một bảng xếp hạng lớn (ví dụ LMArena/Artificial Analysis). [8]

*EN:* A Chinese lab overtakes the US lab dominated frontier on a major leaderboard (e.g. LMArena/Artificial Analysis). [8]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Chênh lệch kết quả benchmark MMLU, HumanEval và sai lệch phương pháp đánh giá

#### 7. Nhận định

Các benchmark do nhà cung cấp công bố khi ra mắt mô hình thường mang tính chọn lọc, ví dụ một mô hình được nêu bật với điểm SWE-Bench ấn tượng vì đó chính là benchmark mà phòng thí nghiệm đã tối ưu hóa hoặc là chỉ số trông ấn tượng nhất trong thông cáo báo chí. [1]

*EN:* Vendor-published launch benchmarks are often cherry-picked; for instance, a model is highlighted with impressive SWE-Bench numbers because that is the benchmark the lab optimized against, or the one that looks best in a press release. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 8. Nhận định

Quyết định giữa mô hình ngôn ngữ lớn mở và đóng không nên dựa vào điểm số benchmark hiện tại, mà phụ thuộc vào thiết kế hệ thống, mức độ trưởng thành của tổ chức và sự phù hợp dài hạn giữa hạ tầng AI với kiến trúc doanh nghiệp. [3]

*EN:* The decision between open and closed LLMs is not about today's benchmark scores but about system design, organizational maturity, and long-term alignment between the AI stack and enterprise architecture. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 9. Nhận định

Phân tích của Epoch AI cảnh báo rằng các bộ đánh giá công khai có thể làm đẹp thành tích của mô hình mở, vì các tập kiểm thử công khai dễ tối ưu hóa hơn. [4]

*EN:* Epoch AI's analysis warns that public benchmarks may flatter open models because public test sets are easier to optimize against. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 10. Nhận định

Các mô hình mở thường trông gần gũi nhất với mô hình đóng trên các bài kiểm tra sinh mã như LiveCodeBench (yêu cầu tạo lời giải cho bài toán lập trình mới), nhưng điều này không đồng nghĩa với việc thay thế một tác tử lập trình tiên phong, vì các bài kiểm tra như Terminal-Bench đòi hỏi duy trì trạng thái, dùng công cụ, kiểm tra lỗi và hoàn thành tác vụ dài hơn trong một môi trường thực tế. [4]

*EN:* Open models often look closest to closed ones on code-generation tests like LiveCodeBench, which asks a model to produce solutions to fresh programming problems, but that is not the same as replacing a frontier coding agent, since tests like Terminal-Bench require maintaining state, using tools, inspecting failures, and completing longer tasks in an environment. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 11. Nhận định

Bảng xếp hạng SWE-bench chính thức phân biệt rõ ràng giữa các hệ thống tác tử (agents, retrieval systems, multi-rollout methods, review loops) và mô hình ngôn ngữ cơ sở, với một bảng riêng chỉ dùng bash-only để so sánh mô hình nền dưới một khung hỗ trợ (scaffold) nhất quán hơn; điểm số tác tử cao hơn có thể phản ánh mô hình tốt hơn, hệ thống hỗ trợ (harness) tốt hơn, hoặc cả hai. [4]

*EN:* The official SWE-bench leaderboard explicitly distinguishes between agent systems (agents, retrieval systems, multi-rollout methods, review loops) and base language models, with a separate bash-only view to compare base models under a more consistent scaffold; a higher agent score can reflect a better model, a better harness, or both. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 12. Nhận định

Trên benchmark HLE w/Tools về tích hợp chuỗi công cụ, mô hình mã nguồn mở GLM-5 đạt 50.4% độ chính xác, vượt qua tất cả các mô hình đóng được so sánh gồm Claude Opus 4.5 (43.4%), GPT-5.2 (45.5%) và Gemini 3 Pro (45.8%). [9]

*EN:* On the HLE w/Tools benchmark for tool-chain integration, the open-source model GLM-5 achieved 50.4% accuracy, surpassing all compared closed-source models including Claude Opus 4.5 (43.4%), GPT-5.2 (45.5%), and Gemini 3 Pro (45.8%). [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Khoảng cách hiệu năng LLM mã nguồn mở và mã nguồn đóng 2025

#### 13. Nhận định

Về nguồn gốc chỉ số, có sự không thống nhất giữa các nguồn: một nguồn nêu Artificial Analysis Intelligence Index có mức trần là 57, với ba mô hình đóng (Claude Opus 4.7, Gemini 3.1 Pro Preview, GPT-5.5) nằm trong dải điểm này, trong khi bốn mô hình mở phát hành từ tháng 2 đến tháng 4 năm 2026 đạt từ 50 điểm trở lên trên cùng chỉ số; một nguồn khác lại nói chỉ số Artificial Analysis Intelligence Index v5.0 kết hợp 9 bài đánh giá gồm AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 (Hard Subset), và Terminal-Bench-Science 0.1. [1][2]

*EN:* On the composition of the index, sources disagree: one source states the Artificial Analysis Intelligence Index sits at a ceiling of 57, with three closed models (Claude Opus 4.7, Gemini 3.1 Pro Preview, GPT-5.5) landing in that band, while four open-weight models released between February and April 2026 score 50 or above on the same index; another source states the Artificial Analysis Intelligence Index v5.0 incorporates 9 evaluations: AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 (Hard Subset), and Terminal-Bench-Science 0.1. [1][2]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 14. Nhận định

Trên chỉ số tổng hợp AA Intelligence Index, GPT-5.5 dẫn đầu với khoảng 60 điểm, theo sau là Claude Opus 4.7 với 57 điểm, và không mô hình mở nào gần đạt mức này trên toàn bộ chỉ số; khoảng cách 6 điểm giữa GPT-5.5 và Kimi K2.6 (60 so với 54) được cho là có ý nghĩa trên một benchmark tổng hợp mười bài đánh giá khó. [1]

*EN:* On the composite AA Intelligence Index, GPT-5.5 leads at around 60, followed by Claude Opus 4.7 at 57, and no open-weight model is close on the full index; the 6-point gap between GPT-5.5 and Kimi K2.6 (60 versus 54) is described as meaningful on a benchmark that aggregates ten demanding evaluations. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 15. Nhận định

Trong ngắn hạn, các mô hình mã nguồn mở sẽ tiếp tục thu hẹp khoảng cách hiệu năng với mô hình đóng trong các tác vụ tổng quát. [3]

*EN:* In the short term, open-source models will continue to narrow the performance gap with closed models in general tasks. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 16. Nhận định

Trong các lĩnh vực chuyên biệt như y sinh, luật và quốc phòng, mô hình mã nguồn mở đã dẫn đầu vì hiệu năng không chỉ được đo bằng tốc độ xử lý token mà còn bởi mức độ phù hợp với các ràng buộc của tổ chức. [3]

*EN:* In niche verticals such as biomedicine, law, and defense, open-source models are already leading, because performance is not only about tokens per second but about how well a system fits institutional constraints. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 17. Nhận định

Các mô hình đóng như GPT-4 và Claude 3 vẫn duy trì hiệu năng vượt trội trên nhiều tác vụ tổng quát, nhờ tính ổn định, bảo mật theo SLA của nhà cung cấp, và khả năng tích hợp dễ dàng vào các luồng công việc hiện có qua API. [3]

*EN:* Closed models such as GPT-4 and Claude 3 offer remarkable performance across a wide range of general tasks, being stable, secure in terms of vendor SLAs, and easy to integrate into existing workflows via API. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 18. Nhận định

Xét trên các khía cạnh lập trình, tác tử, suy luận, chi phí, quyền riêng tư và triển khai, kết quả so sánh giữa mô hình mở và mô hình đóng thay đổi tuỳ theo loại công việc và bộ đánh giá được sử dụng. [4]

*EN:* Across coding, agents, reasoning, cost, privacy, and deployment, the open-closed comparison changes with the work and the evaluation. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Báo cáo State of AI 2025 về thu hẹp khoảng cách mô hình mở - đóng

#### 19. Nhận định

Một năm trước, các mô hình trọng số mở tốt nhất chỉ đạt điểm số ở mức thấp của hàng ba mươi, và câu chuyện về năng lực đã thay đổi nhanh hơn tốc độ mà hầu hết các đội ngũ cập nhật quyết định hạ tầng của mình. [1]

*EN:* A year ago, the best open-weight models were scoring in the low 30s, and the capability story has changed faster than most teams have updated their infrastructure decisions. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 20. Nhận định

Về dài hạn, việc sử dụng LLM trong doanh nghiệp sẽ mang tính mô-đun, trong đó các nhà phát triển lắp ghép năng lực từ nhiều nguồn khác nhau gồm mô hình nền tảng, các bộ điều hợp (adapters), thành phần RAG, bộ nhớ lưu trữ và các bộ lọc hậu xử lý, thay vì coi mô hình nền tảng là một khối đơn nhất. [3]

*EN:* Longer term, the future of enterprise LLM usage is modular, with developers assembling capabilities from multiple sources: base models, adapters, RAG components, memory stores, and post-processing filters. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 21. Nhận định

Theo phân tích ngày 29/5/2026 của Epoch AI, các mô hình trọng số mở tốt nhất đã tụt hậu so với mô hình đóng tiên phong trung bình bốn tháng kể từ tháng 1/2026, tương đương khoảng cách trung bình tám điểm trên chỉ số ECI tổng hợp. [4]

*EN:* In a May 29, 2026 analysis, Epoch AI estimated that the best open-weight models had lagged the closed frontier by an average of four months since January 2026, equivalent to an average eight-point gap on its composite ECI. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 22. Nhận định

Đánh giá kỹ thuật cho thấy xu hướng rõ ràng là các mô hình mã nguồn mở đang thu hẹp khoảng cách năng lực với các mô hình đóng thông qua đổi mới kiến trúc và tối ưu hóa kỹ thuật. [9]

*EN:* The technical evaluation reveals a clear trajectory: open-source models are closing the capability gap with closed-source counterparts through architectural innovation and engineering optimization. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 23. Nhận định

Trong khi các phòng thí nghiệm như Qwen xây dựng mô hình cho các trường hợp sử dụng cụ thể, các phòng thí nghiệm tiên phong khác đang xây dựng những mô hình có khả năng hoạt động tương đương mô hình đóng như ChatGPT hay Gemini nhưng với chi phí chỉ bằng một phần nhỏ. [10]

*EN:* While labs like Qwen build models for specific use cases, other frontier labs are building capable models that perform like proprietary models (think ChatGPT or Gemini) at a fraction of the cost. [10]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 24. Nhận định

Sau 12 tháng, OpenAI vẫn dẫn đầu nhưng nhóm bám đuổi đã thu hẹp khoảng cách nhanh chóng; các mô hình DeepSeek, Qwen và Kimi của Trung Quốc chỉ kém vài điểm về suy luận và lập trình, giúp các mô hình trọng số mở trở thành lựa chọn thay thế đáng tin cậy. [8][11]

*EN:* 12 months on, OpenAI still leads, but the pack has closed in fast; China's DeepSeek, Qwen, and Kimi sit within a few points on reasoning and coding, making open-weight models credible alternatives. [8][11]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Chỉ số chất lượng AI của Artificial Analysis: mô hình mở so với độc quyền

#### 25. Nhận định

Theo bài viết trên Trending Topics, trước đây khoảng cách giữa mô hình độc quyền tốt nhất và mô hình mở tốt nhất trên chỉ số của Artificial Analysis là 3 điểm, nhưng đã nới rộng lên 12 điểm sau khi chỉ số này chuyển sang dựa chủ yếu vào dữ liệu kiểm tra riêng tư, khiến các mô hình có trọng số mở, đặc biệt từ Trung Quốc, tụt hạng mạnh. [14]

*EN:* According to the Trending Topics article, the gap between the best proprietary model and the best open model on Artificial Analysis's index previously stood at 3 points but widened to 12 points after the index shifted to rely mostly on private test data, causing open-weight models, especially from China, to slide sharply. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 26. Nhận định

Khoảng 60% chỉ số hiện nay dựa vào các bộ kiểm tra riêng tư hoặc các câu trả lời được giữ kín, nhằm ngăn mô hình đơn thuần được huấn luyện sẵn trên các câu hỏi kiểm tra đã biết. [14]

*EN:* About 60 percent of the index now relies on private test sets or held-out answers, which is meant to prevent models from simply being trained on known test questions. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 27. Nhận định

Mô hình mã nguồn mở có trọng số đã phát hành tốt nhất hiện kém mô hình dẫn đầu 26 điểm; ngay cả mô hình nhỏ, giá rẻ Claude Haiku 5.5 của Anthropic, đạt 36 điểm, cũng vượt qua mọi mô hình mở đã phát hành trọng số. [14]

*EN:* The best open-weight model with already-released weights now sits 26 points behind the leader; even Anthropic's small, inexpensive Claude Haiku 5.5, with 36 points, beats every open model with released weights. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 28. Nhận định

Theo bài viết The state of open source AI models in 2025 của Red Hat Developer, hai mô hình đạt điểm trí tuệ cao nhất là Kimi K2 của Moonshot AI và gpt-oss của OpenAI. [10]

*EN:* According to Red Hat Developer's article The state of open source AI models in 2025, the two models with the highest intelligence score are Kimi K2 from Moonshot AI and gpt-oss from OpenAI. [10]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### So sánh hiệu năng Llama, DeepSeek, Qwen với GPT-5, Claude, Gemini

#### 29. Nhận định

Trong một thử nghiệm đối đầu trực tiếp trên tác vụ điều phối quy trình làm việc FlowGraph, Claude Opus 4.7 đạt 91/100 điểm so với 68/100 của Kimi K2.6, với khoảng cách tập trung ở xử lý lease, lập lịch xuyên nhiều lượt chạy và truyền trực tuyến SSE trực tiếp; điều này cho thấy benchmark chỉ đo những gì các phòng thí nghiệm chọn kiểm tra, còn độ tin cậy vận hành thực tế bộc lộ ở những phần không nằm trong bài kiểm tra. [1]

*EN:* In one head-to-head comparison on a FlowGraph workflow orchestration task, Opus 4.7 scored 91/100 versus Kimi K2.6’s 68/100, with the gap concentrated in lease handling, cross-run scheduling, and live SSE streaming; this shows that benchmarks measure what labs choose to test, while production reliability shows up in the parts that were not on the test. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 30. Nhận định

Kimi K2.6, mô hình MoE 1 nghìn tỷ tham số do Moonshot AI phát hành ngày 20/4/2026, đạt 54 điểm trên AA Intelligence Index — cao nhất trong số các mô hình mở trọng số; mô hình này đạt 80,2% trên SWE-Bench Verified (trong vòng 2 điểm so với Claude Opus 4.7), ngang bằng GPT-5.5 với chi phí chỉ bằng một phần nhỏ trên SWE-Bench Pro (58,6%), và dẫn đầu mọi mô hình trong bảng so sánh, kể cả GPT-5.4, trên Humanity’s Last Exam với công cụ (54,0%). [1]

*EN:* Kimi-K2.6, a 1-trillion-parameter MoE model released April 20, 2026 by Moonshot AI, scores 54 on the AA Intelligence Index — the highest among open-weight models; it scores 80.2% on SWE-Bench Verified (within 2 points of Claude Opus 4.7), ties GPT-5.5 at a fraction of the cost on SWE-Bench Pro (58.6%), and leads every model in the comparison including GPT-5.4 on Humanity’s Last Exam with tools (54.0%). [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 31. Nhận định

DeepSeek-V4-Pro, phát hành ngày 24/4/2026, mang cửa sổ ngữ cảnh 1 triệu token với giá 3,48 USD/triệu token đầu ra — rẻ hơn 7 lần so với Claude Opus 4.7; mô hình này đạt 80,6% trên SWE-Bench Verified (trong vòng 1,5 điểm so với Opus), 90,1% trên GPQA Diamond, và dẫn đầu mọi mô hình mở trên LiveCodeBench với 93,5%. [1]

*EN:* DeepSeek-V4-Pro, released April 24, 2026, brings a 1M token context window at $3.48/M output — 7x cheaper than Claude Opus 4.7; it scores 80.6% on SWE-Bench Verified (within 1.5 points of Opus), 90.1% on GPQA Diamond, and leads all open models on LiveCodeBench at 93.5%. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 32. Nhận định

Một báo cáo đánh giá kỹ thuật LLM mới nhất so sánh có hệ thống các mô hình mã nguồn mở và mã nguồn đóng thông qua bốn benchmark chính, bao gồm tạo mã, tích hợp chuỗi công cụ, tương tác trình duyệt và vận hành terminal. [9]

*EN:* The latest LLM technical evaluation report systematically compares open-source and closed-source models through four key benchmarks covering code generation, toolchain integration, browser interaction, and terminal operation. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 33. Nhận định

Khi giới hạn phân tích chỉ xét các mô hình mở của Trung Quốc, kết quả cơ bản giống với phân tích tổng thể, chỉ với một vài ngoại lệ, tính ngược về thời điểm Llama 3.1 (tháng 7 năm 2024), nhưng trước mốc đó khoảng cách lớn hơn đáng kể trong phân tích chỉ-Trung Quốc. [12]

*EN:* The results are basically the same, with only a few exceptions, back to Llama 3.1 (in July 2024), but before this the gap is notably larger in the Chinese-only analysis. [12]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 34. Nhận định

Qwen2.5-72B đạt mức gần ngang bằng GPT-4o dù chỉ có số tham số bằng một phần sáu so với mức 405B, và được huấn luyện trước trên 18 nghìn tỷ token. [13]

*EN:* Qwen2.5-72B landed within striking distance of GPT-4o at a sixth of the 405B parameter count, pre-trained on 18T tokens. [13]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### So sánh mô hình ngôn ngữ lớn mã nguồn mở và đóng 2025-2026

#### 35. Nhận định

Trên bài kiểm tra lý luận thuần túy GPQA Diamond, mô hình đóng vẫn giữ lợi thế rõ rệt so với mô hình mở, với GPT-5.5 đạt 93,18% so với Kimi K2.6 đạt 89,14%, thể hiện sự chênh lệch năng lực trong các tác vụ lý luận khoa học và chuyên ngành. [1]

*EN:* On the pure reasoning test GPQA Diamond, closed models retain a clear advantage over open models, with GPT-5.5 scoring 93.18% versus Kimi K2.6 at 89.14%, reflecting a capability gap in scientific and specialized reasoning tasks. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 36. Nhận định

Trên SWE-Bench Pro, một phiên bản khó hơn của bộ đánh giá SWE-Bench tiêu chuẩn, Claude Opus 4.7 dẫn đầu với 64,3%, trong khi mô hình mở gần nhất là Kimi K2.6 đạt 58,6%, ngang bằng GPT-5.5, cho thấy Opus vẫn giữ lợi thế khoảng 6 điểm. [1]

*EN:* On SWE-Bench Pro, a harder version of the standard SWE-Bench benchmark, Claude Opus 4.7 leads at 64.3%, while the closest open-weight model Kimi K2.6 scores 58.6%, tied with GPT-5.5, showing Opus still holds a roughly 6-point edge. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 37. Nhận định

Cuộc tranh luận giữa mô hình ngôn ngữ lớn mã nguồn mở và mã nguồn đóng không còn mang tính ý thức hệ mà đã chuyển sang khía cạnh vận hành, trong đó việc lựa chọn mô hình chính là lựa chọn kiến trúc hệ thống đối với doanh nghiệp. [3]

*EN:* The open versus closed large language model debate is no longer ideological but operational, with enterprises learning that model selection is architecture. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 38. Nhận định

Nhiều tổ chức đang áp dụng kiến trúc lai, tích hợp mô hình đóng cho các năng lực tổng quát trong khi kết hợp thêm thành phần mã nguồn mở cho các ứng dụng nhạy cảm, rủi ro cao hoặc chuyên biệt theo miền. [3]

*EN:* Many organizations are adopting hybrid architectures, integrating closed models for generalized capabilities while layering open-source components for sensitive, high-risk, or domain-specific applications. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 39. Nhận định

Trên bảng xếp hạng Intelligence Index, chỉ số tổng hợp về suy luận và kiến thức rộng, mô hình mở tốt nhất là DeepSeek V4.1 Flash 1017 (Max) đạt 32,6 điểm, trong khi mô hình đóng tốt nhất là Gemini 4 Carbon (High) đạt 60,0 điểm, tạo ra khoảng cách 27,4 điểm. [4]

*EN:* On the Intelligence Index, a composite measure of broad reasoning and knowledge, the best open model DeepSeek V4.1 Flash 1017 (Max) scores 32.6 while the best proprietary model Gemini 4 Carbon (High) scores 60.0, creating a 27.4-point gap. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 40. Nhận định

Sự ngang bằng trên bộ đánh giá công khai không chứng minh sự ngang bằng trong môi trường sản xuất hay tính ưu việt nhân quả, vì độ tin cậy, xử lý ngữ cảnh, đa phương thức và kiểm soát an toàn nằm ngoài phạm vi của một điểm số duy nhất. [4]

*EN:* Near-parity on a benchmark does not mean interchangeable products, since reliability, context handling, multimodality, and safety controls all sit outside a single score. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

## Các điểm nguồn không thống nhất

- **kết luận ngược nhau** — Bên A cho rằng khoảng cách giữa mô hình mở và đóng nhỏ nhất vào khoảng tháng 1/2025 (DeepSeek R1) và sau đó ngày càng nới rộng, trong khi bên B nhận định khoảng cách đạt đỉnh vào tháng 12/2024 (DeepSeek V3) và sau đó đã thu hẹp lại. _(2 cặp nguồn)_
  - [12]: We also find that the gap was smallest around the time of DeepSeek R1, in Jan 2025, and since then the gap has been growing.
  - https://yaroslavvb.github.io/artificial-analysis-oss-lag: The gap peaked near 10 months around DeepSeek V3 (Dec 2024) and has since tightened to ~2–3.5 months as DeepSeek, Kimi, Z AI and MiniMax began shipping close behind the frontier
  - [6]: Open-weight models like DeepSeek V4 and Qwen3.7 Max have closed most of the quality gap while costing a fraction as much per token.

- **số liệu lệch nhau** — Bên A ước tính độ trễ hiệu năng giữa mô hình mở và đóng đã thu hẹp còn khoảng 12-16 tháng, trong khi bên B cho biết khoảng cách đã thu hẹp xuống còn khoảng 2-3,5 tháng.
  - https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed: Expert surveys estimate the **open-to-closed performance lag has shrunk to ~12–**[**16 months**](https://www.aclu.org/news/privacy-technology/open-source-llms), down from **24+ months in early 2023**
  - https://yaroslavvb.github.io/artificial-analysis-oss-lag: The gap peaked near 10 months around DeepSeek V3 (Dec 2024) and has since tightened to ~2–3.5 months as DeepSeek, Kimi, Z AI and MiniMax began shipping close behind the frontier

- **số liệu lệch nhau** — Bên A nói Artificial Analysis Intelligence Index tổng hợp mười bài đánh giá (ở câu sau trong cùng bài viết hoặc ngụ ý), trong khi bên B nói chỉ số này (v5.0) kết hợp 9 bài đánh giá.
  - [1]: The Artificial Analysis Intelligence Index sits at a ceiling of 57. Three frontier models — Claude Opus 4.7, Gemini 3.1 Pro Preview, and GPT-5.5 — all land in that band. Meanwhile, four open-weight models released between February and April 2026 now score 50 or above on the same index.
  - [2]: Artificial Analysis Intelligence Index v5.0 incorporates 9 evaluations: AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 (Hard Subset), and Terminal-Bench-Science 0.1

## Nhận định khác chưa đưa vào thân bài

157 nhận định dưới đây có bằng chứng nhưng không được viết thành câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần kiểm thêm, không phải kết luận.

**Khoảng cách hiệu năng LLM mã nguồn mở và mã nguồn đóng 2025**

- Trên bài kiểm tra Terminal-Bench 2.1 (công việc dài hạn trong môi trường terminal), mô hình mở đạt 84% so với 91% của mô hình đóng, khoảng cách là 7 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên bài kiểm tra SciCode (lập trình khoa học), mô hình mở đạt 61% so với 67% của mô hình đóng, khoảng cách là 6 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên bài kiểm tra AA-LCR (suy luận ngữ cảnh dài), mô hình mở đạt 88%, vượt qua mức 86% của mô hình đóng với khoảng cách +2 nghiêng về phía mô hình mở. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên bài kiểm tra GPQA Diamond (suy luận khoa học cấp độ sau đại học), mô hình mở đạt 93% so với 96% của mô hình đóng, khoảng cách chỉ là 3 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên benchmark SWE-bench về sinh mã, mô hình mã nguồn mở GLM-5 đạt 77.8% độ chính xác, trong khi các mô hình đóng dẫn đầu là Claude Opus 4.5 (80.9%) và GPT-5.2 (80.0%), cho thấy khoảng cách hiệu năng đã thu hẹp xuống dưới 3%. — EEC 1.0 ⚠, 1 nguồn: [1](https://intl.cloud.baidu.com/article/8746387)
- Dù mô hình mã nguồn mở tiến bộ, các mô hình đóng vẫn duy trì lợi thế nhờ quy mô tính toán lớn với kiến trúc 1.8 nghìn tỷ tham số và cụm huấn luyện 512 GPU A100, đặc biệt hiệu quả trong các tác vụ suy luận toàn cục như chứng minh toán học. — EEC 1.0 ⚠, 1 nguồn: [1](https://intl.cloud.baidu.com/article/8746387)
- Các mô hình đóng có lợi thế từ hiệu ứng bánh đà dữ liệu, liên tục cải thiện thông qua dữ liệu hành vi người dùng tích hợp từ công cụ tìm kiếm và năng suất, tạo ra hàng trăm triệu mẫu huấn luyện mà mô hình mã nguồn mở khó sao chép. — EEC 1.0 ⚠, 1 nguồn: [1](https://intl.cloud.baidu.com/article/8746387)
- Tính đến thời điểm phân tích, trên các bộ đánh giá riêng tư (private benchmarks), mô hình mã nguồn mở chậm hơn khoảng 8-10 tháng so với mô hình đóng tiên tiến nhất, còn trên các bộ đánh giá công khai thì khoảng cách là khoảng 4-6 tháng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Khoảng cách hiệu năng giữa mô hình mở và mô hình đóng đạt mức nhỏ nhất vào khoảng thời gian ra mắt DeepSeek R1 (tháng 1 năm 2025), và kể từ đó khoảng cách này đang gia tăng trở lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Phân tích dựa trên 17 bộ đánh giá được chọn lọc (8 riêng tư, 9 công khai, khoảng 110 điểm dữ liệu) đo lường nhiều khả năng khác nhau của mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Mô hình mã nguồn mở Kimi K2 đạt hoặc vượt các mô hình đóng (proprietary) và trả phí trên một số bộ đánh giá nhất định. — EEC 1.0 ⚠, 1 nguồn: [1](https://developers.redhat.com/articles/2026/01/07/state-open-source-ai-models-2025)
- Khoảng cách giữa mô hình mã nguồn mở và đóng thay đổi theo chu kỳ: đầu mỗi kỷ nguyên, phòng thí nghiệm tiên phong tạo ra bước nhảy vọt, sau đó các bên khác sao chép và thu hẹp khoảng cách. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Xu hướng rõ ràng là qua mỗi thế hệ, thời gian để mô hình mã nguồn mở bắt kịp mô hình đóng đầu tiên của kỷ nguyên đó giảm đi một nửa. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Trong kỷ nguyên 1 (Early scaling), Llama-2-70B có điểm tổng hợp 39.9 so với 75.7 của GPT-3.5 Turbo, tạo ra khoảng cách 35.8 điểm; phải đến tháng 7/2024 Llama-3.1-405B mới đạt 86 điểm để thu hẹp khoảng cách với GPT-3.5 Turbo. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- DeepSeek V3 đã bắt kịp khả năng của GPT-4o vào tháng 12/2024 với điểm số lần lượt là 95.5 và 94.1. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Trong kỷ nguyên 2 (Reasoning), khoảng cách ban đầu giữa mô hình mở và đóng chỉ là 12.1 điểm, nhỏ hơn nhiều so với 35.8 điểm ở kỷ nguyên trước, nhờ sự xuất hiện của DeepSeek R1. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Điểm kiểm tra R1-0528 đã thu hẹp khoảng cách ban đầu của kỷ nguyên 2 vào tháng 5/2025 với điểm số 78, mất 8.5 tháng để lấp khoảng cách 12.1 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Trong kỷ nguyên 3 (Agentic), khoảng cách được thu hẹp nhanh hơn bất kỳ kỷ nguyên nào trước đó: Kimi K2.6 vượt Opus 4.5 trong 4.8 tháng và GLM-5.2 vượt GPT-5.2 trong 6 tháng. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Các mô hình mã nguồn mở như DeepSeek V4 và Qwen3.7 Max đã thu hẹp phần lớn khoảng cách chất lượng so với các mô hình đóng tiên phong, đồng thời có chi phí mỗi token chỉ bằng một phần nhỏ. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- DeepSeek V4 Pro đạt điểm SWE-bench Verified khoảng 80%, nằm trong khoảng cách bám sát các mô hình đóng tiên phong, nhưng chi phí thấp hơn khoảng 30–35 lần cho mỗi triệu token. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Đối với các bài toán khó nhất, các mô hình đóng tiên phong vẫn giữ được lợi thế đo lường được so với mô hình mở. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Vào cuối năm 2026, các mô hình ngôn ngữ lớn được so sánh bao gồm cả GPT, Claude, Gemini (mô hình đóng) lẫn Mistral, Llama, DeepSeek và Qwen (mô hình mở), và không có một mô hình nào thắng tuyệt đối mà phụ thuộc vào tác vụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Việc lượng tử hóa, câu lệnh gợi ý và tài nguyên tính toán có sẵn có thể thay đổi kết quả đánh giá; điểm số được báo cáo cho một cấu hình khác không phải là thước đo cho cấu hình của người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Thuật ngữ 'open-weight' (trọng số mở) không tự động đồng nghĩa với việc sử dụng không giới hạn, minh bạch hoàn toàn về dữ liệu huấn luyện hay tuân thủ pháp lý. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Khoảng cách hiệu năng giữa mô hình mã nguồn mở tốt nhất và mô hình đóng đạt đỉnh gần 10 tháng vào khoảng thời gian DeepSeek V3 ra mắt (tháng 12/2024), sau đó đã thu hẹp xuống còn khoảng 2–3,5 tháng khi các nhà phát triển như DeepSeek, Kimi, Z AI và MiniMax bắt đầu phát hành mô hình sát với đường biên công nghệ. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Trên benchmark FrontierCode 2.0, mô hình trọng số mở đạt điểm cao nhất là DeepSeek V4.1 Flash 1017 với 28%, kém mô hình dẫn đầu 18 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Trên benchmark Terminal-Bench-Science, mô hình trọng số mở tốt nhất chưa phát hành trọng số đạt 34%, còn mô hình đã phát hành trọng số tốt nhất chỉ đạt 13%, và hầu hết các mô hình trọng số mở được kiểm tra đều dưới 10%. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Trên benchmark CritPt v2 (tập con khó gồm 40 câu hỏi), mô hình trọng số mở đạt điểm cao nhất là Kimi K3.1 Pro với 45%. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- OpenAI vẫn đứng đầu hầu hết các bảng xếp hạng, nhưng các mô hình của DeepMind duy trì vị trí đó lâu hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025)
- Các mô hình đóng vẫn dẫn đầu trên các benchmark tổng hợp, đặc biệt trong suy luận tổng quát và tác vụ nhiều bước; ví dụ, các mô hình lớp GPT-4 đạt tỷ lệ vượt qua hơn 90% trên các benchmark lập trình kiểu HumanEval. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Khoảng cách hiệu năng giữa mô hình mở và mô hình đóng đã thu hẹp xuống còn khoảng 12–16 tháng, giảm so với mức hơn 24 tháng vào đầu năm 2023 theo các khảo sát chuyên gia. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Thay vì chạy theo một benchmark duy nhất để xác định mô hình tốt nhất, hệ sinh thái đang phân mảnh thành các hệ thống tối ưu theo từng lĩnh vực chuyên biệt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- API mã nguồn đóng có chi phí trung bình khoảng 10 USD/triệu token đầu vào và 30 USD/triệu token đầu ra, trong khi LLM mã nguồn mở tương đương chỉ tốn khoảng 0,60–0,70 USD/triệu token, tạo ra chênh lệch chi phí gấp khoảng 10 lần cho hiệu năng gần tiệm cận frontier. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Chất lượng mô hình mã nguồn mở có sự khác biệt; không phải tất cả đều đạt mức hiệu năng của các mô hình đóng hàng đầu, dù một số có thể cạnh tranh được. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Theo bảng so sánh, hiệu năng của LLM mã nguồn mở thay đổi tùy mô hình (một số thuộc nhóm hàng đầu, một số mang tính thử nghiệm), trong khi LLM mã nguồn đóng nhìn chung thuộc nhóm hàng đầu và được tối ưu hóa cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Các mô hình mã nguồn mở đang san bằng khoảng cách, cho phép các startup, nhà nghiên cứu và tổ chức có ngân sách nhỏ hơn tham gia vào phát triển AI tiên tiến. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Khoảng cách ECI trung bình giữa mô hình mở và mô hình đóng là 8 điểm, tương đương khoảng cách giữa GPT-5 và GPT-5.5. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/data-insights/open-closed-eci-gap)
- Chỉ số Trí tuệ (Intelligence Index) phiên bản 5.0 của Artificial Analysis tích hợp 9 bộ đánh giá khác nhau bao gồm AA-Briefcase, AutomationBench-AA, Terminal-Bench, FrontierCode, AA-Omniscience, GDP.pdf, HLE-Diamond, CritPt v2 và Terminal-Bench-Science. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Trên các benchmark hiện tại, GPT-4o và Claude 3.5 Opus dẫn đầu về suy luận tổng quát (MMLU 87-90%), trong khi DeepSeek-R1 và OpenAI o3 dẫn đầu về suy luận toán học (MATH trên 90%). Code Llama và DeepSeek Coder dẫn đầu trong số các mô hình mã nguồn mở về code (HumanEval 70-85%), còn Llama 3 405B là mô hình mã nguồn mở đa dụng hàng đầu (MMLU khoảng 86%). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Llama 3 405B thu hẹp khoảng cách với các mô hình đóng nhưng vẫn chưa theo kịp chúng ở những tác vụ suy luận khó nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Các mô hình suy luận như o3 và DeepSeek-R1 thống trị MATH và GPQA nhưng có thể không dẫn đầu trên các benchmark hội thoại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Đối với tác vụ lập trình, cần xem xét điểm HumanEval và SWE-bench nhưng cũng phải kiểm thử trên codebase thực tế của dự án. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Đối với tác vụ viết lách, nên tham khảo EQBench Creative Writing và WritingBench để đánh giá phong cách và sự sáng tạo, đồng thời kiểm thử theo yêu cầu viết cụ thể. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Mô hình mở tốt nhất chỉ kém mô hình đóng dẫn đầu 3 điểm trên bảng xếp hạng, với chi phí bằng 60%, và khoảng cách này được thiết lập lại sau mỗi chu kỳ phát hành. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Mô hình đóng xử lý được các tác vụ kéo dài 8-12 giờ, trong khi mô hình mở cần thêm khoảng bốn tháng để đạt mức tương đương. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Trong công việc agent trên terminal, K3 đạt 88.3 so với 88.8 của Sol trên Terminal-Bench 2.1; K3 thắng Program Bench, SpreadsheetBench 2 và BrowseComp nhưng thua FrontierSWE với 81.2 so với 86.6 của Fable 5. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Chi phí suy luận đã giảm khoảng 60 lần trong 45 tháng đối với mô hình GPT-4-class rẻ nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Tám trong mười mô hình hàng đầu theo khối lượng token trên OpenRouter tháng 8/2026 là mô hình trọng số mở, trong đó bảy mô hình do Trung Quốc xây dựng. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Mô hình đóng vẫn dẫn trước ở một số tác vụ cụ thể như Fable 5 hơn K3 92 Elo trên GDPval-AA v2, và Gemini 3.1 Pro đạt 89% so với 41% của DeepSeek V4-Pro trong truy xuất đa kim 1 triệu token. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Khoảng cách hiệu năng (capability spread) giữa mô hình đóng và mô hình mở tốt nhất trên các bộ benchmark đã liên tục thu hẹp trong hai năm qua. — EEC 1.0 ⚠, 1 nguồn: [1](https://davefriedman.substack.com/p/closed-source-vs-open-source-ai-a)
- Khoảng cách hiệu năng chưa hoàn toàn biến mất: các mô hình tiên phong vẫn dẫn đầu ở những tác vụ khó nhất như lập trình agentic phức tạp, chuỗi công cụ nhiều bước và quy trình dài hạn đòi hỏi độ tin cậy cao, nhưng danh sách các tác vụ mà chúng dẫn đầu có ý nghĩa đang ngắn lại mỗi quý. — EEC 1.0 ⚠, 1 nguồn: [1](https://davefriedman.substack.com/p/closed-source-vs-open-source-ai-a)

**Bảng xếp hạng LMSYS Chatbot Arena mô hình mã nguồn mở 2025**

- Hệ sinh thái mã nguồn mở (open-weights) của Trung Quốc đã vượt qua Meta, với Qwen hiện chiếm 40% tổng số bản fine-tune mới trên Hugging Face. — EEC 1.0 ⚠, 1 nguồn: [1](https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025)
- Bảng xếp hạng Chatbot Arena sử dụng hệ thống đánh giá Elo dựa trên bình chọn LLM-as-a-judge, kết hợp với chỉ số Model Intelligence Index (MII) và benchmark ARC-AGI-2 để đo lường hiệu năng các mô hình ngôn ngữ lớn. — EEC 1.0 ⚠, 1 nguồn: [1](https://openlm.ai/chatbot-arena)
- Chỉ số MII (Model Intelligence Index) được tính bằng cách kết hợp điểm Arena Elo và Agent Intelligence, trong đó Agent Intelligence được chấm trên các quy trình làm việc nhiều bước thực tế và tác vụ lập trình. — EEC 1.0 ⚠, 1 nguồn: [1](https://openlm.ai/chatbot-arena)
- Bảng xếp hạng phân loại các mô hình theo tổ chức phát triển và loại giấy phép (license), đồng thời cung cấp các cột điểm riêng cho Coding, Vision, Arena Elo, MII và ARC-AGI. — EEC 1.0 ⚠, 1 nguồn: [1](https://openlm.ai/chatbot-arena)
- Chatbot Arena đo lường sở thích thực tế của con người trong hội thoại mở thông qua bỏ phiếu ẩn danh, nhưng cử tri có xu hướng thiên về người nói tiếng Anh am hiểu công nghệ và có thể ưu tiên câu trả lời nghe tự tin hơn là chính xác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Trên LMArena Frontend Code Arena, K3 ra mắt ở vị trí dẫn đầu với 1679 Elo, vượt trội ở sáu trong bảy lĩnh vực frontend, cùng với lập trình, tuân thủ chỉ dẫn và kiến thức chung. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Tháng 8 là tháng đầu tiên một mô hình mở dẫn đầu OpenRouter về số lượng yêu cầu, khi DeepSeek vượt qua Google vào ngày 3/8 sau 51 tuần Google giữ vị trí số một. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Bảng xếp hạng công khai của Chatbot Arena chỉ bao gồm các mô hình mà bên thứ ba có thể tiếp cận được, cụ thể là mô hình có trọng số mở, hoặc khả dụng qua API công khai, hoặc khả dụng dưới dạng dịch vụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2024-03-01-policy)
- LMSYS hợp tác với các nhà cung cấp mô hình mã nguồn mở và thương mại để đưa các mô hình mới nhất của họ đến cộng đồng nhằm thử nghiệm xem trước trước khi phát hành chính thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2024-03-01-policy)

**Báo cáo State of AI 2025 về thu hẹp khoảng cách mô hình mở - đóng**

- Mỹ vẫn giữ vị trí tiên phong nhưng Trung Quốc hiện là đối thủ số 2 đáng tin cậy và phổ biến trong lĩnh vực AI. — EEC 1.0 ⚠, 1 nguồn: [1](https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025)
- Khoảng cách hiệu năng giữa các mô hình thu hẹp lại khi mọi bên đều sao chép cùng một công thức huấn luyện mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025)
- Báo cáo State of AI 2025 nhận định các mô hình mở đã cải thiện nhanh chóng và hệ sinh thái mã nguồn mở trọng số của Trung Quốc tăng trưởng mạnh, nhưng các mô hình hàng đầu vẫn là mô hình đóng và tiếp tục nới rộng lợi thế về năng lực trên mỗi đô la chi phí. — EEC 1.0 ⚠, 1 nguồn: [1](https://assets.super.so/048fab74-79c2-43a2-b1e2-8d7c5a1cfdd1/files/ae3beb5c-1821-4acf-b26c-f08c966ed360/state_of_ai_report_-_2025_online.pdf)
- Báo cáo State of AI 2025 ghi nhận năm 2025 là thời điểm cạnh tranh giữa các mô hình mã nguồn mở trở nên gay gắt hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.stateof.ai/2025)
- Trong giai đoạn 2023–2024, mô hình đóng chiếm khoảng 80–90% thị phần sử dụng, nhưng sự thống trị này đang bị xói mòn khi khối lượng công việc AI tạo sinh mở rộng ra ngoài giai đoạn thử nghiệm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Dự kiến tỷ lệ sử dụng ổn định sẽ đạt khoảng 50/50 giữa mô hình mở và đóng, giảm mạnh so với mức khoảng 90% mô hình đóng vào năm 2023. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Phương pháp tính Progress Index v1 ước tính độ khó của tác vụ dựa trên việc mô hình nào thành công hay thất bại, đồng thời ước tính năng lực của mỗi mô hình từ kết quả trên nhiều tác vụ, giúp so sánh các mô hình cũ (test trên benchmark dễ) và mới (test trên benchmark khó) trên cùng một thang đo. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Vị trí dẫn đầu trên các bảng xếp hạng thay đổi mỗi 2-4 tháng khi có mô hình mới, nhưng cùng một nhóm tên tuổi (OpenAI, Anthropic, Google, Meta, DeepSeek) đã thống trị top 10 trong năm qua, và những thay đổi thứ hạng đột biến đang trở nên ít phổ biến hơn khi lĩnh vực này trưởng thành. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Độ trễ của mã nguồn mở đã giảm từ mười hai tháng xuống còn ba tháng trong hai năm, đồng thời chi phí suy luận LLM đang giảm khoảng 10 lần mỗi năm. — EEC 1.0 ⚠, 1 nguồn: [1](https://davefriedman.substack.com/p/closed-source-vs-open-source-ai-a)

**Chênh lệch kết quả benchmark MMLU, HumanEval và sai lệch phương pháp đánh giá**

- Trên benchmark BrowseComp về tương tác trình duyệt, mô hình mã nguồn mở GLM-5 dẫn đầu với 75.9% độ chính xác, bỏ xa đối thủ gần nhất 18.1 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://intl.cloud.baidu.com/article/8746387)
- Trên benchmark Terminal-Bench về thao tác dòng lệnh, các mô hình mã nguồn mở và đóng thể hiện sự ngang bằng, với GLM-5 đạt 56.2%, Claude Opus 4.5 đạt 59.3% và GPT-5.2 đạt 54.0%. — EEC 1.0 ⚠, 1 nguồn: [1](https://intl.cloud.baidu.com/article/8746387)
- Phương pháp đánh giá "in the wild" của Chatbot Arena phản ánh hiệu năng trong tương tác thông thường giữa người và chatbot, nhưng có hạn chế trong việc thể hiện rõ sự khác biệt về năng lực chuyên sâu (long-tail capability) như suy luận phức tạp so với các bộ benchmark trong nghiên cứu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-05-25-leaderboard)
- Việc thực hiện nghiên cứu người dùng ở quy mô nhỏ thường không tạo ra đủ các câu hỏi khó hoặc trung bình cần thiết để phân biệt năng lực chuyên sâu giữa các LLM, và người dùng thông thường cũng rất khó đánh giá câu trả lời nào tốt hơn đối với các câu hỏi khó. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-05-25-leaderboard)
- Phương pháp đánh giá của Chatbot Arena có một nhược điểm là người dùng thông thường có xu hướng phạt nặng việc mô hình từ chối trả lời hơn là việc đưa ra câu trả lời sai lệch một cách tinh vi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-05-25-leaderboard)
- Các bộ đánh giá công khai ước tính thấp hơn đáng kể khoảng cách giữa mô hình mở và mô hình đóng, gần như chỉ bằng một nửa so với kết quả từ các bộ đánh giá riêng tư, dù cả hai tập dữ liệu hoàn toàn tách biệt đều cho thấy cùng một xu hướng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Sự khác biệt về kết quả giữa bộ đánh giá riêng tư và công khai cho thấy các nhà phát triển mô hình mở có thể chưa lọc hết dữ liệu đánh giá hoặc đang huấn luyện bám sát bài kiểm tra (training to the test). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Phương pháp luận đo lường khoảng cách có thiên kiến 'lời nguyền người chiến thắng' (winner's-curse bias), vì những mô hình đầu tiên vượt qua một ngưỡng điểm thường là do biến động tích cực, điều này có thể thiên vị cho mô hình đóng nếu bộ đánh giá chạy nhiều mô hình đóng hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Danh mục bộ đánh giá về "lý luận" (reasoning) cho thấy khoảng cách lớn hơn rõ rệt so với các danh mục khác, nhưng do cả ba bộ đánh giá trong danh mục này đều là riêng tư nên yếu tố công khai/riêng tư có lẽ quan trọng hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Việc chọn một bộ benchmark duy nhất để đo lường mọi mô hình lịch sử là sai lầm vì mỗi benchmark là sản phẩm của một thời đại cụ thể và sẽ bị bão hòa khi các nhà phát triển mô hình leo lên nó. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Benchmark không phản ánh đầy đủ thực tế công việc; ví dụ Kimi K3 có thể đạt điểm tổng hợp cao hơn Fable 5 nhưng tác giả vẫn thích dùng Fable cho công việc hàng ngày do Anthropic làm tốt hơn về mặt sản phẩm hóa và benchmark không phải là proxy hoàn hảo cho công việc thực. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Các benchmark công khai đặc biệt dễ bị thiên lệch vì nhà phát triển mô hình có thể tối ưu hóa bằng cách tạo ra các môi trường RL mô phỏng sát các tác vụ benchmark. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Có ý kiến cho rằng thời gian thu hẹp khoảng cách trong kỷ nguyên 3 bị rút ngắn nhân tạo do Anthropic và OpenAI dành nhiều thời gian kiểm thử an toàn hơn Moonshot và Zhipu, nhưng tác giả bác bỏ vì đây không phải hiện tượng mới. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Một mô hình có thể dẫn đầu trên benchmark này nhưng tụt hậu trên benchmark khác, đó là lý do cần so sánh nhiều chỉ số thay vì chỉ một con số duy nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Điểm benchmark thay đổi khi các nhà cung cấp phát hành checkpoint mới, nên các tỷ lệ phần trăm chính xác chỉ mang tính định hướng chứ không cố định. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Điểm benchmark công khai hoặc tuyên bố ở cấp độ họ mô hình không đủ để đưa ra quyết định mua hàng, vì chúng che giấu sự khác biệt giữa các phiên bản, cài đặt và khối lượng công việc cụ thể. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Tuyên bố chung về một họ mô hình, chẳng hạn như 'tốt nhất cho lập trình', che giấu sự khác biệt thực tế giữa các phiên bản, thiết lập và khối lượng công việc. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Các benchmark lập trình công khai có thể hỗ trợ lập danh sách rút gọn nhưng không xác định được mô hình nào sẽ hoạt động tốt nhất trong môi trường thực tế của người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Kết quả xếp hạng phụ thuộc rất nhiều vào việc công ty đánh giá chọn bài kiểm tra nào và gán trọng số ra sao; ví dụ ở phiên bản trước, Kimi K3.1 Pro từng đứng thứ tư và chỉ kém vị trí dẫn đầu 3 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Do phần lớn dữ liệu kiểm tra hiện là bí mật, kết quả không thể được xác minh độc lập từ bên ngoài; Artificial Analysis sử dụng dữ liệu bí mật chính để ngăn mô hình được huấn luyện trên câu hỏi đã biết. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Chỉ số đánh giá được sử dụng là Artificial Analysis Intelligence Index phiên bản v4.1, được neo vào các benchmark khó hiện tại như GPQA, HLE, terminal-bench, khiến các mô hình năm 2023 có điểm thấp và thứ tự ở vùng đáy bị nhiễu. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Kết luận về khoảng cách hiệu năng có sự khác biệt rõ rệt tùy theo bộ đánh giá: khoảng cách hẹp hơn trên FrontierCode 2.0 (chênh 18 điểm phần trăm) nhưng rất lớn trên Terminal-Bench-Science (mô hình mở đã phát hành trọng số chỉ đạt 13% so với 63% của mô hình dẫn đầu). — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Sự chênh lệch kết quả giữa các bộ đánh giá cho thấy mức độ tụt hậu của mô hình mã nguồn mở phụ thuộc nhiều vào từng benchmark cụ thể, đặc biệt lớn ở HLE-Diamond và Terminal-Bench-Science. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Các bộ đánh giá (benchmark) đang gặp vấn đề nghiêm trọng do bị nhiễm dữ liệu (contamination) và có phương sai lớn. — EEC 1.0 ⚠, 1 nguồn: [1](https://assets.super.so/048fab74-79c2-43a2-b1e2-8d7c5a1cfdd1/files/ae3beb5c-1821-4acf-b26c-f08c966ed360/state_of_ai_report_-_2025_online.pdf)
- Toán học và lập trình cung cấp kết quả đôi khi có thể kiểm tra tự động, khiến chúng hữu ích cho học tăng cường, nhưng sự tiện lợi này không tự động áp dụng cho các đánh giá mở nơi khó đạt đồng thuận về câu trả lời đúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.stateof.ai/2025)
- Báo cáo đặt câu hỏi về ý nghĩa thực sự của một điểm chuẩn trung bình, vì hệ thống có thể hoạt động tốt với các ví dụ quen thuộc nhưng lại gặp khó khăn với dữ liệu mới, do đó khả năng tổng quát hóa và tính hợp lệ vật lý quan trọng ngang với độ chính xác tổng hợp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.stateof.ai/2025)
- ARC-AGI-2 là một benchmark trí tuệ nhân tạo tổng quát dùng để đo lường trí tuệ linh hoạt (fluid intelligence) của các mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://openlm.ai/chatbot-arena)
- Trí tuệ của mô hình nhìn chung chuyển hóa được qua các trường hợp sử dụng, nhưng các bộ đánh giá cụ thể có thể phù hợp hơn với một số trường hợp sử dụng nhất định, cho thấy kết quả đánh giá có thể khác biệt tùy thuộc vào bộ benchmark được chọn. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Khi nhiều mô hình đạt 85-90% trên MMLU, sự khác biệt còn lại có thể nằm trong phạm vi nhiễu; chênh lệch 2% khó có ý nghĩa thực tế và benchmark này đã mất khả năng phân biệt giữa các mô hình hàng đầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- MT-Bench sử dụng một LLM làm giám khảo, điều này tạo ra thiên lệch ưu tiên các mô hình có phong cách trả lời giống với mô hình giám khảo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Một mô hình đạt điểm 82% trên benchmark MMLU vẫn có thể thất bại hoàn toàn trên lĩnh vực, phong cách viết hoặc các trường hợp biên cụ thể của người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Các benchmark tổng hợp không phản ánh được lĩnh vực, phong cách viết hay các trường hợp biên cụ thể của người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Sai lầm lớn nhất khi chọn mô hình là dựa vào bảng xếp hạng và benchmark thay vì kiểm thử bằng dữ liệu thực tế của chính mình. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Theo Epoch Capabilities Index ngày 1/9/2026, khoảng cách trung bình giữa mô hình mở và đóng là 8 điểm, tương đương khoảng bốn tháng; khoảng cách này được thiết lập lại sau mỗi chu kỳ phát hành. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Độ trễ đo lường được giữa mô hình mở và đóng là khoảng 4,4 tháng theo phân tích của Mozilla trên dữ liệu METR, và Epoch ước tính là 4 tháng; thời gian nhân đôi hiệu năng của mô hình mở là 3,9 tháng so với 5,5 tháng của mô hình đóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Fable 5 dẫn trước K3 tới 92 Elo trên GDPval-AA v2, đây là khoảng cách Elo lớn nhất trong số các benchmark dùng chung, thể hiện ưu thế của mô hình đóng trong công việc tri thức chuyên môn, độ trung thực ngữ cảnh dài và sự mượt mà trong hội thoại. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Hầu hết các bộ đánh giá (benchmark) mô hình ngôn ngữ lớn đều mang tính tĩnh, khiến chúng dễ bị nhiễm dữ liệu do các mô hình này được huấn luyện trên phần lớn dữ liệu có sẵn trên Internet. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2024-03-01-policy)
- Chatbot Arena nhằm giảm thiểu vấn đề nhiễm dữ liệu của các benchmark tĩnh bằng cách cung cấp đánh giá trực tiếp với luồng prompt mới liên tục từ người dùng thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2024-03-01-policy)

**So sánh mô hình ngôn ngữ lớn mã nguồn mở và đóng 2025-2026**

- Dù còn khoảng cách ở một số bài kiểm tra, nhận định "mô hình mở luôn yếu hơn nhiều" không còn là quy tắc lựa chọn hữu ích. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Các mô hình mã nguồn mở như GLM 5.3 và Kimi K3 hiện thực sự có khả năng thực hiện nhiều tác vụ lập trình và agentic giống như những gì đã giúp Anthropic đạt trên 65 tỷ USD ARR. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Sự thành công của mô hình mở dấy lên lo ngại rằng nếu chúng duy trì đủ năng lực so với mô hình đóng tiên phong với chi phí chỉ bằng một phần nhỏ, lớp mô hình sẽ bị hàng hóa hóa, gây thảm họa cho biên lợi nhuận của các phòng thí nghiệm tiên phong. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Không có mô hình nào chiến thắng trên cả bốn tiêu chí (lập trình, suy luận toán, tốc độ, hiệu quả chi phí) vào năm 2026; các mô hình đóng tiên phong luân phiên dẫn đầu về suy luận và lập trình, còn mô hình trọng số mở đã thu hẹp phần lớn khoảng cách chất lượng. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- DeepSeek V4 Pro mang lại hiệu năng lập trình chỉ kém các mô hình đóng tiên phong khoảng 10–15 điểm, trong khi chi phí thấp hơn khoảng 30 lần mỗi triệu token, đủ để thay đổi kinh tế vận hành tác nhân quy mô lớn. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Không có mô hình ngôn ngữ lớn tốt nhất duy nhất; việc lựa chọn giữa các họ mô hình như GPT, Claude, Gemini, Mistral, Llama, DeepSeek và Qwen phụ thuộc vào yêu cầu tác vụ cụ thể của tổ chức. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- 41% doanh nghiệp dự định tăng cường sử dụng LLM mã nguồn mở và 41% sẽ chuyển từ mô hình đóng sang mở khi đạt được sự ngang bằng về hiệu năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Gần 67% tổ chức sử dụng các sản phẩm AI tạo sinh dựa trên LLM để xử lý ngôn ngữ và tạo nội dung. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Chỉ số tổng hợp ECI đo lường năng lực mô hình cho thấy khoảng cách trung bình 8 điểm giữa nhóm mô hình trọng số mở mạnh nhất và nhóm mô hình đóng tiên phong. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/data-insights/open-closed-eci-gap)
- Điểm số benchmark được báo cáo công khai tính đến đầu năm 2025 cho thấy các con số chính xác thay đổi tùy theo phương pháp đánh giá, chiến lược prompt và phiên bản mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Khảo sát nhà phát triển Mozilla/SlashData 2026 cho thấy mô hình mở được sử dụng ít hơn 12 điểm phần trăm so với mô hình đóng trong môi trường sản xuất, và rào cản nằm ở công cụ hỗ trợ chứ không phải năng lực. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Tỷ lệ áp dụng mô hình mở là 79% so với 71% của mô hình đóng; 50% nhà phát triển sử dụng cả hai loại, và mô hình mở bao phủ trung bình 5,1 trường hợp sử dụng so với 4,6 của mô hình đóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Ngưỡng "đủ tốt" – nơi mô hình mở trở nên có thể thay thế chức năng cho mô hình đóng – đang dịch chuyển lên cao hơn trong ngăn xếp năng lực mỗi quý, khiến tập hợp tác vụ mà các công ty như Anthropic và OpenAI có thể thu phí cao hơn bị thu hẹp lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://davefriedman.substack.com/p/closed-source-vs-open-source-ai-a)

**So sánh hiệu năng Llama, DeepSeek, Qwen với GPT-5, Claude, Gemini**

- GPT-5.2 (mô hình chủ lực của OpenAI lúc đó) có điểm benchmark cao hơn Opus 4.5 nhưng điều này không tương ứng với trải nghiệm người dùng tốt hơn, vì sản phẩm agentic hoàn chỉnh (mô hình + harness) mới là yếu tố quyết định. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Trên benchmark SWE-bench Verified, các mô hình Claude của Anthropic liên tục dẫn đầu hoặc gần đầu bảng với mức 88–95%, trong khi DeepSeek V4 Pro đạt khoảng 80%. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Trên các bài toán suy luận toán học thuần túy dạng AIME, dòng GPT-5 của OpenAI đạt điểm gần hoàn hảo hoặc hoàn hảo, cụ thể GPT-5.2 Pro đạt 100% trên bộ đề AIME 2025. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Trên GPQA Diamond, điểm số của các mô hình tiên phong như Claude, GPT-5.6 và Gemini 3.1 Pro tập trung sát nhau ở mức 90–95%, thứ hạng thay đổi giữa các lần chạy đánh giá. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Llama 4 Scout của Meta đạt tốc độ sinh hơn 2.600 token/giây trên phần cứng tối ưu, nhanh hơn một bậc so với hầu hết các mô hình đóng tiên phong. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Tác giả bài viết đã so sánh các mô hình GPT-5, Claude, Qwen và DeepSeek dựa trên benchmark, bảng giá, giấy phép, cửa sổ ngữ cảnh và các thảo luận trên Reddit. — EEC 1.0 ⚠, 1 nguồn: [1](https://blog.stackademic.com/i-compared-gpt-5-claude-qwen-and-deepseek-so-you-dont-have-to-july-2026-639730ae3581)
- Theo tác giả, mô hình AI tốt nhất năm 2026 không phải là một mô hình đơn lẻ mà là một danh mục (portfolio) kết hợp nhiều mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://blog.stackademic.com/i-compared-gpt-5-claude-qwen-and-deepseek-so-you-dont-have-to-july-2026-639730ae3581)
- Các đội ngũ thành công hiện tại không chọn một mô hình "tốt nhất" duy nhất mà đã ngừng đặt câu hỏi đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://blog.stackademic.com/i-compared-gpt-5-claude-qwen-and-deepseek-so-you-dont-have-to-july-2026-639730ae3581)
- Dự đoán năm 2024 của báo cáo rằng một giải pháp thay thế mã nguồn mở cho OpenAI o1 sẽ vượt qua nó trên nhiều bộ đánh giá suy luận đã trở thành hiện thực, với DeepSeek-R1 vượt trội hơn o1 trên các bộ đánh giá AIME, MATH-500 và SWE-bench Verified. — EEC 1.0 ⚠, 1 nguồn: [1](https://assets.super.so/048fab74-79c2-43a2-b1e2-8d7c5a1cfdd1/files/ae3beb5c-1821-4acf-b26c-f08c966ed360/state_of_ai_report_-_2025_online.pdf)
- DeepSeek, Qwen và Kimi được đánh giá là đã làm cho các mô hình trọng số mở trở thành giải pháp thay thế khả thi so với mô hình đóng trong các tác vụ suy luận và viết mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.stateof.ai/2025)
- Các mô hình mã nguồn mở như LLaMA-3-70B, Qwen-72B và DeepSeek R1 hiện ngang bằng hoặc vượt mô hình đóng trong một số lĩnh vực cụ thể, đặc biệt là lập trình, toán học và các tác vụ tăng cường truy xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Các mô hình LLM nổi bật hiện nay bao gồm GPT-4 của OpenAI, Gemini của Google, LLaMA của Meta và Mistral, đại diện cho cuộc chạy đua vũ trang AI đang diễn ra mạnh mẽ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Mistral và Mixtral là các mô hình trọng số mở (open-weight) hiệu năng cao do Mistral AI phát triển. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Trong bảng dữ liệu ECI, mô hình mở Kimi K2.6 đạt điểm 151.60, trong khi các mô hình đóng như GPT-5.5 Pro đạt 159.35 và Claude Opus 4.7 đạt 156.18. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/data-insights/open-closed-eci-gap)
- Mô hình mở GLM-5 đạt điểm ECI 146.62, thấp hơn đáng kể so với các mô hình đóng cùng thời kỳ như GPT-5.4 đạt 156.13 hay Gemini 3.1 Pro đạt 156.63. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/data-insights/open-closed-eci-gap)
- Các mô hình mã nguồn mở dẫn đầu về trí tuệ hiện nay đều có quy mô rất lớn, ví dụ DeepSeek V4.1 Flash 1017 có 552B tham số tổng (16B hoạt động khi suy luận), GLM-5.3 có 753B tham số tổng (40B hoạt động), và MiMo-V2.6-Pro có 1.0T tham số tổng (42B hoạt động). — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- DeepSeek-R1 đạt MMLU khoảng 90%, HumanEval khoảng 87%, MATH khoảng 97%, GPQA khoảng 72% và xếp hạng Top 10 trên Arena ELO. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Llama 3 405B đạt MMLU khoảng 86%, HumanEval khoảng 81%, MATH khoảng 73%, GPQA khoảng 48% và xếp hạng Top 15 trên Arena ELO. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- GPT-4o đạt MMLU khoảng 88%, HumanEval khoảng 90%, MATH khoảng 76%, GPQA khoảng 53% và xếp Top 3 Arena ELO; trong khi o3 của OpenAI đạt MMLU khoảng 92%, HumanEval khoảng 92%, MATH khoảng 96%, GPQA trên 80%. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Các mô hình suy luận như o3 và DeepSeek-R1 đạt điểm MATH cao nhờ sử dụng tính toán tại thời điểm suy luận (chain-of-thought, tree search), giúp cải thiện đáng kể độ chính xác toán học nhưng tăng độ trễ và chi phí. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)

**Chỉ số chất lượng AI của Artificial Analysis: mô hình mở so với độc quyền**

- Kimi K3.1 Pro là mô hình mở tốt nhất nhưng đã giảm từ 55 xuống 46 điểm; DeepSeek V4.1 Flash giảm từ 45 xuống 32 điểm; MiMo-V2.6-Pro mất 16 điểm còn 30; Muse Spark Open của Meta giảm từ 39 xuống 25 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Các khoảng cách lớn nhất xuất hiện ở những bài kiểm tra mới khó hơn: trên Humanity's Last Exam bản sửa đổi, Kimi đạt 37% so với Opus 68%; trên tác vụ khoa học, Kimi đạt 34% và GPT-6 Astra đạt 63%, trong khi hầu hết mô hình mở dưới 10%. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Dù bị ảnh hưởng nặng bởi phương pháp đánh giá mới, mô hình mở Kimi K3.1 Pro vẫn dẫn đầu toàn bộ bảng xếp hạng ở bài kiểm tra agent Terminal-Bench 4.0, vượt qua mọi mô hình độc quyền. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Mô hình mã nguồn mở tốt nhất hiện nay là GLM-5.2, có khoảng cách 3,4 tháng so với mô hình đóng tương đương là GPT-5.4 theo chỉ số Artificial Analysis Intelligence Index. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Khoảng cách nhỏ nhất từng được ghi nhận giữa mô hình mở và mô hình đóng là 2,2 tháng, tương ứng với việc DeepSeek V4 Pro đạt mức ngang bằng Sonnet 4.6. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Khoảng cách lớn nhất từng được ghi nhận là 9,8 tháng, khi DeepSeek V3 đạt mức tương đương Claude 3 Opus. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Trong số 324 mô hình mã nguồn mở được theo dõi, chỉ có 23 mô hình đủ điều kiện là "frontier-pusher", tức là vượt qua mọi mô hình mở trước đó về chỉ số thông minh. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Khoảng cách được tính toán dựa trên mức năng lực cụ thể chứ không phải đường biên tuyệt đối; ví dụ GLM-5.2 (chỉ số 51) ngang bằng GPT-5.4 từ 3,4 tháng trước, trong khi đường biên đóng tuyệt đối (Claude Fable 5, chỉ số 60) vẫn dẫn trước xa hơn về năng lực thô. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Theo Artificial Analysis Intelligence Index v5 (công bố tháng 10/2026), khoảng cách giữa mô hình trọng số mở và mô hình dẫn đầu đã nới rộng từ 3 điểm lên 12 điểm so với phiên bản trước. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Mô hình trọng số mở tốt nhất là Kimi K3.1 Pro đạt 46 điểm, kém mô hình dẫn đầu 12 điểm; trong khi các mô hình đã phát hành trọng số như DeepSeek V4.1 Flash 1017 và GLM-5.3 chỉ đạt 32 điểm, kém 26 điểm so với vị trí dẫn đầu và thấp hơn cả Claude Haiku 5.5. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Các mô hình trọng số mở bị bỏ lại xa hơn trong phiên bản v5 của chỉ số, với khoảng cách tăng từ 3 điểm ở v4.3 lên 12 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Khoảng cách hiệu năng giữa mô hình mở và đóng lớn nhất ở các bài đánh giá HLE-Diamond và Terminal-Bench-Science, nơi mô hình mở tốt nhất chỉ đạt 37% và 34% so với 68% và 63% của các mô hình đóng dẫn đầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Hiệu năng trên mỗi đô la chi phí đang tăng gấp đôi sau mỗi vài tháng, với tốc độ của Google là 3,4 tháng và của OpenAI là 5,8 tháng. — EEC 1.0 ⚠, 1 nguồn: [1](https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025)
- Artificial Analysis cung cấp biểu đồ Progress Index v1 theo thời gian để so sánh năng lực chung giữa mô hình mã nguồn mở (open weights) và mô hình độc quyền (proprietary), sử dụng lý thuyết phản hồi mục (item response theory) để ước tính khả năng từ các kết quả benchmark. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Biểu đồ Progress Index v1 hiển thị đường tiến trình của mô hình đạt điểm cao nhất trong từng loại giấy phép (license category) theo thời gian, cho phép theo dõi sự thay đổi khoảng cách hiệu năng giữa mã nguồn mở và đóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Theo Artificial Analysis Intelligence Index v4.1.1 ngày 1/9/2026, bốn mô hình đứng đầu là mã nguồn đóng, còn bốn vị trí tiếp theo thuộc về mã nguồn mở. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Một mô hình mở đạt điểm số chỉ kém Fable 5 hai điểm nhưng có giá bằng 30%. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)

## Nguồn

1. **Open-Source vs Closed-Source AI Models: Is the Gap Worth It?** · <https://deepinfra.com/blog/open-source-vs-closed-source-ai-models-price-gap>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
2. **Comparison of Open Source AI Models across Intelligence, Performance, Price, Context Window, and more | Artificial Analysis** · <https://artificialanalysis.ai/models/open-source>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
3. **Open vs. Closed LLMs in 2025: Strategic Tradeoffs for Enterprise AI** · <https://medium.com/data-science-collective/open-vs-closed-llms-in-2025-strategic-tradeoffs-for-enterprise-ai-668af30bffa0>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
4. **Open Source vs Proprietary LLMs in 2026: The Benchmark Gap | WhatLLM.org** · <https://whatllm.org/blog/open-source-vs-proprietary-llms-2026>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
5. **Chatbot Arena Leaderboard Updates (Week 4) - LMSYS Org** · <https://www.lmsys.org/blog/2023-05-25-leaderboard>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
6. **LLM Performance Comparison 2026: GPT-5, Claude, Gemini, Grok & DeepSeek Benchmarked | Blog | NextFlows** · <https://nextflows.ai/blog/llm-performance-comparison>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
7. **Best Large Language Models, Compared | AISB** · <https://aisummitbarcelona.com/resources/best-large-language-models>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
8. **State of AI Report 2025 | AI Research, Industry and Policy** · <https://www.stateof.ai/2025>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
9. **Comparative Analysis of Open-Source vs. Closed-Source LLMs: Performance Benchmarks and Breakthroughs** · <https://intl.cloud.baidu.com/article/8746387>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
10. **The state of open source AI models in 2025 | Red Hat Developer** · <https://developers.redhat.com/articles/2026/01/07/state-open-source-ai-models-2025>
   - chưa phân loại · đăng 2026-01-07 · lấy qua API tìm kiếm · đã lấy được toàn văn
11. **🪩 The State of AI Report 2025 🪩 - by Nathan Benaich** · <https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
12. **How far behind are open models? — LessWrong** · <https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
13. **Are Open Models Catching Up?** · <https://newsletter.semianalysis.com/p/are-open-models-catching-up>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
14. **Artificial Analysis's New A.I. Index Penalizes Open-Weight Models | Trending Topics** · <https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn

## Phụ lục — cách đo độ độc lập của bằng chứng

Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói cùng nội dung bằng lời thường.

Trong danh sách trích dẫn, các nguồn nối bằng `≡` thuộc **cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. Ví dụ `[1≡2≡3][4]` = 4 nguồn nhưng chỉ 2 bằng chứng hữu hiệu.

| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `4be240d9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 13 | `b2403a5d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 19 | `374a70bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 2 | `1206401c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 25 | `bc79e638` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 26 | `769e69a4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 31 | `fc7d6c57` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 32 | `0c679de4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 33 | `b687b80b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 3 | `8cdc434e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 4 | `701f1091` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 5 | `ad34341b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 27 | `bef4991b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 28 | `2b1db59c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 14 | `a0e10a52` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 20 | `6ed1e628` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 6 | `bfc36d59` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 15 | `8dea84b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 21 | `77e7eb02` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 29 | `5209265f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ebd80500` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f4ceb64f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e7ec661b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b404ad58` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 22 | `dc7afda6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 23 | `20a383ae` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9d09311e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 30 | `6b60d181` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e9782548` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81f1b50e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 24 | `50bd2869` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6ff79d45` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `59b21ff3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 34 | `b72e9390` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 16 | `1b981fee` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8416d0d0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `07e553ba` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 7 | `f77f1ff3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 8 | `d6917330` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 9 | `44e7fed6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `822c291e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c97b2ffc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `62dccb29` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2e2e9a12` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2b5bf97e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3e569485` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5faeed83` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cc0945df` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bb3f1ca8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 35 | `bf064d38` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6e4997e2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ab840b97` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 17 | `e0f0445a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 40 | `d22ba7fb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b62136df` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `535e6c6c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1f490549` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b0f647bf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `522050df` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5d2a9a8c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3c1d3028` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dae028e9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `abd3e8a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0aa029b4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `20c7309a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a8a31a36` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e03fedbc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 36 | `05df158b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ac55f7a7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e335e088` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8bee0d84` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `61edd1d2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5e6b8e35` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ea94e95b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2a4601b1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d0ddc63c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `71c61fc5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0e394562` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `da837cf7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `68ee62e5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0415ee1f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 10 | `d24fba97` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3dc521c3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b8f7784f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4146077b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `35cd0081` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8a65aaf0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0530bc8c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `21698b37` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 11 | `4a14a34f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3de11abc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1aa2aae3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5a6d0493` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 37 | `0a17fe1e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 38 | `5f344156` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 39 | `72d2a2a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f8ef1e02` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a822b88e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `632c6f5f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8ca88861` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `85ded8a5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8d1c5bb8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `00f700c4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `25144a26` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `11141c3e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2cf0f475` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `21dcffe5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `de3246c4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a1c68a59` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8e40b9e1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2dcf6e4e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `26d3fd86` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7e9a06dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d97c8b25` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `356b2f4d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b56d5dc4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6a53a6c5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 18 | `83e1eeb6` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `d5ca164f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8afcc8a9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `379631a9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2685e445` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a097841a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f3865b42` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3c764934` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c94bbb4c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b573386e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `60c3ce63` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 12 | `1823b055` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `267409bd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c4e5365e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `01f3f68a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dec3b967` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `80ef9ccd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bfc899e9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bbd6a56c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7fa78a29` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c0ecadd5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `44275f93` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f30818a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ac52777b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e2e1d9ca` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7c1dc579` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b062daae` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `001d7765` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `26041dc9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `76d516a4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `189401aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `647cb214` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `46ab0ddf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d296deaa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `811d69f6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d09fa44c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9d1cde4d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8e4c8ccd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0059c042` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `15c533e3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f0fc00d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `84147fe8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c1d23334` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4b9b953b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7adec060` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4c2d0f30` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `59799a39` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `781fd183` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `95dcf698` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b96c5766` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2dab8380` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `db66ff24` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4ef1e9ba` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ee3295d6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d8d17007` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4d02d3d0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e2e1093c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7bc492fd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7bba6897` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1fecec20` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a497e8cc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fc0425a8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6693bb4d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f487a68` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2de6824a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `670607be` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `71f96b68` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b28663b5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ebe84c1e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8fdf7b0a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ec4a8207` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4a06b630` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c35d1c94` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `38d25f99` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `468389e8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3f321e2a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a2213da8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5e5714d2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `077b7b26` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `baff01dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e3dc4205` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `87b4a8de` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |

Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi trừ phần phụ thuộc; `EIR` = EEC/n. Nhận định có `EEC` < 3 bị đánh dấu ⚠ vì thực tế dựa trên chưa tới 3 nguồn độc lập.

### Phân rã cụm phụ thuộc

Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ thuộc trung bình trong cụm.

- Nhận định 1 (`4be240d9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0c2aa8dc`
- Nhận định 13 (`b2403a5d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7cba4617`
- Nhận định 19 (`374a70bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e44753b6`
- Nhận định 2 (`1206401c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f7aa3ee4`
- Nhận định 25 (`bc79e638`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6af389cd`
- Nhận định 26 (`769e69a4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `50d01a57`
- Nhận định 31 (`fc7d6c57`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cf773f8a`
- Nhận định 32 (`0c679de4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f958ba3`
- Nhận định 33 (`b687b80b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2ceee09b`
- Nhận định 3 (`8cdc434e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fc84d9e2`
- Nhận định 4 (`701f1091`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eec836c6`
- Nhận định 5 (`ad34341b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4895dc5e`
- Nhận định 27 (`bef4991b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `67006309`
- Nhận định 28 (`2b1db59c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `090c8c9d`
- Nhận định 14 (`a0e10a52`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6365fa46`
- Nhận định 20 (`6ed1e628`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a13c1d7f`
- Nhận định 6 (`bfc36d59`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `588001a1`
- Nhận định 15 (`8dea84b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ed44872b`
- Nhận định 21 (`77e7eb02`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `10eca06f`
- Nhận định 29 (`5209265f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e29d689d`
- Nhận định (không có trong báo cáo) (`ebd80500`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ffec9571`
- Nhận định (không có trong báo cáo) (`f4ceb64f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6cd5193`
- Nhận định (không có trong báo cáo) (`e7ec661b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8a85f327`
- Nhận định (không có trong báo cáo) (`b404ad58`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4391ed07`
- Nhận định 22 (`dc7afda6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2752a7ff`
- Nhận định 23 (`20a383ae`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05c90506`
- Nhận định (không có trong báo cáo) (`9d09311e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `af9f5064`
- Nhận định 30 (`6b60d181`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `94ed9061`
- Nhận định (không có trong báo cáo) (`e9782548`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `01bdba80`
- Nhận định (không có trong báo cáo) (`81f1b50e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3bb2635d`
- Nhận định 24 (`50bd2869`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a5f003ef`
- Nhận định (không có trong báo cáo) (`6ff79d45`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `abeedfac`
- Nhận định (không có trong báo cáo) (`59b21ff3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `71e95ed6`
- Nhận định 34 (`b72e9390`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `489aa43b`
- Nhận định 16 (`1b981fee`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2873ceef`
- Nhận định (không có trong báo cáo) (`8416d0d0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5bc572cb`
- Nhận định (không có trong báo cáo) (`07e553ba`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fd77cd89`
- Nhận định 7 (`f77f1ff3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `14ac6756`
- Nhận định 8 (`d6917330`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b97f124`
- Nhận định 9 (`44e7fed6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f2be867c`
- Nhận định (không có trong báo cáo) (`822c291e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b7c4a1df`
- Nhận định (không có trong báo cáo) (`c97b2ffc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2c642f97`
- Nhận định (không có trong báo cáo) (`62dccb29`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a1c4ba4b`
- Nhận định (không có trong báo cáo) (`2e2e9a12`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6250ca86`
- Nhận định (không có trong báo cáo) (`2b5bf97e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f64f861`
- Nhận định (không có trong báo cáo) (`3e569485`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7d71645f`
- Nhận định (không có trong báo cáo) (`5faeed83`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bcb195a9`
- Nhận định (không có trong báo cáo) (`cc0945df`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `64fcc8c3`
- Nhận định (không có trong báo cáo) (`bb3f1ca8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `96ce3b52`
- Nhận định 35 (`bf064d38`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `98681231`
- Nhận định (không có trong báo cáo) (`6e4997e2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d2d42796`
- Nhận định (không có trong báo cáo) (`ab840b97`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8ec1d98`
- Nhận định 17 (`e0f0445a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `594f1940`
- Nhận định 40 (`d22ba7fb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e2a5634e`
- Nhận định (không có trong báo cáo) (`b62136df`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a773acc`
- Nhận định (không có trong báo cáo) (`535e6c6c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `efcaa4df`
- Nhận định (không có trong báo cáo) (`1f490549`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f5da77c`
- Nhận định (không có trong báo cáo) (`b0f647bf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `35832219`
- Nhận định (không có trong báo cáo) (`522050df`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6c9b27dd`
- Nhận định (không có trong báo cáo) (`5d2a9a8c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3d0906ac`
- Nhận định (không có trong báo cáo) (`3c1d3028`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `56102b3c`
- Nhận định (không có trong báo cáo) (`dae028e9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `851950e7`
- Nhận định (không có trong báo cáo) (`abd3e8a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0d141480`
- Nhận định (không có trong báo cáo) (`0aa029b4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f0289aa`
- Nhận định (không có trong báo cáo) (`20c7309a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e67f8834`
- Nhận định (không có trong báo cáo) (`a8a31a36`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d8c0012`
- Nhận định (không có trong báo cáo) (`e03fedbc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e344da95`
- Nhận định 36 (`05df158b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `be8d4adc`
- Nhận định (không có trong báo cáo) (`ac55f7a7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d9aab1d4`
- Nhận định (không có trong báo cáo) (`e335e088`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3b6a0ada`
- Nhận định (không có trong báo cáo) (`8bee0d84`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf01bb73`
- Nhận định (không có trong báo cáo) (`61edd1d2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `51ba853f`
- Nhận định (không có trong báo cáo) (`5e6b8e35`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ec56b06d`
- Nhận định (không có trong báo cáo) (`ea94e95b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2e65212e`
- Nhận định (không có trong báo cáo) (`2a4601b1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `91f3e409`
- Nhận định (không có trong báo cáo) (`d0ddc63c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `58314c0e`
- Nhận định (không có trong báo cáo) (`71c61fc5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5ecaef7e`
- Nhận định (không có trong báo cáo) (`0e394562`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b2e51a1d`
- Nhận định (không có trong báo cáo) (`da837cf7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1113916a`
- Nhận định (không có trong báo cáo) (`68ee62e5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1298d5cd`
- Nhận định (không có trong báo cáo) (`0415ee1f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7540fe54`
- Nhận định 10 (`d24fba97`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c5b4c0d9`
- Nhận định (không có trong báo cáo) (`3dc521c3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dd6c7c05`
- Nhận định (không có trong báo cáo) (`b8f7784f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8d75096a`
- Nhận định (không có trong báo cáo) (`4146077b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d8b423c2`
- Nhận định (không có trong báo cáo) (`35cd0081`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7eddb4dd`
- Nhận định (không có trong báo cáo) (`8a65aaf0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8be42718`
- Nhận định (không có trong báo cáo) (`0530bc8c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bac83e50`
- Nhận định (không có trong báo cáo) (`21698b37`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `51046f9c`
- Nhận định 11 (`4a14a34f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `937d6e7e`
- Nhận định (không có trong báo cáo) (`3de11abc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `93912c06`
- Nhận định (không có trong báo cáo) (`1aa2aae3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5822a134`
- Nhận định (không có trong báo cáo) (`5a6d0493`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `96de9e12`
- Nhận định 37 (`0a17fe1e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `27358771`
- Nhận định 38 (`5f344156`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b0b06218`
- Nhận định 39 (`72d2a2a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fa413c05`
- Nhận định (không có trong báo cáo) (`f8ef1e02`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bd10d372`
- Nhận định (không có trong báo cáo) (`a822b88e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `681e5d8e`
- Nhận định (không có trong báo cáo) (`632c6f5f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d261b537`
- Nhận định (không có trong báo cáo) (`8ca88861`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ad8a54a5`
- Nhận định (không có trong báo cáo) (`85ded8a5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `04e027fb`
- Nhận định (không có trong báo cáo) (`8d1c5bb8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `faa90f2f`
- Nhận định (không có trong báo cáo) (`00f700c4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a15a94c3`
- Nhận định (không có trong báo cáo) (`25144a26`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `41f21719`
- Nhận định (không có trong báo cáo) (`11141c3e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2df19848`
- Nhận định (không có trong báo cáo) (`2cf0f475`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `25ce2454`
- Nhận định (không có trong báo cáo) (`21dcffe5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3bd3e61d`
- Nhận định (không có trong báo cáo) (`de3246c4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f0480d6`
- Nhận định (không có trong báo cáo) (`a1c68a59`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `583e8836`
- Nhận định (không có trong báo cáo) (`8e40b9e1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `790687a4`
- Nhận định (không có trong báo cáo) (`2dcf6e4e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `91fdc090`
- Nhận định (không có trong báo cáo) (`26d3fd86`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7edd9591`
- Nhận định (không có trong báo cáo) (`7e9a06dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c2ef7706`
- Nhận định (không có trong báo cáo) (`d97c8b25`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5ea149db`
- Nhận định (không có trong báo cáo) (`356b2f4d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c838800b`
- Nhận định (không có trong báo cáo) (`b56d5dc4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `33dbb97e`
- Nhận định (không có trong báo cáo) (`6a53a6c5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `35bd89d4`
- Nhận định 18 (`83e1eeb6`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `684ff44e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `684d663c`
- Nhận định (không có trong báo cáo) (`d5ca164f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e788593`
- Nhận định (không có trong báo cáo) (`8afcc8a9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cedc2efb`
- Nhận định (không có trong báo cáo) (`379631a9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d0438e62`
- Nhận định (không có trong báo cáo) (`2685e445`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d267adaf`
- Nhận định (không có trong báo cáo) (`a097841a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6b8f51bb`
- Nhận định (không có trong báo cáo) (`f3865b42`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0223356a`
- Nhận định (không có trong báo cáo) (`3c764934`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `36e4e15b`
- Nhận định (không có trong báo cáo) (`c94bbb4c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c441939c`
- Nhận định (không có trong báo cáo) (`b573386e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ffe56731`
- Nhận định (không có trong báo cáo) (`60c3ce63`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0ec5b793`
- Nhận định 12 (`1823b055`), 1 cụm / 1 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `b7ab960e` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`267409bd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a8f1b80`
- Nhận định (không có trong báo cáo) (`c4e5365e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `16ba77bc`
- Nhận định (không có trong báo cáo) (`01f3f68a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a43c1073`
- Nhận định (không có trong báo cáo) (`dec3b967`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9c3f678a`
- Nhận định (không có trong báo cáo) (`80ef9ccd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fed17ef4`
- Nhận định (không có trong báo cáo) (`bfc899e9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `793bc11a`
- Nhận định (không có trong báo cáo) (`bbd6a56c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f2882eb`
- Nhận định (không có trong báo cáo) (`7fa78a29`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2cad5438`
- Nhận định (không có trong báo cáo) (`c0ecadd5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a976912`
- Nhận định (không có trong báo cáo) (`44275f93`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1968c89c`
- Nhận định (không có trong báo cáo) (`7f30818a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `90befd71`
- Nhận định (không có trong báo cáo) (`ac52777b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4e99d814`
- Nhận định (không có trong báo cáo) (`e2e1d9ca`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `28bb8d99`
- Nhận định (không có trong báo cáo) (`7c1dc579`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0a5b6847`
- Nhận định (không có trong báo cáo) (`b062daae`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8d73e3fb`
- Nhận định (không có trong báo cáo) (`001d7765`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4dd775c2`
- Nhận định (không có trong báo cáo) (`26041dc9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6ae56a0b`
- Nhận định (không có trong báo cáo) (`76d516a4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a3d493d`
- Nhận định (không có trong báo cáo) (`189401aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4c96e4a4`
- Nhận định (không có trong báo cáo) (`647cb214`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b5936676`
- Nhận định (không có trong báo cáo) (`46ab0ddf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eb8468d8`
- Nhận định (không có trong báo cáo) (`d296deaa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9db59869`
- Nhận định (không có trong báo cáo) (`811d69f6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3a8631f`
- Nhận định (không có trong báo cáo) (`d09fa44c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f5ef0c8`
- Nhận định (không có trong báo cáo) (`9d1cde4d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff71f3ff`
- Nhận định (không có trong báo cáo) (`8e4c8ccd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `60f32408`
- Nhận định (không có trong báo cáo) (`0059c042`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7fbe23b7`
- Nhận định (không có trong báo cáo) (`15c533e3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d03d7ed`
- Nhận định (không có trong báo cáo) (`7f0fc00d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b91cbc64`
- Nhận định (không có trong báo cáo) (`84147fe8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `46e99a27`
- Nhận định (không có trong báo cáo) (`c1d23334`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9e2e2f24`
- Nhận định (không có trong báo cáo) (`4b9b953b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b62082a`
- Nhận định (không có trong báo cáo) (`7adec060`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `39b957fd`
- Nhận định (không có trong báo cáo) (`4c2d0f30`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6bdfc530`
- Nhận định (không có trong báo cáo) (`59799a39`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `679f152d`
- Nhận định (không có trong báo cáo) (`781fd183`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f06f247c`
- Nhận định (không có trong báo cáo) (`95dcf698`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ebe16d8a`
- Nhận định (không có trong báo cáo) (`b96c5766`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `370c91ed`
- Nhận định (không có trong báo cáo) (`2dab8380`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a71f480e`
- Nhận định (không có trong báo cáo) (`db66ff24`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `71190942`
- Nhận định (không có trong báo cáo) (`4ef1e9ba`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `24e1b36b`
- Nhận định (không có trong báo cáo) (`ee3295d6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8a73046b`
- Nhận định (không có trong báo cáo) (`d8d17007`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `837c026c`
- Nhận định (không có trong báo cáo) (`4d02d3d0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `50d1ec6f`
- Nhận định (không có trong báo cáo) (`e2e1093c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2213d87c`
- Nhận định (không có trong báo cáo) (`7bc492fd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9c8e0aa6`
- Nhận định (không có trong báo cáo) (`7bba6897`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `605f99ce`
- Nhận định (không có trong báo cáo) (`1fecec20`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `748c9d8d`
- Nhận định (không có trong báo cáo) (`a497e8cc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `99c8d6cb`
- Nhận định (không có trong báo cáo) (`fc0425a8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c9170c15`
- Nhận định (không có trong báo cáo) (`6693bb4d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b661dddd`
- Nhận định (không có trong báo cáo) (`7f487a68`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dbeb5d48`
- Nhận định (không có trong báo cáo) (`2de6824a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f78b2f52`
- Nhận định (không có trong báo cáo) (`670607be`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b8c19219`
- Nhận định (không có trong báo cáo) (`71f96b68`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `132b441e`
- Nhận định (không có trong báo cáo) (`b28663b5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7e27da5a`
- Nhận định (không có trong báo cáo) (`ebe84c1e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9cac24a9`
- Nhận định (không có trong báo cáo) (`8fdf7b0a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8862fe6`
- Nhận định (không có trong báo cáo) (`ec4a8207`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f56bb53a`
- Nhận định (không có trong báo cáo) (`4a06b630`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `40f41f19`
- Nhận định (không có trong báo cáo) (`c35d1c94`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `294624f0`
- Nhận định (không có trong báo cáo) (`38d25f99`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f4e6fd5`
- Nhận định (không có trong báo cáo) (`468389e8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8c45d5b0`
- Nhận định (không có trong báo cáo) (`3f321e2a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `651fe465`
- Nhận định (không có trong báo cáo) (`a2213da8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7d6e9490`
- Nhận định (không có trong báo cáo) (`5e5714d2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `37bb7caf`
- Nhận định (không có trong báo cáo) (`077b7b26`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9b716f09`
- Nhận định (không có trong báo cáo) (`baff01dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `78829521`
- Nhận định (không có trong báo cáo) (`e3dc4205`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c4f921bc`
- Nhận định (không có trong báo cáo) (`87b4a8de`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d8ddd666`

## Thuật ngữ đã dùng

`mô hình ngôn ngữ lớn`, `bộ đánh giá`, `độ tin cậy`, `luồng công việc`, `phòng thí nghiệm`, `chuyên ngành`, `doanh nghiệp`, `phương thức`, `chất lượng`, `thành tích`, `trung bình`, `trực tuyến`, `tiên phong`, `Quyết định`, `kiến thức`, `chính xác`, `công nghệ`, `lập trình`, `phiên bản`, `phân tích`, `phần cứng`, `quy trình`, `ràng buộc`, `tương tác`, `biến động`, `phát hành`, `độc quyền`, `nhất quán`, `đa phương`, `năng lực`, `cập nhật`, `kịch bản`, `ngôn ngữ`, `nền tảng`, `phản hồi`, `thay thế`, `thiết kế`, `thu thập`, `tích hợp`, `vận hành`, `xu hướng`, `ứng dụng`, `ngắn hạn`, `sản xuất`, `ngoại lệ`, `ưu tiên`, `bảo mật`, `bắt kịp`, `công cụ`, `dữ liệu`, `mô hình`, `dài hạn`, `phạm vi`, `đòi hỏi`, `đổi mới`, `đầu ra`, `rủi ro`, `tác vụ`, `tối ưu`, `chỉ số`

