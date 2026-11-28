# Các đánh giá công bố năm 2025–2026 cho thấy khoảng cách hiệu năng giữa mô hình ngôn ngữ lớn mã nguồn mở và mô hình đóng thay đổi thế nào, và kết luận có khác nhau tùy bộ đánh giá không?

*Tạo lúc 2026-11-12 00:19 UTC*

## Tóm tắt

Các nguồn nhìn chung đồng ý rằng khoảng cách hiệu năng giữa mô hình mã nguồn mở và mô hình đóng đã thu hẹp đáng kể trong giai đoạn 2025–2026 so với trước đó, nhờ đổi mới kiến trúc, chất lượng dữ liệu huấn luyện và sự tiến bộ của các mô hình Trung Quốc như DeepSeek, Qwen, Kimi và GLM. Trên chỉ số tổng hợp AA Intelligence Index, các mô hình đóng (GPT-5.5, Claude Opus 4.7, Gemini 3.1 Pro) vẫn dẫn đầu và chưa mô hình mở nào vượt qua được, dù khoảng cách đã giảm; tuy nhiên các nguồn chưa thống nhất về độ lớn khoảng cách này, với một số cho rằng mô hình mở tốt nhất (GLM-5.2) chỉ kém vài điểm, trong khi nguồn khác cho rằng nó còn kém cả mô hình đóng cỡ nhỏ tới 26 điểm. Trên các benchmark chuyên biệt như sinh mã (SWE-bench), kết quả không nhất quán: có lúc mô hình đóng (Claude Opus 4.5/4.7, GPT-5.2/5.5) dẫn đầu sít sao, có lúc mô hình mở (GLM-5) lại vượt lên trên tất cả mô hình đóng được so sánh. Trên các tác vụ phức tạp cấp hệ thống (workflow đa tác tử, SWE-Bench Pro), mô hình đóng vẫn giữ lợi thế rõ rệt hơn. Trên bảng xếp hạng Chatbot Arena, mô hình đóng (GPT-4, Claude, và sau này Claude Opus 5.5) tiếp tục dẫn đầu, dù một số mô hình mở/nhỏ hơn (Vicuna-13B) từng đạt điểm gần ngang các mô hình đóng khác. Nhiều phân tích cảnh báo rằng các benchmark truyền thống (MMLU, HumanEval, bộ đánh giá công khai) có thể bị thiên lệch hoặc dễ bị tối ưu hóa, khiến khoảng cách đo được không phản ánh đúng năng lực thực tế, và kết luận về khoảng cách phụ thuộc nhiều vào benchmark cụ thể cũng như cách phân biệt giữa mô hình cơ sở và hệ thống tác nhân. Về mặt thực dụng, nhiều nguồn nhấn mạnh rằng lựa chọn giữa mô hình mở và đóng ngày càng mang tính vận hành (chi phí, khả năng tinh chỉnh, kiến trúc hệ thống, mức độ phù hợp tổ chức) hơn là chỉ dựa vào điểm số benchmark.

## Summary

Sources generally agree that the performance gap between open-source and closed-source LLMs narrowed considerably in 2025–2026, driven by architectural innovation, training data quality, and the rise of Chinese models such as DeepSeek, Qwen, Kimi, and GLM. On the aggregate AA Intelligence Index, closed models (GPT-5.5, Claude Opus 4.7, Gemini 3.1 Pro) still lead and no open model has surpassed them, though the gap has shrunk; sources disagree on the size of this gap, with one claiming the best open model (GLM-5.2) trails by only a few points, while another states it even falls 26 points behind a smaller closed model (Claude Haiku 5.5). On specialized benchmarks like code generation (SWE-bench), results are inconsistent: sometimes closed models (Claude Opus 4.5/4.7, GPT-5.2/5.5) lead narrowly, while on other benchmarks an open model (GLM-5) outperformed all compared closed models. On complex, system-level tasks (multi-agent workflows, SWE-Bench Pro), closed models retain a clearer advantage. On the Chatbot Arena leaderboard, closed models (GPT-4, Claude, later Claude Opus 5.5) continue to lead, though some open/smaller models (Vicuna-13B) have historically come close to other closed models. Many analyses caution that traditional benchmarks (MMLU, HumanEval, public eval sets) may be biased or easily gamed, meaning measured gaps may not reflect real-world usefulness, and conclusions about the gap depend heavily on the specific benchmark and on distinguishing base models from full agentic systems. Practically, several sources emphasize that choosing between open and closed models is increasingly an operational decision—based on cost, fine-tuning ability, system architecture, and organizational fit—rather than simply benchmark scores.

## Độ tin cậy tổng thể

Báo cáo trình bày **44/240 nhận định** thu được — mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có trong log lần chạy.

| Mức xác nhận | Số nhận định |
|---|---|
| Từ 3 nguồn độc lập trở lên | 0 |
| Khoảng 2 nguồn độc lập (dưới 3) | 2 |
| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 0 |
| Chỉ một nguồn | 42 |

Được xác nhận rộng nhất: #25 (≈2.0 nguồn độc lập), #29 (≈2.0 nguồn độc lập).

"Chỉ một nguồn" không có nghĩa là sai — nghĩa là chưa có nguồn thứ hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp.

## Nhận định và bằng chứng

### Bảng xếp hạng LMSYS Chatbot Arena mô hình mã nguồn mở 2025

#### 1. Nhận định

Trong bản cập nhật bảng xếp hạng Chatbot Arena tuần 4, GPT-4 (ChatGPT-4 của OpenAI) đứng vị trí thứ 1 với điểm 1225, là mô hình độc quyền (Proprietary), và Claude-v1 của Anthropic đứng vị trí thứ 2 với điểm 1195, cũng là mô hình độc quyền. [6]

*EN:* In the Chatbot Arena leaderboard update (Week 4), GPT-4 (ChatGPT-4 by OpenAI) ranked 1st with a score of 1225 as a Proprietary model, and Claude-v1 by Anthropic ranked 2nd with a score of 1195, also Proprietary. [6]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 2. Nhận định

Theo cùng bản cập nhật, mô hình độc quyền này đứng trên tất cả các chatbot mã nguồn mở khác, ngoại trừ Vicuna-13B, có điểm Elo cao hơn PaLM 2 là 12 điểm (Vicuna 1054 so với PaLM 2 1042), được xem là gần như hòa tuyệt đối về điểm ELO. [6]

*EN:* According to the same update, this proprietary model ranks above all other open-source chatbots, except for Vicuna-13B, whose Elo is 12 scores higher than PaLM 2 (Vicuna 1054 vs. PaLM 2 1042), which in terms of ELO rating is nearly a virtual tie. [6]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 3. Nhận định

Các mô hình nhỏ hơn như vicuna-7B và mpt-7b-chat đạt được thứ hạng cao trên bảng xếp hạng và thể hiện tốt khi so sánh với các mô hình lớn hơn có số tham số gấp đôi. [6]

*EN:* Several smaller models, including vicuna-7B and mpt-7b-chat, have achieved high ratings on the leaderboard, and these smaller models perform favorably when compared against larger models with doubled parameters. [6]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 4. Nhận định

Theo State of AI Report 2025, một sự kiện đáng chú ý được nêu là việc một phòng thí nghiệm Trung Quốc vượt qua vị trí dẫn đầu vốn do các phòng thí nghiệm Mỹ thống trị trên một bảng xếp hạng lớn, ví dụ như LMArena/Artificial Analysis. [7]

*EN:* According to the State of AI Report 2025, a notable event cited is a Chinese lab overtaking the US lab dominated frontier on a major leaderboard, e.g. LMArena/Artificial Analysis. [7]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 5. Nhận định

Chatbot Arena+ là một nền tảng đối đầu (battle platform) điều khiển bởi tác tử dành cho các mô hình ngôn ngữ lớn, với điểm Bradley-Terry Elo được tính toán từ các phiếu bầu theo cơ chế LLM-as-a-judge. [8]

*EN:* Chatbot Arena+ is an agent-driven battle platform for large language models (LLMs), with Bradley-Terry Elo ratings computed from LLM-as-a-judge votes. [8]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 6. Nhận định

Trên bảng xếp hạng Chatbot Arena+, vị trí dẫn đầu (ký hiệu 🏆) thuộc về Claude Opus 5.5 của Anthropic, với Arena Elo 1526, điểm phong cách (style) 1575, điểm 1320 ở cột tương ứng, giá trị 56 và 93.3, và mô hình này được phân loại là Proprietary. [8]

*EN:* On the Chatbot Arena+ leaderboard, the top position (marked 🏆) belongs to Claude Opus 5.5 by Anthropic, with Arena Elo 1526, style score 1575, a value of 1320 in the corresponding column, values 56 and 93.3, and this model is classified as Proprietary. [8]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Sai lệch phương pháp đánh giá MMLU, HumanEval giữa mô hình mở và đóng

#### 7. Nhận định

Kết luận về khoảng cách hiệu năng giữa mô hình mở và mô hình đóng thay đổi tùy theo bộ đánh giá được sử dụng: trên chỉ số tổng hợp AA Intelligence Index, mô hình mở vẫn không thể vượt qua Claude Opus, trong khi câu hỏi đáng quan tâm hơn là mức độ gần đủ tốt và cho loại tác vụ nào. [1]

*EN:* The conclusion about the performance gap between open and closed models varies depending on the evaluation benchmark used: on the combined AA Intelligence Index, open-weight models still cannot beat Claude Opus, while the more interesting question is how close is good enough, and for which tasks. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 8. Nhận định

Bảng xếp hạng Open LLM Leaderboard của Hugging Face cung cấp các benchmark thời gian thực để so sánh hiệu năng của các mô hình mã nguồn mở trên các tác vụ suy luận, tạo văn bản và đa ngôn ngữ. [2]

*EN:* The Hugging Face Open LLM Leaderboard provides real-time benchmarks comparing the performance of open-source models across reasoning, generation, and multilingual tasks. [2]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 9. Nhận định

Phân tích của Epoch AI cảnh báo rằng các bộ đánh giá công khai có thể làm cho mô hình mở trông tốt hơn thực tế, vì các tập dữ liệu kiểm thử công khai dễ được tối ưu hóa hơn. [9]

*EN:* Epoch AI's analysis warns that public benchmarks may flatter open models because public test sets are easier to optimize against. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 10. Nhận định

Các mô hình mở thường có kết quả gần nhất với mô hình đóng trên các bài kiểm tra sinh mã, nhưng điều này không đồng nghĩa với việc chúng có thể thay thế một tác nhân lập trình tiên phong. [9]

*EN:* Open models often look closest to closed models on code-generation tests, but that is not the same as replacing a frontier coding agent. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 11. Nhận định

Bảng xếp hạng SWE-bench chính thức phân biệt rõ ràng giữa các hệ thống tác nhân phức tạp (trộn lẫn tác nhân, hệ thống truy hồi, phương pháp đa vòng lặp, vòng lặp đánh giá) và các mô hình ngôn ngữ cơ sở được so sánh dưới một khung chạy nhất quán hơn (bash-only); điểm số tác nhân cao hơn có thể phản ánh một mô hình tốt hơn, một hệ thống hỗ trợ tốt hơn, hoặc cả hai. [9]

*EN:* The official SWE-bench leaderboard explicitly distinguishes between complex agentic systems (mixing agents, retrieval systems, multi-rollout methods, and review loops) and base language models compared under a more consistent bash-only scaffold; a higher agent score can reflect a better model, a better harness, or both. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 12. Nhận định

Một báo cáo đánh giá kỹ thuật về các mô hình ngôn ngữ lớn so sánh có hệ thống các mô hình mã nguồn mở và mã nguồn đóng thông qua bốn benchmark chính, bao gồm sinh mã, tích hợp chuỗi công cụ, tương tác trình duyệt và thao tác terminal. [3]

*EN:* A technical evaluation report on large language models systematically compares open-source and closed-source models through four key benchmarks covering code generation, toolchain integration, browser interaction, and terminal operation. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### So sánh hiệu năng LLM mã nguồn mở và đóng 2025

#### 13. Nhận định

Trên AA Intelligence Index, GPT-5.5 dẫn đầu với khoảng 60 điểm, theo sau là Claude Opus 4.7 với 57 điểm; đây được xem là những mô hình mạnh nhất hiện có theo thước đo tổng hợp, và không có mô hình mã nguồn mở nào tiệm cận được trên toàn bộ chỉ số này, kể cả Kimi K2.6 với 54 điểm — khoảng cách 6 điểm trên một benchmark tổng hợp mười đánh giá khắt khe được xem là đáng kể. [1]

*EN:* On the AA Intelligence Index, GPT-5.5 leads with around 60, followed by Claude Opus 4.7 at 57; these are considered the strongest models available by composite measure, and no open-weight model comes close on the full index, including Kimi K2.6 at 54 — a 6-point gap on a benchmark aggregating ten demanding evaluations is considered meaningful. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 14. Nhận định

Trong ngắn hạn, các mô hình mã nguồn mở được dự báo sẽ tiếp tục thu hẹp khoảng cách hiệu năng so với mô hình đóng trong các tác vụ tổng quát. [2]

*EN:* In the short term, open-source models are expected to continue narrowing the performance gap with closed models on general tasks. [2]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 15. Nhận định

Các mô hình đóng nguồn như GPT-4 và Claude 3 cung cấp hiệu năng đáng kể trên nhiều tác vụ tổng quát khác nhau. [2]

*EN:* Closed-source models such as GPT-4 and Claude 3 offer remarkable performance across a wide range of general tasks. [2]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 16. Nhận định

Trên benchmark SWE-bench về sinh mã, mô hình mã nguồn mở GLM-5 đạt 77.8% độ chính xác, vượt trội hơn các mô hình mã nguồn mở khác 3.6 điểm phần trăm, trong khi các mô hình đóng dẫn đầu là Claude Opus 4.5 (80.9%) và GPT-5.2 (80.0%), khiến khoảng cách hiệu năng thu hẹp xuống dưới 3%. [3]

*EN:* On the SWE-bench code generation benchmark, the open-source GLM-5 model achieved 77.8% accuracy, outperforming all other open-source models by 3.6 percentage points, while the closed-source leaders were Claude Opus 4.5 (80.9%) and GPT-5.2 (80.0%), narrowing the performance gap to under 3%. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 17. Nhận định

Trên một benchmark khác, GLM-5 đã đảo ngược xu hướng khi đạt 50.4% độ chính xác, vượt qua tất cả các mô hình đóng nguồn được so sánh gồm Claude Opus 4.5 (43.4%), GPT-5.2 (45.5%) và Gemini 3 Pro (45.8%). [3]

*EN:* On another benchmark, GLM-5 reversed the trend by achieving 50.4% accuracy, surpassing all compared closed-source models, including Claude Opus 4.5 (43.4%), GPT-5.2 (45.5%), and Gemini 3 Pro (45.8%). [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 18. Nhận định

Các mô hình mở như LLaMA-3-70B, Qwen-72B và DeepSeek R1 hiện ngang bằng hoặc vượt mô hình đóng trong một số lĩnh vực cụ thể, đặc biệt là lập trình, toán học và các tác vụ tăng cường truy xuất. [4]

*EN:* Open models such as LLaMA-3-70B, Qwen-72B, and DeepSeek R1 now match or exceed closed models in specific domains, particularly coding, math, and retrieval-augmented tasks. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 19. Nhận định

LLM mã nguồn mở cho phép tinh chỉnh trên dữ liệu chuyên ngành của riêng người dùng, tối ưu hóa cho các tác vụ như phân tích văn bản pháp lý, diễn giải văn bản y tế hoặc tự động hóa hỗ trợ khách hàng; đồng thời sau khi tải về và triển khai, không còn phí theo token hay phí đăng ký, có thể dẫn đến tiết kiệm đáng kể ở quy mô lớn. [5]

*EN:* Open-source LLMs allow fine-tuning on one's own domain-specific data, optimizing for tasks like legal document analysis, medical text interpretation, or customer support automation; and once downloaded and deployed, there are no per-token or subscription fees, which can lead to significant savings at scale. [5]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Báo cáo State of AI 2025: thu hẹp khoảng cách mở - đóng

#### 20. Nhận định

Bốn mô hình mã nguồn mở phát hành từ tháng 2 đến tháng 4 năm 2026 đạt từ 50 điểm trở lên trên chỉ số Artificial Analysis Intelligence Index, trong khi một năm trước các mô hình mở tốt nhất chỉ đạt khoảng đầu 30 điểm. [1]

*EN:* Four open-weight models released between February and April 2026 now score 50 or above on the Artificial Analysis Intelligence Index, while a year ago the best open-weight models were scoring in the low 30s. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 21. Nhận định

Trong các lĩnh vực chuyên biệt như y sinh, luật pháp và quốc phòng, mô hình mã nguồn mở đã dẫn đầu vì hiệu năng không chỉ đo bằng tốc độ xử lý mà còn bởi mức độ phù hợp với các ràng buộc của tổ chức. [2]

*EN:* In niche verticals such as biomedicine, law, and defense, open-source models are already leading because performance is not only about tokens per second but about how well a system fits institutional constraints. [2]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 22. Nhận định

Việc đạt điểm gần tương đương trên một bộ đánh giá không có nghĩa là các sản phẩm có thể thay thế nhau, nhưng nó cho thấy quy tắc lựa chọn cũ rằng mô hình mở luôn yếu hơn nhiều không còn hữu ích nữa. [9]

*EN:* Near-parity on a benchmark does not mean interchangeable products, but it does mean that the rule that open models are always much weaker is no longer a useful selection rule. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 23. Nhận định

Đánh giá kỹ thuật cho thấy xu hướng rõ ràng là các mô hình mã nguồn mở đang thu hẹp khoảng cách năng lực với các mô hình đóng thông qua đổi mới kiến trúc và tối ưu hóa kỹ thuật. [3]

*EN:* The technical evaluation reveals a clear trajectory: open-source models are closing the capability gap with closed-source counterparts through architectural innovation and engineering optimization. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 24. Nhận định

Chất lượng dữ liệu tiền huấn luyện và tinh chỉnh được cho là quan trọng hơn kích thước mô hình, và việc xây dựng các bộ dữ liệu chất lượng cao ở cả hai giai đoạn này có thể là cách tiếp cận chính để giảm kích thước mô hình trong khi vẫn giữ chất lượng cao. [6]

*EN:* High-quality pre-training and fine-tuning datasets are speculated to be more critical than model size, and curating high-quality datasets in both stages seems to be a key approach to reducing model sizes while keeping model quality high. [6]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 25. Nhận định

OpenAI vẫn dẫn đầu nhưng các mô hình mã nguồn mở từ Trung Quốc như DeepSeek, Qwen và Kimi đã thu hẹp khoảng cách, chỉ còn kém vài điểm trên các bài kiểm tra về suy luận và lập trình, khiến Trung Quốc trở thành vị trí thứ hai đáng tin cậy và phổ biến. [7][10]

*EN:* OpenAI still leads, but China’s DeepSeek, Qwen, and Kimi have closed the gap, sitting within a few points on reasoning and coding, making China a credible and popular number two. [7][10]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Chỉ số chất lượng mô hình AI theo Artificial Analysis 2025

#### 26. Nhận định

Theo Artificial Analysis, chỉ số Artificial Analysis Intelligence Index hiện có mức trần là 57, với ba mô hình đóng — Claude Opus 4.7, Gemini 3.1 Pro Preview và GPT-5.5 — cùng nằm trong dải điểm này. [1]

*EN:* According to Artificial Analysis, the Artificial Analysis Intelligence Index currently sits at a ceiling of 57, with three closed-source models — Claude Opus 4.7, Gemini 3.1 Pro Preview, and GPT-5.5 — all landing in that band. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 27. Nhận định

Về khoảng cách giữa mô hình mở và đóng trên chỉ số này, hai nguồn chưa thống nhất: một bên nêu GLM-5.2 là mô hình open weights dẫn đầu trên Artificial Analysis Intelligence Index v4.1 với điểm số 51, vượt qua MiniMax-M3 (44), DeepSeek V4 Pro (max, 44) và Kimi K2.6 (43); trong khi bên còn lại cho rằng mô hình open model tốt nhất đã phát hành trọng số có điểm số thấp hơn cả Claude Haiku 5.5 (36 điểm) và bị bỏ xa 26 điểm. [14][15]

*EN:* Regarding the gap between open and proprietary models on this index, the two sources disagree: one states that GLM-5.2 is the leading open weights model on the Intelligence Index v4.1 at 51, ahead of MiniMax-M3 (44), DeepSeek V4 Pro (max, 44), and Kimi K2.6 (43), while the other claims the best open-weight-released model scores lower than even Claude Haiku 5.5 (36 points) and trails by 26 points. [14][15]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 28. Nhận định

Artificial Analysis cũng ghi nhận GLM-5.2 dẫn đầu tất cả các mô hình trọng số mở trên GDPval-AA v2 — thước đo chính cho hiệu năng tác tử thực tế — với điểm 1524, vượt MiniMax-M3 (1418) và DeepSeek V4 Pro (max, 1328), và gần ngang bằng GPT-5.5 (xhigh, 1514). [14]

*EN:* Artificial Analysis also noted that GLM-5.2 leads all open weights models on GDPval-AA v2 — their primary metric for real-world agentic performance — at 1524, ahead of MiniMax-M3 (1418) and DeepSeek V4 Pro (max, 1328), and effectively level with GPT-5.5 (xhigh, 1514). [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 29. Nhận định

Artificial Analysis đã đặt GLM-5.2 trên đường biên Pareto về trí tuệ so với chi phí, nhưng cũng phát hiện nó tiêu thụ nhiều token đầu ra hơn cho mỗi tác vụ so với một số mô hình mở khác, cho thấy GLM-5.2 nằm ngoài góc phần tư hấp dẫn nhất trên biểu đồ Intelligence vs Output Tokens, và vì vậy các so sánh trong thực tế sản xuất nên dùng chi phí trên mỗi tác vụ hoàn thành thay vì chỉ dựa vào giá trên mỗi triệu token. [9][14]

*EN:* Artificial Analysis placed GLM-5.2 on the intelligence-versus-cost Pareto frontier, but also found that it consumed more output tokens per task than several open peers, with GLM-5.2 sitting off the most attractive quadrant on the Intelligence vs Output Tokens chart — meaning production comparisons should use cost per completed task, not just price per million tokens. [9][14]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 30. Nhận định

Theo Red Hat Developer, dựa trên chỉ số trí tuệ trên Artificial Analysis, hai mô hình mở đạt điểm cao nhất là Kimi K2 từ Moonshot AI và gpt-oss từ OpenAI. [16]

*EN:* According to Red Hat Developer, based on the intelligence score on Artificial Analysis, the two open models with the highest scores are Kimi K2 from Moonshot AI and gpt-oss from OpenAI. [16]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 31. Nhận định

Trong một phân tích riêng về việc các mô hình mở có đang bắt kịp hay không, phần lớn điểm benchmark được nhóm tác giả tự chạy bằng nền tảng đánh giá của Prime Intellect — cụ thể là environments hub và evals harness trong Prime-RL — còn phần còn lại lấy từ các lượt chạy của Artificial Analysis và bảng xếp hạng DeepSWE của Datacurve. [11]

*EN:* In a separate analysis examining whether open models are catching up, most of the benchmark scores were run by the authors themselves using Prime Intellect's evaluation stack — specifically their environments hub and the evals harness included in Prime-RL — with the rest coming from runs by Artificial Analysis and Datacurve's DeepSWE leaderboard. [11]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 32. Nhận định

Để tính điểm tổng hợp trong phân tích đó, kết quả tốt nhất của mỗi kỷ nguyên được chuẩn hóa về 100 và các mô hình khác được chấm điểm tương đối dựa trên trung bình cộng trọng số bằng nhau của bốn benchmark. [11]

*EN:* To compute the composite score in that analysis, each era's best result was normalized to 100 and every other model was scored relative to that, with the composite score representing the equal-weight average of the four benchmarks. [11]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### So sánh hiệu năng Llama, DeepSeek, Qwen với GPT-5, Claude, Gemini

#### 33. Nhận định

Trên bài đánh giá khó hơn là SWE-Bench Pro, Claude Opus 4.7 dẫn đầu với 64.3%, trong khi mô hình mở gần nhất là Kimi K2.6 đạt 58.6% (ngang bằng GPT-5.5), cho thấy mô hình đóng vẫn giữ lợi thế khoảng 6 điểm trong tác vụ xử lý mã nguồn phức tạp cấp kho lưu trữ. [1]

*EN:* On the harder SWE-Bench Pro evaluation, Claude Opus 4.7 leads at 64.3%, while the closest open-weight model, Kimi K2.6, reaches 58.6% (tied with GPT-5.5), showing closed models still hold a roughly 6-point edge on complex repository-level code tasks. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 34. Nhận định

Trong thử nghiệm độc lập về quy trình làm việc đa tác tử phức tạp (FlowGraph), Claude Opus 4.7 đạt 91/100 so với 68/100 của Kimi K2.6, với khoảng cách tập trung ở xử lý lease, lập lịch xuyên nhiều lượt chạy và truyền trực tiếp SSE — những phần mà các bộ benchmark tiêu chuẩn không kiểm tra. [1]

*EN:* In an independent head-to-head FlowGraph workflow orchestration test, Claude Opus 4.7 scored 91/100 versus Kimi K2.6’s 68/100, with the gap concentrated in lease handling, cross-run scheduling, and live SSE streaming — parts that standard benchmarks do not test. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 35. Nhận định

Trong so sánh hiệu năng, mô hình mã nguồn mở GLM-5 đạt 50.4% độ chính xác, vượt qua tất cả các mô hình đóng được đối chiếu: Claude Opus 4.5 đạt 43.4%, GPT-5.2 đạt 45.5% và Gemini 3 Pro đạt 45.8%. [3]

*EN:* In the performance comparison, the open-source model GLM-5 reversed trends with 50.4% accuracy, surpassing all compared closed-source models: Claude Opus 4.5 at 43.4%, GPT-5.2 at 45.5%, and Gemini 3 Pro at 45.8%. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 36. Nhận định

o1-preview được phát hành ngày 12 tháng 9 năm 2024 và vượt qua nhiều ngưỡng điểm trên các benchmark khác nhau; khi DeepSeek R1 vượt qua nhiều ngưỡng tương tự vào ngày 20 tháng 1 năm 2025, khoảng cách hiệu năng đo được tại thời điểm đó được tính là khoảng 4,3 tháng. [13]

*EN:* o1-preview was released on 12 September 2024 and crossed several thresholds across various benchmarks; when DeepSeek R1 crossed several of the same thresholds on 20 January 2025, the measured performance gap at that point was counted as about 4.3 months. [13]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 37. Nhận định

Khi phân tích chỉ giới hạn ở các mô hình mở của Trung Quốc, kết quả cơ bản giống với phân tích chính, chỉ có vài ngoại lệ, tính từ mốc Llama 3.1 (tháng 7 năm 2024), nhưng trước mốc đó thì khoảng cách lớn hơn đáng kể trong phân tích chỉ-Trung Quốc. [13]

*EN:* When the analysis is restricted to Chinese open models only, the results are basically the same, with only a few exceptions, back to Llama 3.1 (July 2024), but before this point the gap is notably larger in the Chinese-only analysis. [13]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 38. Nhận định

Qwen2.5-72B đạt mức hiệu năng tiệm cận GPT-4o dù chỉ có số tham số bằng một phần sáu của mức 405B và được tiền huấn luyện trên 18 nghìn tỷ token. [11]

*EN:* Qwen2.5-72B landed within striking distance of GPT-4o at a sixth of the 405B parameter count, pre-trained on 18T tokens. [11]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### So sánh mô hình ngôn ngữ lớn mã nguồn mở và đóng 2025-2026

#### 39. Nhận định

Cuộc tranh luận giữa mô hình ngôn ngữ lớn mã nguồn mở và mã nguồn đóng trong năm 2025 không còn mang tính ý thức hệ mà đã chuyển sang tính vận hành, bởi việc lựa chọn mô hình chính là lựa chọn kiến trúc hệ thống. [2]

*EN:* The debate between open-source and closed-source large language models in 2025 is no longer ideological but operational, since model selection is itself an architectural decision. [2]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 40. Nhận định

Quyết định giữa mô hình mở và đóng không dựa trên điểm số benchmark hiện tại mà phụ thuộc vào thiết kế hệ thống, mức độ trưởng thành của tổ chức và sự phù hợp dài hạn giữa hạ tầng AI và kiến trúc doanh nghiệp. [2]

*EN:* The decision between open and closed models is not about current benchmark scores but about system design, organizational maturity, and long-term alignment between the AI stack and enterprise architecture. [2]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 41. Nhận định

Một báo cáo kỹ thuật đã so sánh toàn diện hiệu năng giữa mô hình ngôn ngữ lớn mã nguồn mở và mã nguồn đóng trên bốn benchmark quan trọng, cho thấy những tiến bộ đáng kể của kiến trúc mã nguồn mở và khả năng cạnh tranh ngày càng tăng của chúng trước các hệ thống độc quyền. [3]

*EN:* A technical report provided a comprehensive performance comparison between open-source and closed-source large language models across four critical benchmarks, revealing significant advancements in open-source architectures and their growing competitiveness against proprietary systems. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 42. Nhận định

Lịch sử mô hình ngôn ngữ lớn được chia thành ba kỷ nguyên gồm mở rộng quy mô sớm, suy luận và agentic, mỗi kỷ nguyên đại diện cho một bước nhảy vọt về tính hữu dụng của mô hình. [11]

*EN:* The history of large language models has been divided into three eras — early scaling, reasoning, and agentic — each representing a step-function increase in model utility. [11]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 43. Nhận định

Không có gì giữ bí mật mãi mãi, đặc biệt khi xét đến yếu tố chưng cất kiến thức, nên vấn đề chỉ là mất bao lâu để mô hình mã nguồn mở bắt kịp mô hình đóng. [11]

*EN:* Nothing stays secret forever, especially when factoring in distillation, so it is only a question of how long it takes for open models to catch up with closed ones. [11]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 44. Nhận định

Theo một phân tích về năm 2026, không có mô hình nào dẫn đầu toàn diện cả bốn tiêu chí lập trình, suy luận, tốc độ và chi phí; các mô hình đóng tiên phong như GPT-5.6, Claude Opus 4.8 và Gemini 3.1 Pro luân phiên dẫn đầu về suy luận và lập trình theo từng tháng, trong khi các mô hình trọng số mở như DeepSeek V4 và Qwen3.7 Max đã thu hẹp phần lớn khoảng cách chất lượng trong khi chi phí chỉ bằng một phần nhỏ trên mỗi token. [12]

*EN:* According to an analysis of 2026, no single model wins on all four criteria of coding, reasoning, speed, and cost; frontier closed models such as GPT-5.6, Claude Opus 4.8, and Gemini 3.1 Pro trade the lead in reasoning and coding benchmarks month to month, while open-weight models like DeepSeek V4 and Qwen3.7 Max have closed most of the quality gap while costing a fraction as much per token. [12]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Thông tin liên quan khác

#### 45. Nhận định

Bằng chứng hiện có không cho thấy một kết luận cụ thể về việc khoảng cách hiệu năng giữa mô hình ngôn ngữ lớn mã nguồn mở và mô hình đóng thay đổi ra sao trong các đánh giá công bố năm 2025–2026; thay vào đó, bằng chứng chỉ ra rằng bản thân việc đo lường bằng các bộ đánh giá truyền thống đang gặp vấn đề. [17][18]

*EN:* The available evidence does not show a specific conclusion about how the performance gap between open-source and closed large language models changed in evaluations published in 2025-2026; instead, the evidence indicates that the measurement process itself using traditional evaluation benchmarks is problematic. [17][18]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 46. Nhận định

Theo một nhận định, các benchmark truyền thống như trắc nghiệm QA hay hoàn thành câu có tương quan kém với cảm nhận thực tế về việc mô hình có thực sự hữu ích cho các tác vụ thực hay không. [17]

*EN:* According to one claim, traditional benchmarks such as multiple-choice QA or sentence completion poorly correlate with the real-world sense of whether a model is actually useful for real tasks. [17]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 47. Nhận định

Báo cáo AI Index 2026 cho biết điểm mới trong ấn bản này là theo dõi việc AI đang được kiểm tra tham vọng hơn trên các khía cạnh suy luận, an toàn và thực thi tác vụ thực tế, đồng thời lý giải vì sao các phép đo này ngày càng khó tin cậy. [18]

*EN:* The AI Index 2026 report states that, new in this edition, it tracks how AI is being tested more ambitiously across reasoning, safety, and real-world task execution, and why those measurements are increasingly difficult to rely on. [18]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

## Các điểm nguồn không thống nhất

- **kết luận ngược nhau** — Nguồn A cho rằng khoảng cách giữa mô hình mở và đóng đạt đỉnh gần 10 tháng vào tháng 12/2024 và sau đó thu hẹp lại còn 2-3,5 tháng, trong khi nguồn B kết luận khoảng cách nhỏ nhất vào khoảng tháng 1/2025 và kể từ đó lại ngày càng nới rộng.
  - https://yaroslavvb.github.io/artificial-analysis-oss-lag: The gap peaked near 10 months around DeepSeek V3 (Dec 2024) and has since tightened to ~2–3.5 months as DeepSeek, Kimi, Z AI and MiniMax began shipping close behind the frontier
  - [13]: We also find that the gap was smallest around the time of DeepSeek R1, in Jan 2025, and since then the gap has been growing.

- **kết luận ngược nhau** — Bên A nêu GLM-5.2 là mô hình open weights dẫn đầu với 51 điểm (hơn MiniMax-M3 44 điểm, DeepSeek V4 Pro 44 điểm), trong khi bên B cho rằng mô hình open model tốt nhất đã phát hành trọng số có điểm số thấp hơn cả Claude Haiku 5.5 (36 điểm) và bị bỏ xa 26 điểm.
  - [14]: GLM-5.2 is the leading open weights model on the Intelligence Index v4.1.** At 51, it leads MiniMax-M3 (44), DeepSeek V4 Pro (max, 44) and Kimi K2.6 (43
  - [15]: The best model whose weights are already available now sits 26 points behind the leader. Even Anthropic’s small, inexpensive Claude Haiku 5.5, with 36 points, beats every open model with released weights.

## Nhận định khác chưa đưa vào thân bài

196 nhận định dưới đây có bằng chứng nhưng không được viết thành câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần kiểm thêm, không phải kết luận.

**So sánh hiệu năng LLM mã nguồn mở và đóng 2025**

- Theo phân tích của Epoch AI vào tháng 5 năm 2026, các mô hình mã nguồn mở tốt nhất đã tụt hậu so với mô hình đóng tiên phong trung bình khoảng bốn tháng kể từ tháng 1 năm 2026, tương đương khoảng cách trung bình tám điểm trên chỉ số ECI tổng hợp. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Khoảng cách giữa mô hình mở và mô hình đóng không phải là một con số cố định mà thay đổi tùy theo từng tác vụ như lập trình, tác nhân, suy luận, chi phí, quyền riêng tư và triển khai. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên bảng xếp hạng Intelligence Index (chỉ số tổng hợp về suy luận và kiến thức), mô hình mở tốt nhất đạt 32.6 điểm trong khi mô hình đóng tốt nhất đạt 60.0 điểm, tạo ra khoảng cách 27.4 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên bài kiểm tra Terminal-Bench 2.1 (làm việc dài hạn trong môi trường terminal), mô hình mở đạt 84% so với 91% của mô hình đóng, khoảng cách là 7 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên bài kiểm tra SciCode (lập trình khoa học), mô hình mở đạt 61% so với 67% của mô hình đóng, khoảng cách là 6 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên bài kiểm tra AA-LCR (suy luận ngữ cảnh dài), mô hình mở đạt 88%, vượt qua mô hình đóng ở mức 86% với khoảng cách +2 nghiêng về phía mô hình mở. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên bài kiểm tra GPQA Diamond (suy luận khoa học cấp độ sau đại học), mô hình mở đạt 93% so với 96% của mô hình đóng, khoảng cách chỉ còn 3 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://whatllm.org/blog/open-source-vs-proprietary-llms-2026)
- Trên benchmark tương tác trình duyệt BrowseComp, mô hình mã nguồn mở GLM-5 dẫn đầu với 75.9% độ chính xác, bỏ xa đối thủ gần nhất 18.1 điểm phần trăm. — EEC 1.0 ⚠, 1 nguồn: [1](https://intl.cloud.baidu.com/article/8746387)
- Trên benchmark thao tác terminal Terminal-Bench, các mô hình mã nguồn mở và đóng thể hiện sự ngang bằng, với GLM-5 đạt 56.2%, Claude Opus 4.5 đạt 59.3% và GPT-5.2 đạt 54.0%. — EEC 1.0 ⚠, 1 nguồn: [1](https://intl.cloud.baidu.com/article/8746387)
- Trên các bộ đánh giá riêng tư (private benchmarks), mô hình mã nguồn mở hiện tụt hậu khoảng 8-10 tháng so với mô hình đóng tiên phong, trong khi trên các bộ đánh giá công khai khoảng cách này chỉ khoảng 4-6 tháng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Khoảng cách giữa mô hình mở và mô hình đóng đạt mức nhỏ nhất vào khoảng thời gian ra mắt DeepSeek R1 (tháng 1 năm 2025) và kể từ đó khoảng cách đang gia tăng trở lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Các mô hình mã nguồn mở như Kimi K2 đạt hoặc vượt qua các mô hình đóng (proprietary) trong một số bộ đánh giá nhất định. — EEC 1.0 ⚠, 1 nguồn: [1](https://developers.redhat.com/articles/2026/01/07/state-open-source-ai-models-2025)
- Khoảng cách giữa mô hình mã nguồn mở và đóng thay đổi theo chu kỳ: đầu mỗi kỷ nguyên, một phòng thí nghiệm tiên phong tạo ra bước nhảy vọt, sau đó các bên khác sao chép và thu hẹp khoảng cách. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Xu hướng rõ ràng là với mỗi thế hệ mới, thời gian để mô hình mã nguồn mở bắt kịp mô hình đóng đầu tiên của kỷ nguyên đó giảm đi một nửa. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Trong kỷ nguyên 1 (2022-2024), Llama-2-70B có điểm tổng hợp 39.9 so với 75.7 của GPT-3.5 Turbo, tạo ra khoảng cách đáng kể ban đầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Phải đến khi Llama-3.1-405B ra mắt vào tháng 7 năm 2024, mô hình mở mới thu hẹp được khoảng cách với GPT-3.5 Turbo, đạt điểm tổng hợp 86. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- DeepSeek V3 đã bắt kịp khả năng của mô hình đóng cuối cùng trong kỷ nguyên 1 là GPT-4o vào tháng 12 năm 2024, với điểm số lần lượt là 95.5 và 94.1. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Trong kỷ nguyên 2 (suy luận), khoảng cách ban đầu giữa mô hình mở và đóng nhỏ hơn nhiều so với kỷ nguyên trước, chỉ chênh lệch 12.1 điểm thay vì 35.8 điểm, nhờ sự xuất hiện của DeepSeek R1. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Điểm kiểm tra R1-0528 đã thu hẹp khoảng cách ban đầu của kỷ nguyên suy luận vào tháng 5 năm 2025 với điểm số 78, mất 8.5 tháng để lấp đầy khoảng cách 12.1 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Trong kỷ nguyên 3 (agentic), khoảng cách khép lại nhanh hơn bất kỳ kỷ nguyên nào trước đó: Kimi K2.6 vượt Opus 4.5 trong 4.8 tháng và GLM-5.2 vượt GPT-5.2 trong 6 tháng. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Các mô hình mã nguồn mở như DeepSeek V4 và Qwen3.7 Max đã thu hẹp phần lớn khoảng cách chất lượng so với các mô hình đóng tiên phong, đồng thời có chi phí trên mỗi token thấp hơn nhiều. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- DeepSeek V4 Pro, một mô hình trọng số mở cấp phép MIT, đạt điểm SWE-bench Verified khoảng 80%, tiệm cận các mô hình đóng tiên phong nhưng chi phí thấp hơn khoảng 30–35 lần trên mỗi triệu token. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Trên một số bộ đánh giá, DeepSeek V4 Pro chỉ kém các mô hình đóng tiên phong như GPT-5.6 và Claude Opus 4.8 từ 10 đến 15 điểm trong khi chi phí thấp hơn khoảng 30 lần trên mỗi triệu token. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Đối với các bài toán khó nhất, các mô hình đóng tiên phong vẫn giữ được lợi thế đo lường được so với DeepSeek. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Mô hình mã nguồn mở (trọng số tải về) cho phép tự vận hành hoặc dùng dịch vụ lưu trữ, nhưng điều này thay đổi trách nhiệm về cập nhật, bảo mật, dung lượng và hỗ trợ so với API quản lý của mô hình đóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Trọng số mở không đồng nghĩa với việc sử dụng không giới hạn, minh bạch hoàn toàn về huấn luyện hay tuân thủ pháp luật; tương tự, mô hình quản lý (đóng) cũng không tự động đảm bảo điều khoản phù hợp với yêu cầu dữ liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Tuyên bố ở cấp độ họ mô hình như "tốt nhất cho lập trình" che giấu sự khác biệt giữa các phiên bản, cài đặt và khối lượng công việc thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Khoảng cách hiệu năng giữa mô hình mã nguồn mở và mô hình đóng đạt đỉnh gần 10 tháng vào khoảng thời gian DeepSeek V3 ra mắt (tháng 12/2024), sau đó thu hẹp xuống còn khoảng 2–3,5 tháng khi các nhà phát triển như DeepSeek, Kimi, Z AI và MiniMax bắt đầu phát hành mô hình sát với đường biên công nghệ. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Trong tổng số 324 mô hình mã nguồn mở được theo dõi, chỉ có 23 mô hình đủ tiêu chuẩn là "frontier-pusher", tức vượt qua mọi mô hình mã nguồn mở được phát hành trước đó về chỉ số trí tuệ. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Trên bài đánh giá FrontierCode 2.0, DeepSeek V4.1 Flash 1017 là mô hình trọng số mở đạt điểm cao nhất với 28%, kém mô hình dẫn đầu (Claude Opus 5.5, 46%) tới 18 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Trên bài đánh giá Terminal-Bench-Science, mô hình mở có trọng số đã phát hành tốt nhất là DeepSeek V4.1 Flash 1017 chỉ đạt 13%, và phần lớn các mô hình trọng số mở được kiểm tra đều dưới 10%. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Năm mô hình dẫn đầu bảng xếp hạng Artificial Analysis Intelligence Index v5 đều thuộc về Anthropic và OpenAI, với Claude Opus 5.5 (max) đứng đầu ở mức 58 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Các mô hình đóng vẫn dẫn đầu trên các bảng đánh giá tổng hợp, đặc biệt về suy luận tổng quát và tác vụ nhiều bước. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Hệ thống độc quyền tiếp tục đứng đầu các đánh giá tổng hợp kiểu ELO về suy luận và tuân thủ chỉ dẫn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Các mô hình LLM mã nguồn mở đang giúp san bằng khoảng cách, cho phép các startup, nhà nghiên cứu và tổ chức có ngân sách nhỏ hơn tham gia vào phát triển AI tiên tiến. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Mô hình mã nguồn đóng được ví như một chiếc xe sang hiệu năng cao nhưng bị niêm phong dưới nắp capo, trong khi mô hình mã nguồn mở giống bộ kit xe đua có thể tùy chỉnh hoàn toàn theo thông số riêng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Trong bảng xếp hạng, các mô hình mã nguồn mở hoặc giấy phép mở như Kimi-K3.1-Pro (Modified MIT) đạt Arena Elo 1519, ngang hàng với các mô hình độc quyền hàng đầu như GPT-6 Astra (1520) và Claude Fable 5.1 (1520). — EEC 1.0 ⚠, 1 nguồn: [1](https://openlm.ai/chatbot-arena)
- Mô hình MiMo-V2.6-Pro với giấy phép MIT đạt Arena Elo 1507, tương đương với các mô hình độc quyền như Grok-4.7 (1507) và Muse Spark 1.3 (1507). — EEC 1.0 ⚠, 1 nguồn: [1](https://openlm.ai/chatbot-arena)
- Các mô hình DeepSeek sử dụng giấy phép MIT như DeepSeek-V4.1-Flash và DeepSeek-V4-Pro đạt Arena Elo lần lượt là 1503 và 1502, nằm trong nhóm huy chương bạc cùng nhiều mô hình độc quyền. — EEC 1.0 ⚠, 1 nguồn: [1](https://openlm.ai/chatbot-arena)
- Qwen3.8-Max với giấy phép Qwen3 đạt Arena Elo 1506, bằng với GLM-5.3 (MIT) và cao hơn một số mô hình độc quyền như GPT-5.6 Terra (1505). — EEC 1.0 ⚠, 1 nguồn: [1](https://openlm.ai/chatbot-arena)
- Khoảng cách ECI trung bình giữa mô hình mở và mô hình đóng là 8 điểm, tương đương khoảng cách giữa GPT-5 và GPT-5.5. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/data-insights/open-closed-eci-gap)
- Trên các benchmark hiện tại, GPT-4o và Claude 3.5 Opus dẫn đầu về suy luận tổng quát (MMLU 87-90%), trong khi DeepSeek-R1 và OpenAI o3 dẫn đầu về suy luận toán học (MATH trên 90%). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Llama 3 405B thu hẹp khoảng cách với các mô hình mã nguồn đóng nhưng vẫn chưa theo kịp chúng ở những tác vụ suy luận khó nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Các mô hình suy luận như o3 và DeepSeek-R1 thống trị MATH và GPQA nhưng có thể không dẫn đầu trên các benchmark hội thoại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Mô hình mở tốt nhất chỉ kém mô hình đóng dẫn đầu 3 điểm trên bảng xếp hạng, với chi phí bằng 60% so với mô hình đóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Mô hình đóng xử lý được các tác vụ kéo dài 8 đến 12 giờ, trong khi mô hình mở cần khoảng 4 tháng để đạt được mức đó; thời gian nhân đôi hiệu năng của mô hình mở là 3,9 tháng so với 5,5 tháng của mô hình đóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Trong các tác vụ agent trên terminal, mô hình mở K3 đạt 88,3 điểm so với 88,8 của Sol, thắng trên Program Bench, SpreadsheetBench 2 và BrowseComp, nhưng thua FrontierSWE với 81,2 so với 86,6 của Fable 5. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Khoảng cách hiệu năng giữa mô hình đóng và mô hình mở trên các bộ đánh giá đã thu hẹp liên tục trong hai năm qua. — EEC 1.0 ⚠, 1 nguồn: [1](https://davefriedman.substack.com/p/closed-source-vs-open-source-ai-a)
- Các mô hình tiên phong (đóng) vẫn dẫn đầu ở những tác vụ khó nhất như lập trình agentic phức tạp, xâu chuỗi công cụ nhiều bước và quy trình dài hạn đòi hỏi độ tin cậy cao, nhưng danh sách các tác vụ mà chúng dẫn đầu có ý nghĩa đang ngắn dần mỗi quý. — EEC 1.0 ⚠, 1 nguồn: [1](https://davefriedman.substack.com/p/closed-source-vs-open-source-ai-a)
- Các mô hình mã nguồn mở mới như Tulu-2-DPO-70B và Yi-34B-Chat dẫn đầu nhóm mã nguồn mở và đạt hiệu năng gần với GPT-3.5. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-12-07-leaderboard)
- Việc tinh chỉnh mô hình Mistral 7B đã tạo ra các mô hình như Zephyr, OpenChat-3.5, Starling-lm-7b-alpha và OpenHermes-2.5-Mistral-7b, tất cả đều thể hiện hiệu năng ấn tượng dù quy mô nhỏ hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-12-07-leaderboard)
- Các mô hình mã nguồn mở (open-weight) đang có sức cạnh tranh cao hơn bao giờ hết, trong khi các mô hình hàng đầu gần như không thể phân biệt được với nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf)
- Khoảng cách hiệu năng giữa mô hình mã nguồn mở và mô hình đóng đã mở rộng trở lại vào năm 2025 sau khi thu hẹp ngắn hạn trong năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Tính đến tháng 3 năm 2026, mô hình đóng hàng đầu dẫn trước mô hình mở hàng đầu 3,3%, tăng so với mức 0,5% vào tháng 8 năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- GLM-5.2 cải thiện so với GLM-5.1 trên hầu hết các bài đánh giá, đặc biệt là suy luận khoa học trên CritPt (tăng 16 điểm lên 21%) và HLE (tăng 12 điểm lên 40%), cùng với AA-LCR, tau3 banking, SciCode, TerminalBench v2.1 và GPQA Diamond. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/glm-5-2-is-the-new-leading-open-weights-model-on-the-artificial-analysis-intelligence-index)
- Mô hình Beam của Reflection đạt 30 điểm trên Artificial Analysis Intelligence Index, xếp thứ 2 trong số các mô hình trọng số mở của Mỹ tính đến tháng 10 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/glm-5-2-is-the-new-leading-open-weights-model-on-the-artificial-analysis-intelligence-index)
- GLM-5.2 là mô hình mã nguồn mở (open weights) do Z.ai (Zhipu AI) phát hành ngày 16 tháng 6 năm 2026, đạt điểm ECI 153 và xếp hạng 51 trong số 237 mô hình được theo dõi. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/models/glm-5-2)
- Tại thời điểm phát hành, GLM-5.2 xếp hạng 15 trong số 195 mô hình được theo dõi trên bảng đánh giá. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/models/glm-5-2)
- Các mô hình AI mở của Trung Quốc như DeepSeek và Kimi K3 đã thu hẹp khoảng cách hiệu năng với các mô hình đóng của Mỹ nhờ khả năng cải thiện nhanh chóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.americanactionforum.org/insight/rethinking-the-open-source-ai-debate)
- Mô hình đóng nguồn như GPT-4 mang lại hiệu năng tiên tiến nhất (state-of-the-art), trong khi các khung mã nguồn mở như LLaMA và Mixtral đạt được kết quả cạnh tranh thông qua các kỹ thuật như tinh chỉnh chỉ thị và LoRA. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2412.12004v3)
- Bằng chứng thực nghiệm cho thấy việc mở rộng quy mô không giới hạn sẽ mang lại lợi ích giảm dần sau một ngưỡng nhất định, khiến nghiên cứu chuyển hướng sang tối ưu hóa các mô hình huấn luyện để cải thiện hiệu quả mà không tốn quá nhiều tài nguyên tính toán. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2412.12004v3)
- Các mô hình mã nguồn mở như LLaMA và Mistral thách thức sự thống trị của các mô hình đóng như GPT-3.5 và đã vươn lên dẫn đầu các bảng xếp hạng hiệu năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://datasciencedojo.com/blog/open-source-llm)
- Việc công khai mô hình cho phép các nhà nghiên cứu và phát triển cải tiến chúng, giúp các mô hình này đứng đầu các bảng xếp hạng hiệu năng. — EEC 1.0 ⚠, 1 nguồn: [1](https://datasciencedojo.com/blog/open-source-llm)

**Bảng xếp hạng LMSYS Chatbot Arena mô hình mã nguồn mở 2025**

- Trong bảng xếp hạng Chatbot Arena ELO, Llama 3 405B nằm trong Top 15 và Llama 3 70B nằm trong Top 20, trong khi các mô hình đóng như GPT-4o và Claude 3.5 Opus đều nằm trong Top 3. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- DeepSeek-R1 là mô hình mở nằm trong Top 10 của bảng xếp hạng Chatbot Arena ELO. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Trên LMArena Frontend Code Arena, mô hình K3 ra mắt ở vị trí dẫn đầu với 1679 Elo, vượt trội trong sáu trên bảy lĩnh vực frontend cũng như lập trình, tuân thủ chỉ dẫn và kiến thức chung. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Bảng xếp hạng công khai của Chatbot Arena chỉ bao gồm các mô hình mà bên thứ ba có thể tiếp cận được, cụ thể là mô hình có trọng số mở, hoặc khả dụng qua API công khai, hoặc khả dụng dưới dạng dịch vụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2024-03-01-policy)
- Tính đến tháng 12 năm 2023, Tulu-2-DPO-70B và Yi-34B-Chat là các mô hình mã nguồn mở đạt trạng thái nghệ thuật (SoTA) mới trên Chatbot Arena. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-12-07-leaderboard)
- Chatbot Arena đã triển khai hơn 45 mô hình và thu thập hơn 130.000 phiếu bầu hợp lệ từ người dùng để xếp hạng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-12-07-leaderboard)
- Trên bảng xếp hạng Elo của Chatbot Arena, GPT-4-Turbo (độc quyền) đạt 1217 điểm, trong khi Tulu-2-DPO-70B (mã nguồn mở) đạt 1105 điểm và Yi-34B-Chat (mã nguồn mở) đạt 1102 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-12-07-leaderboard)
- Tính đến đầu năm 2025, Chatbot Arena đã thu thập hơn 2 triệu phiếu bầu của con người trên hàng trăm mô hình, trở thành bộ dữ liệu đánh giá theo sở thích con người lớn nhất cho LLM và bảng xếp hạng tại chat.lmsys.org (sau là arena.lmsys.org) đã trở thành tiêu chuẩn thực tế để so sánh chất lượng mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://braindrip.blog/courses/llm-concepts/10-evaluation/chatbot-arena)
- OpenAI, Google, Anthropic, Meta và Mistral đều trích dẫn thứ hạng Chatbot Arena trong các thông báo mô hình và báo cáo kỹ thuật của họ. — EEC 1.0 ⚠, 1 nguồn: [1](https://braindrip.blog/courses/llm-concepts/10-evaluation/chatbot-arena)
- Năm 2024, LMSYS mở rộng sang các bảng xếp hạng theo danh mục cụ thể và phát hiện thứ hạng mô hình thay đổi đáng kể theo từng lĩnh vực; một mô hình đứng thứ nhất tổng thể có thể chỉ đứng thứ năm về lập trình và thứ hai về viết sáng tạo. — EEC 1.0 ⚠, 1 nguồn: [1](https://braindrip.blog/courses/llm-concepts/10-evaluation/chatbot-arena)
- Sáu trong số mười mô hình hàng đầu trên bảng xếp hạng Arena hiện là mô hình đóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Tính đến tháng 3 năm 2026, các công ty Anthropic (1.503), xAI (1.495), Google (1.494), OpenAI (1.481), Alibaba (1.449) và DeepSeek (1.424) đều nằm ở nhóm đầu bảng xếp hạng Elo của Arena. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)

**Báo cáo State of AI 2025: thu hẹp khoảng cách mở - đóng**

- Sự khác biệt về kết quả giữa bộ đánh giá riêng tư và công khai cho thấy các nhà phát triển mô hình mở có thể chưa lọc hết dữ liệu đánh giá hoặc đang huấn luyện theo bài kiểm tra (training to the test). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Khoảng cách hiệu năng trên các tác vụ thực tế có thể còn lớn hơn cả những gì được đo lường bởi các bộ đánh giá riêng tư, do các phòng thí nghiệm đóng có nhiều dữ liệu đa dạng hơn, nhiều khách hàng doanh nghiệp hơn và ít tập trung vào điểm số đánh giá hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Một số phòng thí nghiệm đang xây dựng các mô hình mã nguồn mở có khả năng hoạt động tương đương các mô hình đóng như ChatGPT hay Gemini nhưng với chi phí thấp hơn nhiều. — EEC 1.0 ⚠, 1 nguồn: [1](https://developers.redhat.com/articles/2026/01/07/state-open-source-ai-models-2025)
- Hai tháng gần đây là giai đoạn bứt phá của AI mã nguồn mở, với các mô hình như GLM 5.3 và Kimi K3 thực sự có khả năng thực hiện nhiều tác vụ lập trình và agentic giống như những gì đã giúp Anthropic đạt doanh thu thường niên hơn 65 tỷ USD. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Sự thành công của mô hình mở dấy lên lo ngại rằng nếu chúng duy trì đủ năng lực so với mô hình đóng tiên phong với chi phí chỉ bằng một phần nhỏ, lớp mô hình sẽ bị hàng hóa hóa, gây thảm họa cho biên lợi nhuận của các phòng thí nghiệm tiên phong. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Xu hướng thời gian bắt kịp giảm một nửa qua mỗi kỷ nguyên diễn ra rất nhất quán. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Hệ sinh thái mô hình trọng số mở (open-weights) của Trung Quốc đã vượt qua hệ sinh thái của Meta, với Qwen hiện chiếm 40% tổng số bản tinh chỉnh mới trên Hugging Face. — EEC 1.0 ⚠, 1 nguồn: [1](https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025)
- Khoảng cách hiệu năng giữa các mô hình đang thu hẹp lại khi tất cả đều sao chép cùng một công thức mô hình; lợi thế bền vững trong tương lai sẽ nằm ở khả năng tích hợp lớp meta như điều phối, sử dụng công cụ, bộ nhớ và vòng lặp đánh giá. — EEC 1.0 ⚠, 1 nguồn: [1](https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025)
- Các mô hình mã nguồn mở đã cải thiện nhanh chóng và hệ sinh thái trọng số mở của Trung Quốc tăng trưởng mạnh, nhưng các mô hình hàng đầu vẫn là mã nguồn đóng và tiếp tục nới rộng lợi thế về hiệu năng trên mỗi đô la chi phí. — EEC 1.0 ⚠, 1 nguồn: [1](https://assets.super.so/048fab74-79c2-43a2-b1e2-8d7c5a1cfdd1/files/ae3beb5c-1821-4acf-b26c-f08c966ed360/state_of_ai_report_-_2025_online.pdf)
- Báo cáo State of AI 2025 ghi nhận sự cạnh tranh giữa các mô hình mã nguồn mở (open-weight) đã trở nên gay gắt hơn trong năm 2025. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.stateof.ai/2025)
- Sự hội tụ hiệu năng đang diễn ra đồng thời với xu hướng chuyên biệt hóa thay vì hàng hóa hóa; hệ sinh thái phân mảnh thành các hệ thống tối ưu theo miền. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Tính đến ngày 29 tháng 5 năm 2026, đánh giá của Epoch AI cho thấy các mô hình trọng số mở vẫn tụt hậu so với mô hình đóng tiên phong khoảng 4 tháng về năng lực tổng hợp. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/data-insights/open-closed-eci-gap)
- Các vị trí dẫn đầu trên bảng xếp hạng thay đổi mỗi 2-4 tháng khi có mô hình mới, nhưng các tên tuổi lớn như OpenAI, Anthropic, Google, Meta và DeepSeek vẫn thống trị Top 10 trong năm qua, và những biến động thứ hạng lớn đang trở nên ít phổ biến hơn khi lĩnh vực này trưởng thành. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Bốn mô hình hàng đầu thuộc nhóm đóng, trong khi bốn mô hình tiếp theo thuộc nhóm mở theo bảng xếp hạng Artificial Analysis Intelligence Index. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Khảo sát nhà phát triển cho thấy mô hình mở được đưa vào sản xuất ít hơn mô hình đóng 12 điểm phần trăm, và nguyên nhân là do thiếu công cụ hỗ trợ chứ không phải do năng lực kém hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Dữ liệu từ Chatbot Arena cho thấy khoảng cách giữa các mô hình độc quyền (proprietary) và mô hình mã nguồn mở đang thu hẹp lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-12-07-leaderboard)
- Khoảng cách giữa các mô hình đang thu hẹp khi chúng hội tụ về năng lực, và các công cụ đánh giá đang gặp khó khăn để duy trì tính phù hợp. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf)
- Báo cáo AI Index 2026 nhận định một xu hướng rõ ràng đang nổi lên là khoảng cách giữa các mô hình hàng đầu đang thu hẹp lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Khi năng lực không còn là yếu tố phân biệt rõ ràng, áp lực cạnh tranh đang chuyển sang chi phí, độ tin cậy và tính hữu dụng thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Các tác giả thừa nhận mô hình đóng nguồn có thể vẫn phổ biến, nhưng áp lực ngày càng tăng đối với việc áp dụng tính mở có thể dẫn đến các phương pháp tiếp cận lai dung hòa cả hai mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2412.12004v3)
- Các nhà phát triển mô hình mã nguồn mở có xu hướng đạt điểm minh bạch cao hơn mức trung bình trong Chỉ số Minh bạch Mô hình Nền tảng 2025. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.70777/si.v2i4.17165)
- Điểm minh bạch trung bình của các nhà phát triển mô hình nền tảng đã giảm từ 58/100 năm 2024 xuống còn 40/100 năm 2025, cho thấy tiến trình cải thiện minh bạch trước đó đã suy thoái. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.70777/si.v2i4.17165)

**Sai lệch phương pháp đánh giá MMLU, HumanEval giữa mô hình mở và đóng**

- Phương pháp đánh giá "in-the-wild" của Chatbot Arena phản ánh hiệu năng trong tương tác thông thường giữa người và chatbot, nhưng có hạn chế trong việc phản ánh rõ ràng sự khác biệt về năng lực chuyên sâu (long-tail capability) như zero-shot hay suy luận phức tạp so với các bộ benchmark nghiên cứu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-05-25-leaderboard)
- Các bộ đánh giá công khai ước tính thấp hơn đáng kể khoảng cách giữa mô hình mở và mô hình đóng, gần như chỉ bằng một nửa so với kết quả từ các bộ đánh giá riêng tư. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Phương pháp luận đo lường khoảng cách có thiên lệch 'lời nguyền người thắng' (winner's-curse bias), vì các mô hình đầu tiên vượt qua một ngưỡng điểm thường là biến động dương; điều này có thể có lợi cho mô hình đóng nếu các bộ đánh giá chạy nhiều mô hình đóng hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)
- Việc chọn một bộ benchmark duy nhất để đo lường mọi mô hình lịch sử là sai lầm, vì mỗi benchmark là sản phẩm của một thời kỳ cụ thể và sẽ bị bão hòa khi các nhà phát triển mô hình tối ưu hóa cho nó. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Các benchmark công khai không phải là đại diện hoàn hảo cho công việc thực tế, vì các nhà phát triển mô hình có thể dễ dàng leo thang điểm bằng cách tạo ra các môi trường RL mô phỏng sát các tác vụ benchmark. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Dù Kimi K3 đạt điểm cao hơn Fable 5 trên bảng đánh giá tổng hợp, SemiAnalysis vẫn thích dùng Fable cho công việc hàng ngày do Anthropic làm tốt hơn về mặt sản phẩm hóa và benchmark không phản ánh hoàn toàn công việc thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Thứ hạng trên các bộ đánh giá thay đổi tùy thuộc vào từng lần chạy đánh giá, cho thấy kết quả không cố định giữa các phương pháp kiểm tra khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Kết quả benchmark cần được tách biệt khỏi tuyên bố của nhà cung cấp và kết quả đo lường trong môi trường riêng, vì lượng tử hóa, câu lệnh và tài nguyên tính toán có thể làm thay đổi kết quả. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Điểm số được báo cáo cho một cấu hình khác không phải là thước đo cho cấu hình thực tế đang sử dụng, do lượng tử hóa, prompt và tài nguyên tính toán khả dụng đều có thể thay đổi kết quả. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Kết quả xếp hạng phụ thuộc rất nhiều vào việc tổ chức đánh giá chọn bài kiểm tra nào và gán trọng số ra sao; ví dụ Kimi K3.1 Pro từng đứng thứ tư ở phiên bản trước chỉ kém 3 điểm, nhưng nay tụt xa do thay đổi phương pháp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Dù bị đánh giá thấp tổng thể, mô hình mở Kimi K3.1 Pro vẫn dẫn đầu toàn bộ các mô hình (kể cả mô hình đóng) ở bài kiểm tra agent Terminal-Bench 4.0, cho thấy kết quả không hoàn toàn một chiều. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Do phần lớn dữ liệu kiểm tra hiện được giữ bí mật để tránh việc mô hình học thuộc câu hỏi, kết quả của Artificial Analysis không còn có thể được xác minh độc lập từ bên ngoài. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Chỉ số đánh giá được sử dụng là Artificial Analysis Intelligence Index phiên bản 4.1, áp dụng nhất quán cho mọi mô hình ở mọi thời điểm và được neo vào các benchmark khó hiện tại như GPQA, HLE, terminal-bench. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Phiên bản v5 của chỉ số sử dụng 60% dữ liệu đánh giá dựa trên bộ kiểm thử riêng hoặc đáp án được giữ kín, thay đổi phương pháp luận so với các phiên bản trước. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Các bộ đánh giá (benchmark) đã gặp vấn đề nghiêm trọng do dữ liệu bị nhiễm (contamination) và phương sai cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://assets.super.so/048fab74-79c2-43a2-b1e2-8d7c5a1cfdd1/files/ae3beb5c-1821-4acf-b26c-f08c966ed360/state_of_ai_report_-_2025_online.pdf)
- Toán học và lập trình cung cấp kết quả có thể kiểm tra tự động, khiến chúng trở thành môi trường hữu ích cho học tăng cường; tuy nhiên điều này không tự động áp dụng được cho các đánh giá mở, nơi khó đạt đồng thuận về câu trả lời đúng hay hữu ích. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.stateof.ai/2025)
- Báo cáo đặt câu hỏi về ý nghĩa thực sự của điểm benchmark trung bình, vì một hệ thống có thể hoạt động tốt trên dữ liệu quen thuộc nhưng lại gặp khó khăn với các trường hợp mới chưa từng thấy. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.stateof.ai/2025)
- Khi nhiều mô hình cùng đạt 85-90% trên MMLU, sự khác biệt còn lại có thể nằm trong phạm vi nhiễu; chênh lệch 2% khó mang lại ý nghĩa thực tiễn và benchmark đã mất khả năng phân biệt giữa các mô hình hàng đầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- MT-Bench sử dụng một LLM làm giám khảo, điều này tạo ra thiên lệch ưu tiên các mô hình có phong cách trả lời giống với mô hình giám khảo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Các nhà cung cấp mô hình thường chọn lọc benchmark để công bố, chỉ đăng điểm số nơi họ dẫn đầu và bỏ qua nơi họ kém, do đó cần tham khảo thêm các đánh giá độc lập. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Một mô hình đạt 82% trên benchmark MMLU vẫn có thể thất bại hoàn toàn trên lĩnh vực, phong cách viết hoặc các trường hợp biên cụ thể của người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Sai lầm lớn nhất khi chọn mô hình là dựa vào bảng xếp hạng và benchmark thay vì kiểm thử bằng dữ liệu thực tế của chính mình. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Đối với tác vụ lập trình, cần xem xét điểm HumanEval và SWE-bench nhưng cũng phải kiểm thử trên codebase thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Các benchmark tổng hợp không phản ánh được lĩnh vực, phong cách viết hay các trường hợp biên cụ thể của người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://huggingface.co/blog/dvilasuero/choosing-best-open-source-ai-models)
- Theo Epoch Capabilities Index, khoảng cách trung bình giữa mô hình đóng và mở là 8 điểm, tương đương khoảng bốn tháng, và khoảng cách này được thiết lập lại sau mỗi chu kỳ phát hành. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Mô hình đóng vẫn giữ lợi thế trong công việc tri thức chuyên nghiệp, khi Fable 5 dẫn trước K3 tới 92 Elo trên bộ đánh giá GDPval-AA v2 — mức chênh lệch Elo lớn nhất trong các benchmark dùng chung. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Mô hình mở đã giải quyết được các tác vụ đơn giản như tóm tắt, hỏi đáp cơ bản và dịch thuật từ hơn một năm trước, trong khi ranh giới "đủ tốt" để thay thế mô hình đóng tiếp tục dịch chuyển lên cao hơn mỗi quý. — EEC 1.0 ⚠, 1 nguồn: [1](https://davefriedman.substack.com/p/closed-source-vs-open-source-ai-a)
- Hầu hết các bộ đánh giá (benchmark) LLM đều mang tính tĩnh, khiến chúng dễ bị nhiễm dữ liệu do các mô hình này được huấn luyện trên phần lớn dữ liệu có sẵn trên Internet. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2024-03-01-policy)
- Chatbot Arena được thiết kế để giảm thiểu vấn đề nhiễm dữ liệu của các benchmark tĩnh bằng cách cung cấp đánh giá trực tiếp với luồng câu hỏi mới liên tục từ người dùng thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2024-03-01-policy)
- Các bộ đánh giá truyền thống như MMLU có thể không nắm bắt được sự tinh tế trong sở thích của con người và tính chất mở của các cuộc hội thoại thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.lmsys.org/blog/2023-12-07-leaderboard)
- Các mô hình đang tiến gần đến mức trần hiệu năng trên nhiều benchmark tự động đã thiết lập như MMLU, HellaSwag, ARC, khiến chúng không còn hữu ích để phân biệt các mô hình tiên phong. — EEC 1.0 ⚠, 1 nguồn: [1](https://braindrip.blog/courses/llm-concepts/10-evaluation/chatbot-arena)
- Có bằng chứng tích lũy cho thấy các mô hình đã được huấn luyện trên dữ liệu kiểm tra của benchmark (cố ý hoặc vô tình), làm tăng điểm số mà không phản ánh năng lực thực sự. — EEC 1.0 ⚠, 1 nguồn: [1](https://braindrip.blog/courses/llm-concepts/10-evaluation/chatbot-arena)
- Một số nhà phát triển mô hình bị cáo buộc tối ưu hóa đặc biệt cho hiệu năng benchmark thay vì chất lượng tổng thể, một dạng của Định luật Goodhart. — EEC 1.0 ⚠, 1 nguồn: [1](https://braindrip.blog/courses/llm-concepts/10-evaluation/chatbot-arena)
- LMSYS phát hiện rằng các phản hồi dài hơn, được định dạng tốt hơn có xu hướng thắng nhiều hơn trong các so sánh cặp đôi ngay cả khi chất lượng nội dung tương đương, tạo ra thiên lệch mà hệ thống đánh giá kiểm soát phong cách cố gắng khắc phục. — EEC 1.0 ⚠, 1 nguồn: [1](https://braindrip.blog/courses/llm-concepts/10-evaluation/chatbot-arena)
- Các bộ benchmark đang đạt ngưỡng bão hòa, khiến việc đo lường hiệu năng ngày càng khó khăn. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf)
- Việc kiểm tra độc lập không phải lúc nào cũng xác nhận những gì các nhà phát triển báo cáo về hiệu năng mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf)
- Các phòng thí nghiệm tiên phong đang tiết lộ ít thông tin hơn về mô hình của họ. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf)
- Các bộ đánh giá AI đối mặt với lo ngại ngày càng tăng về độ tin cậy và gian lận, với tỷ lệ lỗi lên tới 42% trên các bài kiểm tra được sử dụng rộng rãi. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Một đánh giá cho thấy tỷ lệ câu hỏi không hợp lệ dao động từ 2% trên MMLU Math đến 42% trên GSM8K. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Nghiên cứu riêng biệt cho thấy thứ hạng trên bảng xếp hạng Arena có thể phản ánh một phần sự thích nghi với nền tảng thay vì năng lực tổng quát. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Dù các công ty thường công bố đánh giá về năng lực và rủi ro của mô hình, sự thiếu minh bạch về phương pháp luận, hạn chế tham gia của bên thứ ba, khả năng tái lập, và việc báo cáo chồng lấn dữ liệu huấn luyện-kiểm thử vẫn là những thách thức lớn. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.70777/si.v2i4.17165)

**So sánh mô hình ngôn ngữ lớn mã nguồn mở và đóng 2025-2026**

- Vào cuối năm 2026, các mô hình ngôn ngữ lớn được so sánh phổ biến bao gồm GPT, Claude, Gemini, Mistral, Llama, DeepSeek và Qwen, trong đó không có mô hình nào là tốt nhất tuyệt đối mà phụ thuộc vào tác vụ và yêu cầu vận hành. — EEC 1.0 ⚠, 1 nguồn: [1](https://aisummitbarcelona.com/resources/best-large-language-models)
- Mức sử dụng ổn định dự kiến là khoảng 50/50 giữa mô hình mở và đóng, giảm từ mức khoảng 90% mô hình đóng vào năm 2023. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed)
- Cuộc tranh luận giữa hệ sinh thái LLM mở và đóng ngày càng trở nên quan trọng khi các mô hình này nhanh chóng thay đổi cách con người làm việc, sáng tạo và tương tác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Điểm số benchmark được báo cáo công khai tính đến đầu năm 2025 cho thấy Llama 3 405B đạt MMLU ~86%, HumanEval ~81%, MATH ~73%, thấp hơn so với các mô hình đóng hàng đầu như o3 (MMLU ~92%, MATH ~96%) hay Claude 3.5 Opus (MMLU ~89%, HumanEval ~92%). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.gmicloud.ai/en/blog/different-large-language-models-perform)
- Tám trong mười mô hình có lượng token cao nhất trên OpenRouter vào tháng 8 năm 2026 là mô hình mã nguồn mở, trong đó bảy mô hình do Trung Quốc phát triển. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Tỷ lệ sử dụng mô hình mở là 79%, cao hơn tỷ lệ 71% của mô hình đóng; 50% nhà phát triển kết hợp cả hai loại mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Hiệu suất của 15 mô hình hàng đầu chỉ cách nhau tối đa 3 điểm phần trăm trong mỗi bộ đánh giá thuộc các lĩnh vực chuyên môn như thuế, xử lý thế chấp, tài chính doanh nghiệp và lập luận pháp lý. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Bài báo lập luận rằng mã nguồn mở vẫn là con đường vững chắc nhất để thúc đẩy nghiên cứu và triển khai đạo đức các mô hình ngôn ngữ lớn, dựa trên đánh giá về tốc độ đổi mới, điểm chuẩn hiệu năng thực nghiệm, khả năng tái tạo và mức độ minh bạch. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2412.12004v3)
- Mô hình mã nguồn mở thường có chi phí ban đầu thấp hơn do không mất phí bản quyền phần mềm, nhưng doanh nghiệp có thể phải chịu thêm chi phí hạ tầng, phát triển và vận hành do cần chuyên gia nội bộ để tùy chỉnh, bảo trì và cập nhật. — EEC 1.0 ⚠, 1 nguồn: [1](https://datasciencedojo.com/blog/open-source-llm)
- Mô hình đóng thường tính phí bản quyền, phí đăng ký hoặc giá theo mức sử dụng; dù chi phí ban đầu và duy trì có thể cao hơn, chúng thường đi kèm hỗ trợ từ nhà cung cấp giúp giảm nhu cầu về chuyên gia nội bộ. — EEC 1.0 ⚠, 1 nguồn: [1](https://datasciencedojo.com/blog/open-source-llm)
- Tốc độ đổi mới của mô hình mã nguồn mở có thể rất nhanh nhờ đóng góp từ cộng đồng toàn cầu đa dạng, nhưng hướng đổi mới không phải lúc nào cũng phù hợp với nhu cầu cụ thể của doanh nghiệp. — EEC 1.0 ⚠, 1 nguồn: [1](https://datasciencedojo.com/blog/open-source-llm)
- Đổi mới ở mô hình đóng do nhà cung cấp quản lý nên tốc độ có thể chậm hơn so với cộng đồng mã nguồn mở, nhưng thường dễ dự đoán và sát với nhu cầu doanh nghiệp hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://datasciencedojo.com/blog/open-source-llm)
- Mô hình mã nguồn mở cung cấp mức độ tùy chỉnh và linh hoạt cao, cho phép doanh nghiệp sửa đổi mô hình theo nhu cầu riêng, đặc biệt hữu ích cho các ứng dụng ngách hoặc hệ thống phức tạp. — EEC 1.0 ⚠, 1 nguồn: [1](https://datasciencedojo.com/blog/open-source-llm)
- Khả năng tùy chỉnh của mô hình đóng thường hạn chế hơn so với mã nguồn mở, các thay đổi chủ yếu giới hạn trong những tham số và tùy chọn mà nhà cung cấp đưa ra. — EEC 1.0 ⚠, 1 nguồn: [1](https://datasciencedojo.com/blog/open-source-llm)

**So sánh hiệu năng Llama, DeepSeek, Qwen với GPT-5, Claude, Gemini**

- Hầu hết chuyên gia AI coi Opus 4.5 là khởi đầu chính thức của kỷ nguyên agentic nhờ độ tin cậy của mô hình này. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- GPT-5.2 của OpenAI đạt điểm cao hơn trên bộ benchmark nhưng không mang lại trải nghiệm người dùng tốt hơn, vì trong kỷ nguyên agentic, sản phẩm trọn vẹn gồm cả mô hình và harness mới là điều quan trọng. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- OpenAI và Anthropic tạo ra thế độc quyền bằng cách phát hành mô hình trung bình mỗi 51 ngày trong kỷ nguyên agentic, tăng tốc mạnh so với mức trung bình 213 ngày và 120 ngày ở hai kỷ nguyên trước. — EEC 1.0 ⚠, 1 nguồn: [1](https://newsletter.semianalysis.com/p/are-open-models-catching-up)
- Llama 4 Scout của Meta là mô hình trọng số mở miễn phí tự lưu trữ, hỗ trợ cửa sổ ngữ cảnh lên tới 10 triệu token và nổi bật về tốc độ suy luận thô. — EEC 1.0 ⚠, 1 nguồn: [1](https://nextflows.ai/blog/llm-performance-comparison)
- Một bài viết công bố tháng 7 năm 2026 so sánh các mô hình GPT-5, Claude, Qwen và DeepSeek dựa trên benchmark, bảng giá, giấy phép và cửa sổ ngữ cảnh. — EEC 1.0 ⚠, 1 nguồn: [1](https://blog.stackademic.com/i-compared-gpt-5-claude-qwen-and-deepseek-so-you-dont-have-to-july-2026-639730ae3581)
- Tác giả cho rằng câu hỏi nên đặt ra không phải là chọn mô hình tốt nhất mà là sử dụng một danh mục (portfolio) nhiều mô hình; các đội ngũ thành công hiện nay đã ngừng tìm kiếm một mô hình duy nhất tốt nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://blog.stackademic.com/i-compared-gpt-5-claude-qwen-and-deepseek-so-you-dont-have-to-july-2026-639730ae3581)
- DeepSeek-R1, một mô hình mã nguồn mở thay thế cho OpenAI o1, đã vượt qua o1 trên các bộ đánh giá suy luận quan trọng bao gồm AIME, MATH-500 và SWE-bench Verified. — EEC 1.0 ⚠, 1 nguồn: [1](https://assets.super.so/048fab74-79c2-43a2-b1e2-8d7c5a1cfdd1/files/ae3beb5c-1821-4acf-b26c-f08c966ed360/state_of_ai_report_-_2025_online.pdf)
- Các mô hình trọng số mở DeepSeek, Qwen và Kimi được đánh giá là đối thủ cạnh tranh đáng tin cậy với các mô hình đóng trong lĩnh vực suy luận và viết mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.stateof.ai/2025)
- Các mô hình LLM nổi bật hiện nay bao gồm GPT-4 của OpenAI, Gemini của Google, LLaMA của Meta và Mistral, đại diện cho cả hai nhóm mã nguồn mở và đóng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons)
- Mô hình mã nguồn mở Kimi K2.6 đạt điểm ECI 151.60, trong khi các mô hình đóng như GPT-5.5 Pro đạt 159.35 và Claude Opus 4.7 đạt 156.18. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/data-insights/open-closed-eci-gap)
- Mô hình mã nguồn mở GLM-5 đạt điểm ECI 146.62, thấp hơn đáng kể so với các mô hình đóng hàng đầu cùng thời điểm như GPT-5.4 Pro (157.73) hay Gemini 3.1 Pro (156.63). — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/data-insights/open-closed-eci-gap)
- DeepSeek-R1 giới thiệu phương pháp học tăng cường GRPO, giúp huấn luyện khả năng suy luận mà không cần dữ liệu gán nhãn hay mô hình phê bình riêng biệt, và đạt hiệu năng mạnh mẽ so với các hệ thống đắt tiền hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Gemini 2.5 mở rộng ngữ cảnh lên 1 triệu token, đạt kết quả tốt về suy luận và lập trình, đồng thời vươn lên vị trí số 1 trên LMArena. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Trên các benchmark toán học, GLM-5.2 (mô hình mở) đạt 59% ở FrontierMath Tiers 1-3 và 29% ở Tier 4, tương đương hoặc cao hơn một chút so với DeepSeek V4 Flash 0731 (58% và 24%) và Kimi K2.6 (57% và 26%), đều là các mô hình mã nguồn mở. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/models/glm-5-2)
- Trên benchmark SWE-bench Verified về kỹ thuật phần mềm, GLM-5.2 đạt 79%, cao hơn GLM-5.1 (74%) và Kimi K2.6 (77%), nhưng vẫn thấp hơn mức điểm tốt nhất được ghi nhận là 83%. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/models/glm-5-2)
- Trên benchmark GPQA Diamond về khoa học, GLM-5.2 đạt 92%, nhỉnh hơn so với GLM-5.1 (90%), DeepSeek V4 Flash 0731 (91%) và Kimi K2.6 (91%), trong khi điểm tốt nhất được ghi nhận là 96%. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/models/glm-5-2)
- Vào tháng 1 vừa qua, dòng mô hình Qwen của Alibaba đã trở thành hệ thống AI mở được áp dụng rộng rãi nhất trên thế giới. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.americanactionforum.org/insight/rethinking-the-open-source-ai-debate)
- Các mô hình đóng nguồn như GPT của OpenAI và Claude của Anthropic đã tinh chỉnh kiến trúc transformer thông qua các cải tiến độc quyền, bao gồm tiền huấn luyện trên các tập dữ liệu độc quyền, dẫn đến cải thiện đáng kể về độ trôi chảy, mạch lạc và khả năng thích ứng nhiệm vụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2412.12004v3)
- Việc phát hành GPT-3 với 175 tỷ tham số là cột mốc trong phương pháp mở rộng quy mô, chứng minh rằng kiến trúc quy mô lớn có thể cho phép học ít mẫu (few-shot learning) trên nhiều tác vụ NLP. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2412.12004v3)
- Chỉ số Minh bạch Mô hình Nền tảng 2025 lần đầu tiên đánh giá các công ty bao gồm Alibaba, DeepSeek và xAI. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.70777/si.v2i4.17165)

**Chỉ số chất lượng mô hình AI theo Artificial Analysis 2025**

- Các mô hình mở khác cũng sụt giảm nghiêm trọng: DeepSeek V4.1 Flash giảm từ 45 xuống 32 điểm, MiMo-V2.6-Pro mất 16 điểm còn 30, và Muse Spark Open của Meta giảm từ 39 xuống 25 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Mô hình có trọng số công khai tốt nhất hiện kém mô hình dẫn đầu 26 điểm, và ngay cả mô hình nhỏ giá rẻ Claude Haiku 5.5 (36 điểm) cũng vượt qua mọi mô hình mở đã phát hành trọng số. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Khoảng cách lớn nhất giữa mô hình mở và đóng thể hiện ở các bài kiểm tra mới khó hơn: trên Humanity's Last Exam, Kimi đạt 37% so với Opus 68%; trên tác vụ khoa học, Kimi đạt 34% so với GPT-6 Astra 63%, còn hầu hết mô hình mở dưới 10%. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models)
- Mô hình mã nguồn mở tốt nhất hiện tại là GLM-5.2, có khoảng cách 3,4 tháng so với mô hình đóng tương đương là GPT-5.4 theo chỉ số Artificial Analysis Intelligence Index. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Khoảng cách nhỏ nhất từng được ghi nhận giữa mô hình mã nguồn mở và mô hình đóng là 2,2 tháng, tương ứng với DeepSeek V4 Pro so với Sonnet 4.6. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Khoảng cách lớn nhất từng được ghi nhận là 9,8 tháng, tương ứng với DeepSeek V3 so với Claude 3 Opus. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Khoảng cách được đo lường là khoảng cách tại một mức năng lực cụ thể chứ không phải khoảng cách tuyệt đối ở đường biên công nghệ; ví dụ GLM-5.2 (chỉ số 51) ngang bằng GPT-5.4 từ 3,4 tháng trước, trong khi đường biên đóng tuyệt đối (Claude Fable 5, chỉ số 60) vẫn dẫn trước xa hơn về năng lực thô. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Dữ liệu phân tích được chụp vào ngày 17 tháng 6 năm 2026, lấy từ trang artificialanalysis.ai/models/open-source. — EEC 1.0 ⚠, 1 nguồn: [1](https://yaroslavvb.github.io/artificial-analysis-oss-lag)
- Theo Artificial Analysis Intelligence Index v5 (công bố tháng 10/2026), khoảng cách giữa mô hình mã nguồn mở tốt nhất và mô hình dẫn đầu đã nới rộng từ 3 điểm lên 12 điểm so với phiên bản trước. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Trong số các mô hình đã phát hành trọng số, DeepSeek V4.1 Flash 1017 (max) và GLM-5.3 (max) đạt điểm cao nhất là 32, kém mô hình dẫn đầu 26 điểm và thậm chí thấp hơn cả Claude Haiku 5.5 (max, 36 điểm). — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Các mô hình mã nguồn mở bị bỏ lại xa hơn trong phiên bản v5; mô hình mở tốt nhất (Kimi K3.1 Pro) đạt 46 điểm, kém 12 điểm so với vị trí dẫn đầu, trong khi ở v4.3 khoảng cách chỉ là 3 điểm. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Khoảng cách hiệu năng giữa mô hình mở và đóng lớn nhất trên hai bài đánh giá HLE-Diamond và Terminal-Bench-Science, nơi Kimi K3.1 Pro chỉ đạt 37% và 34% so với 68% của Claude Opus 5.5 và 63% của GPT-6 Astra. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5)
- Artificial Analysis cung cấp biểu đồ theo dõi tiến trình năng lực của mô hình mã nguồn mở so với mô hình độc quyền (proprietary) theo thời gian, sử dụng Progress Index v1 dựa trên lý thuyết phản ứng mục (item response theory). — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Phương pháp tính Progress Index v1 của Artificial Analysis ước tính đồng thời năng lực mô hình và độ khó của tác vụ từ kết quả benchmark, cho phép so sánh các mô hình được kiểm tra trên những bộ đánh giá khác nhau qua thời gian. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Biểu đồ so sánh tiến trình giữa mô hình trọng số mở và mô hình độc quyền bao gồm dữ liệu trải dài đến tháng 10 năm 2026. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Mỗi đường trong biểu đồ so sánh thể hiện mô hình đạt điểm cao nhất tại từng thời điểm trong phạm vi danh mục giấy phép của nó (mở hoặc đóng), sử dụng biến thể nỗ lực cao nhất của mô hình đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Chỉ số Trí tuệ (Intelligence Index) phiên bản 5.0 của Artificial Analysis tổng hợp kết quả từ 9 bộ đánh giá khác nhau để đo lường năng lực mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Artificial Analysis phân loại mức độ mở của mô hình thành các nhóm như hạn chế sử dụng thương mại hoặc phi thương mại, giúp phân biệt rõ ràng khi so sánh với mô hình độc quyền. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/models/open-source)
- Một mô hình mở đạt điểm số thấp hơn Fable 5 hai điểm nhưng có giá chỉ bằng 30% trên bảng xếp hạng Artificial Analysis. — EEC 1.0 ⚠, 1 nguồn: [1](https://stateofopensource.ai)
- Bốn công ty hiện đang tập trung trong khoảng 25 điểm Elo khi được con người đánh giá đối chiếu trên bảng xếp hạng Arena. — EEC 1.0 ⚠, 1 nguồn: [1](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf)
- Trên bộ đánh giá GDPval-AA v2 về hiệu năng tác tử thực tế, GLM-5.2 đạt 1524 điểm, ngang bằng với mô hình đóng GPT-5.5 (xhigh reasoning, 1514 điểm), cho thấy khoảng cách giữa mô hình mở và mô hình đóng đã được thu hẹp đáng kể. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/glm-5-2-is-the-new-leading-open-weights-model-on-the-artificial-analysis-intelligence-index)
- GDPval-AA v2 là thước đo chính của Artificial Analysis cho hiệu năng tác tử trong thế giới thực, được xây dựng dựa trên bản gốc bằng cách chuẩn hóa Elo theo hiệu suất con người ở mức 1000, sử dụng hội đồng giám khảo luân phiên gồm các mô hình tiên tiến và tăng giới hạn lượt từ 100 lên 250. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/glm-5-2-is-the-new-leading-open-weights-model-on-the-artificial-analysis-intelligence-index)
- GLM-5.2 sử dụng 43k token đầu ra cho mỗi tác vụ trên Intelligence Index, cao hơn so với các mô hình trọng số mở ngang hàng như MiniMax-M3 (24k) và Kimi K2.6 (35k), khiến nó thuộc nhóm các mô hình mở kém hiệu quả về token ở mức trí tuệ này. — EEC 1.0 ⚠, 1 nguồn: [1](https://artificialanalysis.ai/articles/glm-5-2-is-the-new-leading-open-weights-model-on-the-artificial-analysis-intelligence-index)
- Điểm ECI cao nhất được ghi nhận trên hệ thống đánh giá là 169, trong khi GLM-5.2 (mô hình mở) đạt 153, DeepSeek V4 Flash 0731 đạt 154, cho thấy khoảng cách giữa các mô hình mở hàng đầu và mức điểm tốt nhất không quá lớn. — EEC 1.0 ⚠, 1 nguồn: [1](https://epoch.ai/models/glm-5-2)

## Nguồn

1. **Open-Source vs Closed-Source AI Models: Is the Gap Worth It?** · <https://deepinfra.com/blog/open-source-vs-closed-source-ai-models-price-gap>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
2. **Open vs. Closed LLMs in 2025: Strategic Tradeoffs for Enterprise AI** · <https://medium.com/data-science-collective/open-vs-closed-llms-in-2025-strategic-tradeoffs-for-enterprise-ai-668af30bffa0>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
3. **Comparative Analysis of Open-Source vs. Closed-Source LLMs: Performance Benchmarks and Breakthroughs** · <https://intl.cloud.baidu.com/article/8746387>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
4. **Open-Source vs Closed-Source LLMs: Why the Strategic Divide Matters More This Year** · <https://www.makebot.ai/blog-en/enterprise-llm-strategy-open-closed>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
5. **Open-Source vs Closed-Source LLM Software | Charter Global** · <https://www.charterglobal.com/open-source-vs-closed-source-llm-software-pros-and-cons>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
6. **Chatbot Arena Leaderboard Updates (Week 4) - LMSYS Org** · <https://www.lmsys.org/blog/2023-05-25-leaderboard>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
7. **State of AI Report 2025 | AI Research, Industry and Policy** · <https://www.stateof.ai/2025>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
8. **Chatbot Arena + | OpenLM.ai** · <https://openlm.ai/chatbot-arena>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
9. **Open Source vs Proprietary LLMs in 2026: The Benchmark Gap | WhatLLM.org** · <https://whatllm.org/blog/open-source-vs-proprietary-llms-2026>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
10. **🪩 The State of AI Report 2025 🪩 - by Nathan Benaich** · <https://nathanbenaich.substack.com/p/the-state-of-ai-report-2025>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
11. **Are Open Models Catching Up?** · <https://newsletter.semianalysis.com/p/are-open-models-catching-up>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
12. **LLM Performance Comparison 2026: GPT-5, Claude, Gemini, Grok & DeepSeek Benchmarked | Blog | NextFlows** · <https://nextflows.ai/blog/llm-performance-comparison>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
13. **How far behind are open models? — LessWrong** · <https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
14. **GLM-5.2 is the new leading open weights model on the Artificial Analysis Intelligence Index | Artificial Analysis** · <https://artificialanalysis.ai/articles/glm-5-2-is-the-new-leading-open-weights-model-on-the-artificial-analysis-intelligence-index>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
15. **Artificial Analysis's New A.I. Index Penalizes Open-Weight Models | Trending Topics** · <https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
16. **The state of open source AI models in 2025 | Red Hat Developer** · <https://developers.redhat.com/articles/2026/01/07/state-open-source-ai-models-2025>
   - chưa phân loại · đăng 2026-01-07 · lấy qua API tìm kiếm · đã lấy được toàn văn
17. **Chatbot Arena and ELO-Based Evaluation — LLM Concepts — Brain Drip** · <https://braindrip.blog/courses/llm-concepts/10-evaluation/chatbot-arena>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
18. **ai_index_report_2026.pdf** · <https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn

## Phụ lục — cách đo độ độc lập của bằng chứng

Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói cùng nội dung bằng lời thường.

Trong danh sách trích dẫn, các nguồn nối bằng `≡` thuộc **cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. Ví dụ `[1≡2≡3][4]` = 4 nguồn nhưng chỉ 2 bằng chứng hữu hiệu.

| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 38 | `3fba75ac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 14 | `68a21f1a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 1 | `54786e93` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 20 | `ec1ce7b5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 32 | `fbdff404` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 33 | `a078ba42` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 2 | `d1af31e2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 15 | `ceb4bc44` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 3 | `34c39b75` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 26 | `658b41cf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 27 | `d2b2f2d0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 21 | `ecb19a11` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a85db1c9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 22 | `639dd23a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c00ffd22` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `174d1c20` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bdbb4c4e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `47fcb829` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7ad41d5a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `70110d53` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 23 | `78a29e4c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 24 | `5643b1c1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 41 | `f59078cf` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 16 | `03b03bb8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 5 | `b1f020e6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `326f0ed0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f204ddfe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 25 | `973f2023` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 17 | `c2911c8d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 34 | `339f7f3b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 28 | `63f524b2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 8 | `7a30990a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 9 | `7743538e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 10 | `8ed9c39a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 18 | `e77698a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `93205cc8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b454fed4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a5ea8d15` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7bad6a36` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `957f0c78` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `152a32eb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 35 | `c322e8ba` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 36 | `aafd1bc4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `460013b2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aa56c76d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `525d3096` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 42 | `47c3fb82` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2e270ddd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dfada9bd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e862f66a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `73300710` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d620a41a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `21bb19c2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9ba07664` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `19f78d40` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4324aa3f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1655a6f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `19cfb7f8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6b827bde` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `eb44a776` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0d4f12d1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 29 | `e988fb9d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 30 | `216b587b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 37 | `0fd80a62` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c329fb46` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a865992a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `157cc45c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 43 | `eef2330c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 44 | `d46c8360` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `24533661` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f370c220` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `18f8443a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2af5b887` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 31 | `0bd611ac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `799976bc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b52c7f0c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c66f3e82` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8a6faa66` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bac0b79c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `daf0e3d8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81b4d143` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c047f4fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ddfacf23` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dd561d8e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `343de672` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ce2a3c2b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f971f167` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `33a3c144` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `36fa1a36` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `91ceb24f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `31f0c8ed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0ff38394` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a558f9f1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e1b5f954` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `47d59f72` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `677683ec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e8fea1bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `06a186fe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `299d8456` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b3d4ed08` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c4c2d11c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `df9d0638` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c97b0308` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8d07caa4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9141f753` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3bf870ef` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 19 | `a6fc7619` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `52beb35a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81c65c99` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b8a96a65` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8ab02023` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fcea7570` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c4f2da7a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a5848e38` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 11 | `a76a8d8c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1081ecef` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `208e6bb3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `04abf62b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `10464b0e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 6 | `7d630469` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `01774766` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f929ac0a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `44d0ce4d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a00c9b19` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c9a4dcf8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d7085b35` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 7 | `3aeb3a5d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 12 | `9fd997fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fc86db0f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9e2733a9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `82fab91f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `89e71d9f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 13 | `a98642c3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `20ff3e90` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2fb38e8b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `86cdb8c6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1d2f1104` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8e68d56e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0fc8f477` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8b1eb1dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3413afd7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `07238e2b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `827e6dd6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2d69f7a4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `45136e8b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d8d09c58` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `18608167` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3a63dbfe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d02c09a5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `db8bad44` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `94ab8d59` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0c1c8142` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aedada8f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d98ece1d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6a34729f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `964e0924` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e224c562` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5c814d96` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1523b03e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4e809ed2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `875f2822` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b9434f76` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f7329be2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `16b1d01d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3c5fc1de` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `399cae55` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f62a9ebb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b4a8fc66` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `afb0a97f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9978e186` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5ea0982c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8ad53234` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c5ad3dec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f1a0312a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `945bfba1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0d9b1a64` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `90b073c2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e27b7408` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `129bef0b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ee6b1d1c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0d38c7df` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `13dde522` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `261ab694` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e354ecf8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2dcd8a2f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 46 | `6da9af35` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `145ce14e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8e55d7e6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f24a1831` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4e074f16` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `052926c6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7645ef85` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `96750e63` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `46d3cf7d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 47 | `a55893bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `abad746f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `20f0b173` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a807c412` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d00476b3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1fb128c7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `48054b1b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f4176a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3c6d1049` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bbd3c98b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fa31dcfb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c27196b1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `335eedfb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0012b0ac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 40 | `6a142e68` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4ef60694` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bbdf7b37` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `67fd327d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9f53e2f7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f6fb153f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f4276098` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `593f22ba` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `05da94b9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `12bf666b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `06365ad6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1680be20` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d58e8c04` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cc88537b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bc5f94e1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a2232b5d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9c0d39e1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `083957da` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6c2deb14` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `03daeeec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3663578b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `83dce018` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cc4a99f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f03e560d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d2b9cab1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e4250a28` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b05ede13` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4105ff21` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f7dd1f7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fec21250` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5e4d7bcd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bd1bc6cc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |

Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi trừ phần phụ thuộc; `EIR` = EEC/n. Nhận định có `EEC` < 3 bị đánh dấu ⚠ vì thực tế dựa trên chưa tới 3 nguồn độc lập.

### Phân rã cụm phụ thuộc

Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ thuộc trung bình trong cụm.

- Nhận định 38 (`3fba75ac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d91c165d`
- Nhận định 14 (`68a21f1a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d0ad3cbf`
- Nhận định 1 (`54786e93`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c881abbf`
- Nhận định 20 (`ec1ce7b5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1d7cce99`
- Nhận định 32 (`fbdff404`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f84e26c`
- Nhận định 33 (`a078ba42`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0155f82f`
- Nhận định 2 (`d1af31e2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `afef2be3`
- Nhận định 15 (`ceb4bc44`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `723a71ac`
- Nhận định 3 (`34c39b75`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `466e32b0`
- Nhận định 26 (`658b41cf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f02994ab`
- Nhận định 27 (`d2b2f2d0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `25a18163`
- Nhận định 21 (`ecb19a11`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4485724d`
- Nhận định (không có trong báo cáo) (`a85db1c9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5508a580`
- Nhận định 22 (`639dd23a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d54fba04`
- Nhận định (không có trong báo cáo) (`c00ffd22`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `63d3203c`
- Nhận định (không có trong báo cáo) (`174d1c20`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c948d2ae`
- Nhận định (không có trong báo cáo) (`bdbb4c4e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d8be8428`
- Nhận định (không có trong báo cáo) (`47fcb829`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `91899f9d`
- Nhận định (không có trong báo cáo) (`7ad41d5a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `26e223b9`
- Nhận định (không có trong báo cáo) (`70110d53`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b9491152`
- Nhận định 23 (`78a29e4c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2227af84`
- Nhận định 24 (`5643b1c1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a008b6b5`
- Nhận định 41 (`f59078cf`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `785d5dd6`
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3eefaea`
- Nhận định 16 (`03b03bb8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d3961349`
- Nhận định 5 (`b1f020e6`), 1 cụm / 1 bằng chứng:
  - 2 bằng chứng, w̄ = 0.90, đại diện `2ab6e118` — nối bởi `common_source`
- Nhận định (không có trong báo cáo) (`326f0ed0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `37c1cca3`
- Nhận định (không có trong báo cáo) (`f204ddfe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `896dc28f`
- Nhận định 25 (`973f2023`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `297c33e4`
- Nhận định 17 (`c2911c8d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `18d6015c`
- Nhận định 34 (`339f7f3b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf0b3a1d`
- Nhận định 28 (`63f524b2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5c5b1d42`
- Nhận định 8 (`7a30990a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d43e46b`
- Nhận định 9 (`7743538e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a1eda88c`
- Nhận định 10 (`8ed9c39a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9b0e8a9`
- Nhận định 18 (`e77698a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `da587bda`
- Nhận định (không có trong báo cáo) (`93205cc8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8f88b890`
- Nhận định (không có trong báo cáo) (`b454fed4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `01c9309c`
- Nhận định (không có trong báo cáo) (`a5ea8d15`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `255255b6`
- Nhận định (không có trong báo cáo) (`7bad6a36`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cf4f0f47`
- Nhận định (không có trong báo cáo) (`957f0c78`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6189e8e`
- Nhận định (không có trong báo cáo) (`152a32eb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0bd2ac33`
- Nhận định 35 (`c322e8ba`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `61b4424a`
- Nhận định 36 (`aafd1bc4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2664ac3e`
- Nhận định (không có trong báo cáo) (`460013b2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ca00847d`
- Nhận định (không có trong báo cáo) (`aa56c76d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a895c8bd`
- Nhận định (không có trong báo cáo) (`525d3096`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d0c9534`
- Nhận định 42 (`47c3fb82`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d216a6c0`
- Nhận định (không có trong báo cáo) (`2e270ddd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3ce8057c`
- Nhận định (không có trong báo cáo) (`dfada9bd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b7bcda21`
- Nhận định (không có trong báo cáo) (`e862f66a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5dd0fe3a`
- Nhận định (không có trong báo cáo) (`73300710`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c5efb523`
- Nhận định (không có trong báo cáo) (`d620a41a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f5d8c882`
- Nhận định (không có trong báo cáo) (`21bb19c2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c146417f`
- Nhận định (không có trong báo cáo) (`9ba07664`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4ca1eb83`
- Nhận định (không có trong báo cáo) (`19f78d40`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc9afa6b`
- Nhận định (không có trong báo cáo) (`4324aa3f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aced8b59`
- Nhận định (không có trong báo cáo) (`1655a6f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `45b2e6cd`
- Nhận định (không có trong báo cáo) (`19cfb7f8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `283a99ed`
- Nhận định (không có trong báo cáo) (`6b827bde`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `078df882`
- Nhận định (không có trong báo cáo) (`eb44a776`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f72d30e`
- Nhận định (không có trong báo cáo) (`0d4f12d1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c8e675b9`
- Nhận định 29 (`e988fb9d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `91a3362a`
- Nhận định 30 (`216b587b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `00676e40`
- Nhận định 37 (`0fd80a62`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8fb2aaf7`
- Nhận định (không có trong báo cáo) (`c329fb46`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1bec2c42`
- Nhận định (không có trong báo cáo) (`a865992a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05487806`
- Nhận định (không có trong báo cáo) (`157cc45c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fc4954d6`
- Nhận định 43 (`eef2330c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c9a695b1`
- Nhận định 44 (`d46c8360`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cd675f91`
- Nhận định (không có trong báo cáo) (`24533661`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8582b5e`
- Nhận định (không có trong báo cáo) (`f370c220`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fd5d403d`
- Nhận định (không có trong báo cáo) (`18f8443a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f56325ca`
- Nhận định (không có trong báo cáo) (`2af5b887`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eaa7d58e`
- Nhận định 31 (`0bd611ac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `af3dbadc`
- Nhận định (không có trong báo cáo) (`799976bc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `72686f64`
- Nhận định (không có trong báo cáo) (`b52c7f0c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0223ed95`
- Nhận định (không có trong báo cáo) (`c66f3e82`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fb383ff3`
- Nhận định (không có trong báo cáo) (`8a6faa66`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5057cefd`
- Nhận định (không có trong báo cáo) (`bac0b79c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a0f2d30`
- Nhận định (không có trong báo cáo) (`daf0e3d8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `724f2c65`
- Nhận định (không có trong báo cáo) (`81b4d143`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3c8b942a`
- Nhận định (không có trong báo cáo) (`c047f4fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f02c6119`
- Nhận định (không có trong báo cáo) (`ddfacf23`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8b4250a7`
- Nhận định (không có trong báo cáo) (`dd561d8e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1c838a16`
- Nhận định (không có trong báo cáo) (`343de672`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `368c1875`
- Nhận định (không có trong báo cáo) (`ce2a3c2b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `829dead8`
- Nhận định (không có trong báo cáo) (`f971f167`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9a230a0`
- Nhận định (không có trong báo cáo) (`33a3c144`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `35f5d1a8`
- Nhận định (không có trong báo cáo) (`36fa1a36`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3f7b8b85`
- Nhận định (không có trong báo cáo) (`91ceb24f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f85828a2`
- Nhận định (không có trong báo cáo) (`31f0c8ed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0aed226b`
- Nhận định (không có trong báo cáo) (`0ff38394`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5e7c5f44`
- Nhận định (không có trong báo cáo) (`a558f9f1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13fd205c`
- Nhận định (không có trong báo cáo) (`e1b5f954`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `08615318`
- Nhận định (không có trong báo cáo) (`47d59f72`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ed868da1`
- Nhận định (không có trong báo cáo) (`677683ec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d2b834d0`
- Nhận định (không có trong báo cáo) (`e8fea1bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `69680ffb`
- Nhận định (không có trong báo cáo) (`06a186fe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c0a86095`
- Nhận định (không có trong báo cáo) (`299d8456`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c65a7bdb`
- Nhận định (không có trong báo cáo) (`b3d4ed08`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3405b0a6`
- Nhận định (không có trong báo cáo) (`c4c2d11c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eeb4f749`
- Nhận định (không có trong báo cáo) (`df9d0638`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc163c91`
- Nhận định (không có trong báo cáo) (`c97b0308`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8ca1e03a`
- Nhận định (không có trong báo cáo) (`8d07caa4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cf8f78f1`
- Nhận định (không có trong báo cáo) (`9141f753`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `93038fe1`
- Nhận định (không có trong báo cáo) (`3bf870ef`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `85309748`
- Nhận định 19 (`a6fc7619`), 3 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b4b7837e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `6fdf83c3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `acd21356`
- Nhận định (không có trong báo cáo) (`52beb35a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a336c44b`
- Nhận định (không có trong báo cáo) (`81c65c99`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3eb42cfa`
- Nhận định (không có trong báo cáo) (`b8a96a65`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4acad60b`
- Nhận định (không có trong báo cáo) (`8ab02023`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d76eedfc`
- Nhận định (không có trong báo cáo) (`fcea7570`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7475946f`
- Nhận định (không có trong báo cáo) (`c4f2da7a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8b5699af`
- Nhận định (không có trong báo cáo) (`a5848e38`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1b8ed238`
- Nhận định 11 (`a76a8d8c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4d023015`
- Nhận định (không có trong báo cáo) (`1081ecef`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3f9c056d`
- Nhận định (không có trong báo cáo) (`208e6bb3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `119940fe`
- Nhận định (không có trong báo cáo) (`04abf62b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `92a64fbd`
- Nhận định (không có trong báo cáo) (`10464b0e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e73da753`
- Nhận định 6 (`7d630469`), 1 cụm / 1 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `c056b767` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`01774766`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8bf9c606`
- Nhận định (không có trong báo cáo) (`f929ac0a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `efc2ee40`
- Nhận định (không có trong báo cáo) (`44d0ce4d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f5b27643`
- Nhận định (không có trong báo cáo) (`a00c9b19`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c63f9983`
- Nhận định (không có trong báo cáo) (`c9a4dcf8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `137eb265`
- Nhận định (không có trong báo cáo) (`d7085b35`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `469828ca`
- Nhận định 7 (`3aeb3a5d`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `45479245`
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf9ee082`
- Nhận định 12 (`9fd997fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `db200f86`
- Nhận định (không có trong báo cáo) (`fc86db0f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2eef9ebd`
- Nhận định (không có trong báo cáo) (`9e2733a9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c2d50c72`
- Nhận định (không có trong báo cáo) (`82fab91f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `142ce6c6`
- Nhận định (không có trong báo cáo) (`89e71d9f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6cd7d81`
- Nhận định 13 (`a98642c3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e9323e7`
- Nhận định (không có trong báo cáo) (`20ff3e90`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `37a59827`
- Nhận định (không có trong báo cáo) (`2fb38e8b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8870b09b`
- Nhận định (không có trong báo cáo) (`86cdb8c6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f08a53d1`
- Nhận định (không có trong báo cáo) (`1d2f1104`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9675ea61`
- Nhận định (không có trong báo cáo) (`8e68d56e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `48ed0053`
- Nhận định (không có trong báo cáo) (`0fc8f477`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1ff27092`
- Nhận định (không có trong báo cáo) (`8b1eb1dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bf1c25aa`
- Nhận định (không có trong báo cáo) (`3413afd7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d34fb9bb`
- Nhận định (không có trong báo cáo) (`07238e2b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1b94f2f6`
- Nhận định (không có trong báo cáo) (`827e6dd6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `16b8f2f3`
- Nhận định (không có trong báo cáo) (`2d69f7a4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7bb36a98`
- Nhận định (không có trong báo cáo) (`45136e8b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9dbab806`
- Nhận định (không có trong báo cáo) (`d8d09c58`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3584c470`
- Nhận định (không có trong báo cáo) (`18608167`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dc58ac86`
- Nhận định (không có trong báo cáo) (`3a63dbfe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e34f7742`
- Nhận định (không có trong báo cáo) (`d02c09a5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f7123365`
- Nhận định (không có trong báo cáo) (`db8bad44`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d720d287`
- Nhận định (không có trong báo cáo) (`94ab8d59`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7cc46042`
- Nhận định (không có trong báo cáo) (`0c1c8142`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8f8615c1`
- Nhận định (không có trong báo cáo) (`aedada8f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bead20b4`
- Nhận định (không có trong báo cáo) (`d98ece1d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `467ce378`
- Nhận định (không có trong báo cáo) (`6a34729f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6d93430d`
- Nhận định (không có trong báo cáo) (`964e0924`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ec965b2e`
- Nhận định (không có trong báo cáo) (`e224c562`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b3f570a8`
- Nhận định (không có trong báo cáo) (`5c814d96`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1ce882df`
- Nhận định (không có trong báo cáo) (`1523b03e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `87b7bc86`
- Nhận định (không có trong báo cáo) (`4e809ed2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `23e4cd0d`
- Nhận định (không có trong báo cáo) (`875f2822`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f06b9fc`
- Nhận định (không có trong báo cáo) (`b9434f76`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `403f4ab6`
- Nhận định (không có trong báo cáo) (`f7329be2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2e4ccf0a`
- Nhận định (không có trong báo cáo) (`16b1d01d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a9e8853`
- Nhận định (không có trong báo cáo) (`3c5fc1de`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `89d8c14b`
- Nhận định (không có trong báo cáo) (`399cae55`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a53726aa`
- Nhận định (không có trong báo cáo) (`f62a9ebb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5ac23826`
- Nhận định (không có trong báo cáo) (`b4a8fc66`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6afeb3d`
- Nhận định (không có trong báo cáo) (`afb0a97f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e0861fb3`
- Nhận định (không có trong báo cáo) (`9978e186`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e221d5af`
- Nhận định (không có trong báo cáo) (`5ea0982c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2e48df5f`
- Nhận định (không có trong báo cáo) (`8ad53234`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d521962a`
- Nhận định (không có trong báo cáo) (`c5ad3dec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `38f2edbc`
- Nhận định (không có trong báo cáo) (`f1a0312a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5eb79d2b`
- Nhận định (không có trong báo cáo) (`945bfba1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `65f2942d`
- Nhận định (không có trong báo cáo) (`0d9b1a64`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8852d59d`
- Nhận định (không có trong báo cáo) (`90b073c2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b8b38a7c`
- Nhận định (không có trong báo cáo) (`e27b7408`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0d61f1b1`
- Nhận định (không có trong báo cáo) (`129bef0b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7ebd9596`
- Nhận định (không có trong báo cáo) (`ee6b1d1c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3eac89a`
- Nhận định (không có trong báo cáo) (`0d38c7df`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6bbaf766`
- Nhận định (không có trong báo cáo) (`13dde522`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8991969d`
- Nhận định (không có trong báo cáo) (`261ab694`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f0848015`
- Nhận định (không có trong báo cáo) (`e354ecf8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5a5cd87d`
- Nhận định (không có trong báo cáo) (`2dcd8a2f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13b45f15`
- Nhận định 46 (`6da9af35`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4e40249d`
- Nhận định (không có trong báo cáo) (`145ce14e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `94af1712`
- Nhận định (không có trong báo cáo) (`8e55d7e6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a9c2404`
- Nhận định (không có trong báo cáo) (`f24a1831`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `69903c0a`
- Nhận định (không có trong báo cáo) (`4e074f16`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0e16a6c3`
- Nhận định (không có trong báo cáo) (`052926c6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef4dd93e`
- Nhận định (không có trong báo cáo) (`7645ef85`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9b35fab3`
- Nhận định (không có trong báo cáo) (`96750e63`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `11d6dc90`
- Nhận định (không có trong báo cáo) (`46d3cf7d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `277f32e4`
- Nhận định 47 (`a55893bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b85b60f3`
- Nhận định (không có trong báo cáo) (`abad746f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0bfe1877`
- Nhận định (không có trong báo cáo) (`20f0b173`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `61510d2b`
- Nhận định (không có trong báo cáo) (`a807c412`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dc9076a0`
- Nhận định (không có trong báo cáo) (`d00476b3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5eb8bbe1`
- Nhận định (không có trong báo cáo) (`1fb128c7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ee117bdc`
- Nhận định (không có trong báo cáo) (`48054b1b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cb58a698`
- Nhận định (không có trong báo cáo) (`7f4176a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b424b8a3`
- Nhận định (không có trong báo cáo) (`3c6d1049`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2df8a4b9`
- Nhận định (không có trong báo cáo) (`bbd3c98b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `317a0ac7`
- Nhận định (không có trong báo cáo) (`fa31dcfb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `03d384fc`
- Nhận định (không có trong báo cáo) (`c27196b1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7627298c`
- Nhận định (không có trong báo cáo) (`335eedfb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `506cee12`
- Nhận định (không có trong báo cáo) (`0012b0ac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `335dc83b`
- Nhận định 40 (`6a142e68`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3c472449`
  - 1 bằng chứng, w̄ = 0.00, đại diện `9a1a05e4`
- Nhận định (không có trong báo cáo) (`4ef60694`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e27f09cd`
- Nhận định (không có trong báo cáo) (`bbdf7b37`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fbec5f63`
- Nhận định (không có trong báo cáo) (`67fd327d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fac0493c`
- Nhận định (không có trong báo cáo) (`9f53e2f7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6a106ef0`
- Nhận định (không có trong báo cáo) (`f6fb153f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `91cf6c56`
- Nhận định (không có trong báo cáo) (`f4276098`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b308ca1f`
- Nhận định (không có trong báo cáo) (`593f22ba`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2744bced`
- Nhận định (không có trong báo cáo) (`05da94b9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `928e69ec`
- Nhận định (không có trong báo cáo) (`12bf666b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ef70c743`
- Nhận định (không có trong báo cáo) (`06365ad6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6fd98925`
- Nhận định (không có trong báo cáo) (`1680be20`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8ea0d1db`
- Nhận định (không có trong báo cáo) (`d58e8c04`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2ed02a3b`
- Nhận định (không có trong báo cáo) (`cc88537b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f8e22c3`
- Nhận định (không có trong báo cáo) (`bc5f94e1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `740fca84`
- Nhận định (không có trong báo cáo) (`a2232b5d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `90dfb6a1`
- Nhận định (không có trong báo cáo) (`9c0d39e1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1d24dd33`
- Nhận định (không có trong báo cáo) (`083957da`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dc3303df`
- Nhận định (không có trong báo cáo) (`6c2deb14`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2acd629a`
- Nhận định (không có trong báo cáo) (`03daeeec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c5df8494`
- Nhận định (không có trong báo cáo) (`3663578b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2eab3b1a`
- Nhận định (không có trong báo cáo) (`83dce018`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `be2cff13`
- Nhận định (không có trong báo cáo) (`cc4a99f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `84366270`
- Nhận định (không có trong báo cáo) (`f03e560d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e846554c`
- Nhận định (không có trong báo cáo) (`d2b9cab1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7df55dc`
- Nhận định (không có trong báo cáo) (`e4250a28`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7577f683`
- Nhận định (không có trong báo cáo) (`b05ede13`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `051df280`
- Nhận định (không có trong báo cáo) (`4105ff21`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `588877a9`
- Nhận định (không có trong báo cáo) (`7f7dd1f7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6916667d`
- Nhận định (không có trong báo cáo) (`fec21250`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b3e4da7c`
- Nhận định (không có trong báo cáo) (`5e4d7bcd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9716fe31`
- Nhận định (không có trong báo cáo) (`bd1bc6cc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f409151`

## Thuật ngữ đã dùng

`mô hình ngôn ngữ lớn`, `truy hồi`, `bằng chứng`, `nhận định`, `bộ đánh giá`, `chấm điểm`, `phòng thí nghiệm`, `chuyên ngành`, `doanh nghiệp`, `trắc nghiệm`, `phương pháp`, `chất lượng`, `trung bình`, `cạnh tranh`, `khách hàng`, `thí nghiệm`, `thử nghiệm`, `tinh chỉnh`, `tương quan`, `điều khiển`, `tiên phong`, `Quyết định`, `chứng chỉ`, `kiến thức`, `chính xác`, `lập trình`, `phân loại`, `phân tích`, `quy trình`, `ràng buộc`, `truy xuất`, `tương tác`, `phát hành`, `đối chiếu`, `độc quyền`, `nhất quán`, `năng lực`, `toán học`, `cập nhật`, `ngôn ngữ`, `nền tảng`, `thao tác`, `thay thế`, `thiết kế`, `tích hợp`, `vận hành`, `xu hướng`, `ngắn hạn`, `sản xuất`, `thực thi`, `tiêu thụ`, `kết luận`, `ngoại lệ`, `tổng hợp`, `bắt kịp`, `công cụ`, `dữ liệu`, `mô hình`, `tự động`, `dài hạn`, `đổi mới`, `đầu ra`, `dự báo`, `tác vụ`, `tối ưu`, `yếu tố`, `chỉ số`, `Điều`, `Điểm`

