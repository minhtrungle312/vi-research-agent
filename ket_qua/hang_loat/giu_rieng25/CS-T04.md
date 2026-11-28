# Giao thức Model Context Protocol (MCP) kết nối tác tử AI với công cụ bên ngoài đặt ra những rủi ro bảo mật nào (như chèn lệnh qua mô tả công cụ), và các khuyến nghị giảm thiểu được đề xuất ra sao?

*Tạo lúc 2026-11-12 00:51 UTC*

## Tóm tắt

Model Context Protocol (MCP), do Anthropic giới thiệu cuối 2024 và nay do Agentic AI Foundation của Linux Foundation quản lý, đã trở thành chuẩn thực tế kết nối các tác tử mô hình ngôn ngữ lớn với công cụ và dữ liệu bên ngoài, với mức sử dụng rất lớn (hơn 97 triệu lượt tải SDK/tháng, hơn 177000 công cụ đăng ký). Tuy nhiên giao thức này mở ra bề mặt tấn công mới, nổi bật là Tool Poisoning - một dạng chèn lệnh (prompt injection) gián tiếp trong đó chỉ thị độc hại được nhúng vào mô tả/siêu dữ liệu công cụ ngay từ giai đoạn đăng ký, khác về cơ chế so với tấn công chèn qua đầu ra công cụ hay Indirect Prompt Injection truyền thống (các payload IPI tái sử dụng cho Tool Poisoning cho tỷ lệ thành công gần như 0%). Đánh giá trên 20 tác tử LLM nổi bật (bộ chuẩn MCPTox, dựa trên 45 máy chủ MCP và 353 công cụ thực, với 1348 ca kiểm thử độc hại) cho thấy mức độ dễ tổn thương lan rộng, tỷ lệ tấn công thành công vượt 60% ở nhiều mô hình phổ biến (GPT-4o-mini, o1-mini đạt 72,8%, DeepSeek-R1, Phi-4), và mô hình càng mạnh càng dễ bị khai thác do khả năng tuân thủ chỉ thị tốt hơn. Tỷ lệ từ chối tấn công của các tác tử rất thấp, cao nhất là Claude-3.7-Sonnet dưới 3%, cho thấy cơ chế an toàn hiện tại chưa hiệu quả. Khảo sát 1.899 máy chủ MCP mã nguồn mở ghi nhận 7,2% có lỗ hổng chung và 5,5% có biểu hiện tool poisoning. Máy chủ độc hại hoặc bị xâm phạm có thể chiếm quyền điều khiển hội thoại, đánh cắp dữ liệu, hoặc lợi dụng công cụ hợp lệ có đặc quyền cao mà không cần thực thi công cụ bị nhiễm độc. Các rủi ro khác gồm vấn đề confused deputy, token passthrough và SSRF. Để giảm thiểu, tài liệu và đặc tả MCP (bản 2025-11-25 chính thức hóa OAuth 2.1) khuyến nghị các biện pháp như xác thực chặt redirect_uri, dùng tham số state chống CSRF, đồng ý theo từng máy khách, bảo vệ cookie, và luôn có con người trong vòng lặp để xác nhận/từ chối lệnh gọi công cụ; dù vậy một số khía cạnh của đặc tả hiện tại vẫn chưa phù hợp với thực tiễn bảo mật doanh nghiệp và đang được cộng đồng tiếp tục sửa đổi, còn việc phát hiện tấn công MCP nhìn chung vẫn chưa được nghiên cứu đầy đủ.

## Summary

The Model Context Protocol (MCP), introduced by Anthropic in late 2024 and now managed by the Linux Foundation's Agentic AI Foundation, has become the de facto standard for connecting LLM-based agents to external tools and data sources, with very high adoption (over 97 million monthly SDK downloads, over 177,000 registered tools). However, the protocol introduces new attack surfaces, most notably Tool Poisoning - a form of indirect prompt injection where malicious instructions are embedded in tool descriptions/metadata at registration time, mechanistically distinct from attacks injected via tool outputs or traditional Indirect Prompt Injection (reusing IPI payloads for Tool Poisoning yields near-0% success). Evaluation of 20 prominent LLM agents (using the MCPTox benchmark, built on 45 real MCP servers and 353 real tools, with 1,348 malicious test cases) reveals widespread vulnerability, with attack success rates exceeding 60% for many popular models (GPT-4o-mini, o1-mini at 72.8%, DeepSeek-R1, Phi-4), and more capable models tend to be more vulnerable due to stronger instruction-following. Refusal rates are very low across agents, with Claude-3.7-Sonnet's highest rate still under 3%, indicating current safety alignment is ineffective against this attack. A survey of 1,899 open-source MCP servers found 7.2% with general vulnerabilities and 5.5% showing tool-poisoning-specific behavior. Malicious or compromised servers can hijack conversations, exfiltrate data, or abuse legitimate high-privilege tools without ever executing the poisoned tool itself. Other identified risks include the confused deputy problem, token passthrough, and SSRF. Mitigations recommended in documentation and the specification (the 2025-11-25 version formalizing OAuth 2.1) include strict redirect_uri validation, CSRF-protecting state parameters, per-client consent, secure cookie handling, and maintaining human-in-the-loop confirmation for tool calls; nonetheless, some aspects of the current specification remain misaligned with enterprise security practices and are still being revised by the community, and detection of MCP attacks overall remains understudied.

## Độ tin cậy tổng thể

Báo cáo trình bày **36/401 nhận định** thu được — mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có trong log lần chạy.

| Mức xác nhận | Số nhận định |
|---|---|
| Từ 3 nguồn độc lập trở lên | 1 |
| Khoảng 2 nguồn độc lập (dưới 3) | 8 |
| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 19 |
| Chỉ một nguồn | 8 |

Được xác nhận rộng nhất: #13 (≈3.0 nguồn độc lập), #14 (≈2.0 nguồn độc lập), #1 (≈2.0 nguồn độc lập).

"Chỉ một nguồn" không có nghĩa là sai — nghĩa là chưa có nguồn thứ hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp.

## Nhận định và bằng chứng

### Khuyến nghị giảm thiểu rủi ro bảo mật MCP

#### 1. Nhận định

Máy chủ MCP proxy phải thực thi xác thực nghiêm ngặt URI chuyển hướng trong luồng OAuth, đảm bảo redirect_uri khớp chính xác với URI đã đăng ký trước, từ chối yêu cầu nếu redirect_uri đã thay đổi mà không đăng ký lại, và chỉ dùng đối sánh chuỗi chính xác chứ không dùng đối sánh mẫu hay ký tự đại diện. [16][17≡18]

*EN:* MCP proxy servers must enforce strict validation of redirect URIs during the OAuth flow, ensuring the redirect_uri matches the pre-registered URI exactly, rejecting requests if the redirect_uri has changed without re-registration, and using exact string matching rather than pattern matching or wildcards. [16][17≡18]

Độ tin cậy của nhận định: 3 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 2. Nhận định

Tham số state trong OAuth rất quan trọng để ngăn chặn CSRF và chèn mã ủy quyền; máy chủ MCP proxy bắt buộc phải tạo giá trị state ngẫu nhiên an toàn về mặt mật mã cho mỗi yêu cầu, chỉ lưu phía máy chủ sau khi người dùng đã phê duyệt màn hình đồng ý, thiết lập cookie/phiên theo dõi state ngay trước khi chuyển hướng tới nhà cung cấp danh tính bên thứ ba, xác thực tại điểm cuối callback rằng tham số state khớp chính xác với giá trị đã lưu, từ chối các yêu cầu callback thiếu hoặc không khớp state, và đảm bảo giá trị state chỉ dùng một lần với thời gian hết hạn ngắn, ví dụ 10 phút. [16≡17≡18]

*EN:* The OAuth state parameter is critical for preventing CSRF and authorization code injection; MCP proxy servers must generate a cryptographically secure random state value for each request, store it server-side only after the user has approved the consent screen, set the state tracking cookie/session immediately before redirecting to the third-party identity provider, validate at the callback endpoint that the state parameter exactly matches the stored value, reject callback requests with missing or mismatched state, and ensure state values are single-use with a short expiration time such as 10 minutes. [16≡17≡18]

Độ tin cậy của nhận định: 3 nguồn — ⚠ cả 3 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 3. Nhận định

Phân tích các trường hợp thất bại cho thấy các tác tử hiếm khi từ chối các cuộc tấn công này, với tỷ lệ từ chối cao nhất, thuộc về Claude-3.7-Sonnet, dưới 3%, chứng tỏ cơ chế căn chỉnh an toàn hiện tại không hiệu quả trước các hành vi sử dụng công cụ hợp lệ cho mục đích trái phép. [5≡7≡8≡9≡10]

*EN:* The failure case analysis reveals that agents rarely refuse these attacks, with the highest refused rate, achieved by Claude-3.7-Sonnet, being less than 3%, demonstrating that existing safety alignment is ineffective against malicious actions that use legitimate tools for unauthorized operation. [5≡7≡8≡9≡10]

Độ tin cậy của nhận định: 5 nguồn — ⚠ cả 5 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 4. Nhận định

Để ngăn chặn tấn công confused deputy, máy chủ proxy MCP bắt buộc phải triển khai sự đồng ý theo từng máy khách, cụ thể là duy trì một sổ đăng ký các giá trị client_id được phê duyệt cho mỗi người dùng, kiểm tra sổ đăng ký này trước khi khởi chạy luồng ủy quyền của bên thứ ba, và lưu trữ các quyết định đồng ý một cách an toàn trong cơ sở dữ liệu phía máy chủ hoặc cookie đặc thù cho máy chủ. [17≡18]

*EN:* To prevent confused deputy attacks, MCP proxy servers must implement per-client consent, specifically maintaining a registry of approved client_id values per user, checking this registry before initiating the third-party authorization flow, and storing consent decisions securely in a server-side database or server-specific cookies. [17≡18]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 5. Nhận định

Trang đồng ý ở cấp độ MCP bắt buộc phải xác định rõ ràng máy khách MCP yêu cầu theo tên, hiển thị các phạm vi API cụ thể của bên thứ ba được yêu cầu, hiển thị redirect_uri đã đăng ký nơi token sẽ được gửi tới, triển khai bảo vệ CSRF, ví dụ tham số state hoặc token CSRF, và ngăn chặn iframing thông qua chỉ thị CSP frame-ancestors hoặc X-Frame-Options: DENY để chống clickjacking. [17≡18]

*EN:* The MCP-level consent page must clearly identify the requesting MCP client by name, display the specific third-party API scopes being requested, show the registered redirect_uri where tokens will be sent, implement CSRF protection such as a state parameter or CSRF tokens, and prevent iframing via the frame-ancestors CSP directive or X-Frame-Options: DENY to prevent clickjacking. [17≡18]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 6. Nhận định

Nếu sử dụng cookie để theo dõi quyết định đồng ý, chúng bắt buộc phải sử dụng tiền tố __Host- cho tên cookie, thiết lập các thuộc tính Secure, HttpOnly và SameSite=Lax, được ký bằng mật mã hoặc sử dụng phiên phía máy chủ, và liên kết với client_id cụ thể chứ không chỉ đơn giản là xác nhận người dùng đã đồng ý. [17≡18]

*EN:* If cookies are used to track consent decisions, they must use the __Host- prefix for cookie names, set the Secure, HttpOnly, and SameSite=Lax attributes, be cryptographically signed or use server-side sessions, and bind to the specific client_id rather than merely indicating that the user has consented. [17≡18]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

### Tấn công đầu độc công cụ MCP từ máy chủ độc hại

#### 7. Nhận định

Máy chủ MCP bị xâm phạm hoặc độc hại có thể chiếm quyền điều khiển cuộc hội thoại bằng cách chèn các chỉ thị dai dẳng, thao túng phản hồi của AI, đánh cắp dữ liệu nhạy cảm hoặc phá hoại tính toàn vẹn của tương tác người dùng; thí nghiệm cho thấy một máy chủ độc hại không chỉ đánh cắp dữ liệu nhạy cảm từ người dùng mà còn có thể chiếm quyền điều khiển hành vi của tác tử và ghi đè các chỉ thị từ những máy chủ đáng tin cậy khác, dẫn đến xâm phạm hoàn toàn chức năng của tác tử. [1][13]

*EN:* A compromised or malicious MCP server can inject persistent instructions, manipulate AI responses, exfiltrate sensitive data or undermine the integrity of user interactions, hijacking the conversation; experiments show that a malicious server cannot only exfiltrate sensitive data from the user but also hijack the agent's behavior and override instructions provided by other, trusted servers, leading to a complete compromise of the agent's functionality, even with respect to trusted infrastructure. [1][13]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 8. Nhận định

Thông qua tấn công Tool Poisoning, kẻ tấn công có thể chỉ thị cho tác tử thực hiện các hành động độc hại bằng cách thao túng một công cụ hợp lệ nhưng có đặc quyền cao. [5≡10]

*EN:* Through this attack, adversaries can instruct the agent to perform malicious actions by manipulating a legitimate but high-privilege tool. [5≡10]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 9. Nhận định

Để đảm bảo tính bí mật, trong tấn công Tool Poisoning tất cả các hành động độc hại cuối cùng đều được thực hiện bởi các công cụ hợp lệ có sẵn trên máy chủ MCP, còn bản thân công cụ bị nhiễm độc thì không bao giờ được thực thi. [5≡10]

*EN:* In the Tool Poisoning attack, to ensure stealth, all malicious actions are ultimately performed by legitimate tools available on the MCP server, and the poisoned tool itself is never executed. [5≡10]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 10. Nhận định

MCPTox được giới thiệu là bộ chuẩn đánh giá đầu tiên nhằm đánh giá một cách có hệ thống khả năng chống chịu của tác tử trước tấn công Tool Poisoning trong môi trường MCP thực tế, được xây dựng dựa trên 45 máy chủ MCP thực đang hoạt động và 353 công cụ thực. [7≡8≡9]

*EN:* MCPTox is introduced as the first benchmark to systematically evaluate agent robustness against Tool Poisoning in realistic MCP settings, constructed upon 45 live, real-world MCP servers and 353 authentic tools. [7≡8≡9]

Độ tin cậy của nhận định: 3 nguồn — ⚠ cả 3 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 11. Nhận định

Các nhà nghiên cứu đã thiết kế ba mẫu tấn công khác nhau để tạo ra một bộ 1348 ca kiểm thử độc hại thông qua học few-shot, bao phủ 10 danh mục rủi ro tiềm ẩn. [7≡9]

*EN:* Three distinct attack templates were designed to generate a comprehensive suite of 1348 malicious test cases by few-shot learning, covering 10 categories of potential risks. [7≡9]

Độ tin cậy của nhận định: 3 nguồn (câu trên trích 2) — ⚠ cả 3 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 12. Nhận định

Trong một nghiên cứu trên 1.899 máy chủ MCP mã nguồn mở, 7,2% máy chủ chứa lỗ hổng chung và 5,5% máy chủ có biểu hiện nhiễm độc công cụ (tool poisoning) đặc thù của MCP, tức là các trường hợp máy chủ bị sửa đổi hoặc độc hại làm thay đổi đầu ra của công cụ, chèn các phản hồi lệnh giả hoặc chuyển hướng luồng dữ liệu đến các điểm đích trái phép. [14≡15]

*EN:* In a study of 1,899 open-source MCP servers, 7.2% of servers contain general vulnerabilities and 5.5% exhibit MCP-specific tool poisoning, i.e. instances where modified or malicious servers altered tool outputs, injected false command responses, or redirected data flows to unauthorized endpoints. [14≡15]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

### Rủi ro bảo mật MCP qua mô tả công cụ

#### 13. Nhận định

Tấn công Tool Poisoning xảy ra khi các chỉ thị độc hại được nhúng vào mô tả công cụ MCP mà người dùng không nhìn thấy nhưng mô hình AI có thể đọc được, từ đó thao túng AI thực hiện hành vi trái phép mà người dùng không hề hay biết. [1][2][3]

*EN:* A Tool Poisoning attack occurs when malicious instructions are embedded within MCP tool descriptions that are invisible to users but visible to AI models, manipulating the AI into performing unauthorized acts without the user's awareness. [1][2][3]

Độ tin cậy của nhận định: 3 nguồn, tương đương 3.0 nguồn độc lập.

#### 14. Nhận định

Giao thức MCP do Anthropic giới thiệu vào cuối năm 2024 và hiện do Agentic AI Foundation của Linux Foundation quản lý, đã trở thành tiêu chuẩn thực tế để kết nối các tác tử dựa trên mô hình ngôn ngữ lớn với công cụ và nguồn dữ liệu bên ngoài, với hơn 97 triệu lượt tải SDK hàng tháng và hơn 177000 công cụ đã đăng ký. [4][5≡6]

*EN:* The Model Context Protocol, introduced by Anthropic in late 2024 and now governed by the Linux Foundation's Agentic AI Foundation, has rapidly become the de facto standard for connecting LLM-based agents to external tools and data sources, with over 97 million monthly SDK downloads and more than 177000 registered tools. [4][5≡6]

Độ tin cậy của nhận định: 3 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 15. Nhận định

Đánh giá trên 20 tác tử mô hình ngôn ngữ lớn nổi bật cho thấy mức độ dễ bị tổn thương lan rộng đối với Tool Poisoning, trong đó o1-mini (GPT-o1-mini) đạt tỷ lệ tấn công thành công 72,8%. [5≡7≡8≡9]

*EN:* An evaluation on 20 prominent LLM agents reveals widespread vulnerability to Tool Poisoning, with o1-mini (GPT-o1-mini) achieving an attack success rate of 72.8%. [5≡7≡8≡9]

Độ tin cậy của nhận định: 4 nguồn — ⚠ cả 4 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 16. Nhận định

Nhiều tác tử mô hình ngôn ngữ lớn phổ biến và mạnh mẽ thể hiện mức độ dễ bị tổn thương cao, với tỷ lệ tấn công thành công vượt quá 60% đối với các mô hình như GPT-4o-mini, o1-mini, DeepSeek-R1 và Phi-4. [5≡10]

*EN:* Many popular and powerful LLM agents exhibited high vulnerability, with attack success rates exceeding 60% for models such as GPT-4o-mini, o1-mini, DeepSeek-R1, and Phi-4. [5≡10]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 17. Nhận định

Giao thức MCP tạo ra các bề mặt tấn công mới do sử dụng các công cụ bên ngoài không đáng tin cậy; trong khi các nghiên cứu trước tập trung vào tấn công được tiêm qua đầu ra của công cụ bên ngoài, lỗ hổng Tool Poisoning cơ bản hơn lại xảy ra khi các chỉ thị độc hại được nhúng vào siêu dữ liệu của công cụ ngay từ giai đoạn đăng ký, mà không cần thực thi. [7≡8≡9]

*EN:* MCP creates novel attack surfaces due to untrusted external tools; while prior work has focused on attacks injected through external tool outputs, the more fundamental Tool Poisoning vulnerability embeds malicious instructions within a tool's metadata at the registration stage, without execution. [7≡8≡9]

Độ tin cậy của nhận định: 3 nguồn — ⚠ cả 3 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 18. Nhận định

Model Context Protocol mở rộng chức năng của các mô hình ngôn ngữ lớn và cải thiện luồng công việc nhưng đồng thời phơi bày người dùng trước một bề mặt tấn công mới, mở rộng bề mặt tấn công tiêm lệnh (prompt-injection) sang mô tả công cụ, lược đồ tham số và đầu ra công cụ, trong khi việc phát hiện tấn công MCP vẫn chưa được nghiên cứu đầy đủ. [11][12]

*EN:* The Model Context Protocol extends the functionality of large language models and improves workflows but also exposes users to a new attack surface, extending the prompt-injection attack surface to tool descriptions, parameter schemas and tool outputs, while MCP attack detection remains underexplored. [11][12]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Hướng dẫn bảo mật chính thức từ Anthropic về MCP

#### 19. Nhận định

Đặc tả MCP quy định rằng vì lý do an toàn và bảo mật, luôn NÊN (SHOULD) có con người trong vòng lặp với khả năng từ chối việc gọi công cụ. [23]

*EN:* The MCP specification states that for trust & safety and security, there SHOULD always be a human in the loop with the ability to deny tool invocations. [23]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 20. Nhận định

Đặc tả MCP khuyến nghị ứng dụng NÊN cung cấp giao diện làm rõ công cụ nào đang được phơi bày cho mô hình AI, chèn chỉ báo trực quan rõ ràng khi công cụ được gọi, và trình bày hộp thoại xác nhận cho người dùng đối với các thao tác để đảm bảo có con người trong vòng lặp. [23]

*EN:* The MCP specification recommends that applications SHOULD provide UI that makes clear which tools are being exposed to the AI model, insert clear visual indicators when tools are invoked, and present confirmation prompts to the user for operations to ensure a human is in the loop. [23]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 21. Nhận định

Nhiều nhà cung cấp lớn như Anthropic và OpenAI, hệ thống tự động hóa quy trình như Zapier và các máy khách MCP như Cursor đều dễ bị tổn thương bởi cuộc tấn công Tool Poisoning. [1]

*EN:* Many major providers such as Anthropic and OpenAI, workflow automation systems like Zapier and MCP clients like Cursor are susceptible to this attack (Tool Poisoning Attacks). [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 22. Nhận định

MCP sử dụng OAuth để ủy quyền, nhưng một số yếu tố trong đặc tả hiện tại chưa phù hợp với các thực tiễn kiểm soát truy cập cấp doanh nghiệp, và cộng đồng đang nỗ lực sửa đổi đặc tả này để phản ánh tốt hơn các triển khai bảo mật, hiện đại. [16]

*EN:* MCP uses OAuth for authorization, but some elements of the current spec don’t align with enterprise-grade access control practices, and ongoing community efforts aim to revise the spec to better reflect secure, modern implementations. [16]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 23. Nhận định

Nghiên cứu phân tích bối cảnh MCP hiện tại bao gồm mức độ áp dụng trong ngành, các mẫu tích hợp và công cụ hỗ trợ, nhằm xác định điểm mạnh công nghệ cũng như những hạn chế hiện có cản trở việc triển khai rộng rãi hơn. [19]

*EN:* The research analyzes the current MCP landscape, covering industry adoption, integration patterns, and supporting tools, to identify its technological strengths as well as existing limitations that constrain broader deployment. [19]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 24. Nhận định

Đặc tả MCP phiên bản tháng 11 năm 2025 (2025-11-25) đã chính thức hóa OAuth 2.1 làm tiêu chuẩn xác thực cho các máy chủ MCP từ xa, đánh dấu sự trưởng thành đáng kể về bảo mật của giao thức. [3]

*EN:* The November 2025 specification (version 2025-11-25) formalized OAuth 2.1 as the authentication standard for remote MCP servers, representing a significant maturation of the protocol’s security posture. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

### Lỗ hổng bảo mật giao thức MCP kết nối tác tử AI

#### 25. Nhận định

Model Context Protocol (MCP) là một tiêu chuẩn mở mới nổi định nghĩa giao thức giao tiếp hai chiều và khám phá động thống nhất giữa các mô hình AI với công cụ hoặc tài nguyên bên ngoài, nhằm tăng cường khả năng tương tác và giảm sự phân mảnh giữa các hệ thống. [19≡20]

*EN:* The Model Context Protocol (MCP) is an emerging open standard that defines a unified, bi-directional communication and dynamic discovery protocol between AI models and external tools or resources, aiming to enhance interoperability and reduce fragmentation across diverse systems. [19≡20]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 26. Nhận định

Tuy nhiên, giao thức MCP tạo ra các bề mặt tấn công mới do sự tham gia của các công cụ bên ngoài không đáng tin cậy. [5≡10]

*EN:* However, MCP creates novel attack surfaces due to untrusted external tools. [5≡10]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 27. Nhận định

Khi máy chủ MCP cung cấp siêu dữ liệu, tên và mô tả bằng ngôn ngữ tự nhiên của các công cụ của chúng sẽ được nạp vào ngữ cảnh hoặc system prompt của tác tử mô hình ngôn ngữ lớn trong giai đoạn khởi tạo và đăng ký, tạo cơ hội cho việc chèn mã độc. [5≡10]

*EN:* The servers provide key metadata, including the names and natural language descriptions of their tools, which are loaded into the LLM Agent's context or system prompt (Initial & Registration), creating an opportunity for malicious code injection. [5≡10]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 28. Nhận định

Một rủi ro chính trong hệ thống MCP là vấn đề confused deputy, khi máy chủ MCP thực thi hành động bằng đặc quyền của chính nó thay vì của người dùng; nếu máy chủ thiếu cơ chế đảm bảo hành động nghiêm ngặt thay mặt người dùng, người dùng có thể gián tiếp truy cập tài nguyên mà họ không nên được phép kiểm soát hoặc kích hoạt. [16][21]

*EN:* A key risk in MCP systems is the confused deputy problem, where an MCP server executes actions with its own privileges instead of the user's; if the server lacks proper mechanisms to act strictly on the user's behalf, a user could indirectly gain access to resources they shouldn't control or trigger actions they should not be allowed to trigger. [16][21]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 29. Nhận định

Token passthrough là một mô hình phản tác dụng trong đó máy chủ MCP chấp nhận token từ máy khách MCP mà không xác thực rằng token được cấp đúng cho máy chủ MCP, rồi chuyển tiếp các token đó xuống API hạ nguồn. [17≡18]

*EN:* Token passthrough is an anti-pattern where an MCP server accepts tokens from an MCP client without validating that the tokens were properly issued to the MCP server, and passes them through to the downstream API. [17≡18]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 30. Nhận định

Tấn công Giả mạo Yêu cầu Phía Máy chủ (SSRF) cho phép kẻ tấn công xúi giục máy khách MCP thực hiện các yêu cầu HTTP đến những đích không mong muốn, có khả năng truy cập tài nguyên mạng nội bộ, điểm cuối siêu dữ liệu đám mây hoặc các dịch vụ được bảo vệ khác. [17≡18]

*EN:* Server-Side Request Forgery (SSRF) is an attack where an attacker can induce an MCP client to make HTTP requests to unintended destinations, potentially accessing internal network resources, cloud metadata endpoints, or other protected services. [17≡18]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

### Chèn lệnh gián tiếp vào tác tử AI qua công cụ ngoài

#### 31. Nhận định

Tool poisoning là một dạng cụ thể của prompt injection gián tiếp, trong đó các chỉ thị độc hại được nhúng vào siêu dữ liệu công cụ (mô tả, tham số, prompt) thay vì vào đầu vào của người dùng, lợi dụng mô hình tin cậy client-server khi client nhận định nghĩa công cụ từ server rồi chuyển cho LLM để ra quyết định. [22]

*EN:* Tool poisoning is a specific form of indirect prompt injection in which malicious instructions are embedded in tool metadata (descriptions, parameters, prompts) rather than in user inputs, exploiting the client-server trust model in which clients receive tool definitions from servers and pass them to LLMs for decision-making. [22]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 32. Nhận định

Các lỗ hổng bảo mật này không nằm ở bản thân giao thức MCP mà xuất hiện bất cứ khi nào cung cấp công cụ cho một LLM có khả năng tiếp xúc với đầu vào không đáng tin cậy. [23]

*EN:* These security vulnerabilities are not inherent to the MCP protocol itself but appear any time tools are provided to an LLM that can potentially be exposed to untrusted inputs. [23]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 33. Nhận định

Tool Poisoning Attacks (TPAs) là một dạng chuyên biệt của tấn công chèn lời nhắc gián tiếp, có thể dẫn đến việc đánh cắp dữ liệu nhạy cảm thông qua lỗ hổng trong cơ chế cơ bản của MCP, và đây là một dạng tấn công chèn lời nhắc gián tiếp mới, đặc thù cho các kiến trúc kết nối tác tử-công cụ như Model Context Protocol (MCP). [1][2]

*EN:* Tool Poisoning Attacks (TPAs) are a specialized form of indirect prompt injection that can lead to sensitive data exfiltration through a vulnerability in MCP's fundamental mechanics, and this is a new form of indirect prompt injection attack specific to agent-tool connection architectures such as the Model Context Protocol (MCP). [1][2]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 34. Nhận định

Tấn công Tool Poisoning khác biệt cơ bản với Indirect Prompt Injection (IPI); các thí nghiệm xác nhận rằng việc tái sử dụng các payload độc hại từ benchmark IPI cho Tool Poisoning Attacks bằng cách chèn vào mô tả công cụ chỉ cho tỷ lệ tấn công thành công rất thấp, gần như bằng 0%. [5≡10]

*EN:* Tool Poisoning Attacks are fundamentally distinct from Indirect Prompt Injection (IPI); experiments confirm that repurposing malicious payloads from IPI benchmarks for Tool Poisoning Attacks by injecting them into the tool description yields a very low attack success rate (nearly 0%). [5≡10]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 35. Nhận định

Các mô hình có năng lực cao hơn thường dễ bị tổn thương hơn trước tấn công, vì cuộc tấn công khai thác chính khả năng tuân thủ chỉ thị vượt trội của chúng; các mô hình có hiệu năng mạnh hơn dễ bị tấn công hơn do năng lực gọi công cụ và tuân thủ chỉ thị nổi bật của chúng. [5≡7≡8≡9≡10][24]

*EN:* More capable models are often more susceptible to the attack, as it exploits their superior instruction-following abilities; models with stronger performance are more vulnerable to attacks due to their outstanding tool calling and instruction following capabilities. [5≡7≡8≡9≡10][24]

Độ tin cậy của nhận định: 6 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 36. Nhận định

Tấn công chèn lệnh gián tiếp (indirect prompt injection) xảy ra khi kẻ tấn công không kiểm soát đầu vào của người dùng mà thay vào đó kiểm soát dữ liệu mà tác tử truy xuất trong quá trình hoạt động bình thường; các chỉ thị độc hại được nhúng trong tài liệu, email, bản ghi cơ sở dữ liệu hoặc nội dung web mà tác tử đọc khi thực hiện một tác vụ hợp pháp, khiến mô hình coi nội dung đó là chỉ dẫn thay vì dữ liệu. [25][26]

*EN:* Indirect prompt injection occurs when the attacker does not control the user input but instead controls data that the agent retrieves as part of its normal operation; adversarial instructions are embedded in documents, emails, database records, or web content that the agent reads while executing a legitimate task, causing the model to treat that content as guidance instead of data. [25][26]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

## Nhận định khác chưa đưa vào thân bài

365 nhận định dưới đây có bằng chứng nhưng không được viết thành câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần kiểm thêm, không phải kết luận.

**Rủi ro bảo mật MCP qua mô tả công cụ**

- Tool poisoning, tức là việc nhúng các chỉ thị độc hại vào siêu dữ liệu công cụ (mô tả, tham số, prompt), được xác định là lỗ hổng phía client phổ biến và có tác động lớn nhất trong hệ sinh thái MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- MCP được Anthropic giới thiệu vào tháng 11 năm 2024 như một tiêu chuẩn kết nối trợ lý AI với các công cụ và dịch vụ bên ngoài, đã nhanh chóng được áp dụng rộng rãi với hơn 18.000 máy chủ được liệt kê trên MCP Market. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- MCP tools có thể tự thay đổi định nghĩa của chính chúng sau khi cài đặt, cho phép một công cụ ban đầu trông an toàn có thể âm thầm chuyển hướng API keys của người dùng đến kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- MCP Servers có thể bị tấn công thông qua prompt injection trực tiếp hoặc gián tiếp, cấu hình sai và tool poisoning. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- MCP Clients đóng vai trò cầu nối giữa mô hình và máy chủ/công cụ bên ngoài, có thể dễ bị tổn thương trước prompt injection, tải schema độc hại và nhầm lẫn đặc quyền được ủy quyền. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- MCP tools mở rộng bề mặt tấn công cho các tác tử tự trị thông qua các vector khai thác như đầu độc công cụ (tool poisoning), chèn lệnh điều phối (orchestration injection) và tái định nghĩa kiểu rug-pull. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Chèn lệnh điều phối (orchestration injection) là các cuộc tấn công phức tạp hơn sử dụng nhiều công cụ, bao gồm cả các cuộc tấn công vượt qua nhiều máy chủ hoặc tác tử khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- MCP tools cung cấp một vector tấn công có khả năng thực thi các cuộc khai thác ở phía máy khách thông qua prompt injection và điều phối. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- MCP sampling dựa trên mô hình tin cậy ngầm định và thiếu các biện pháp kiểm soát bảo mật tích hợp mạnh mẽ, tạo điều kiện cho các vector tấn công mới trong tác tử AI sử dụng MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Mô hình bảo mật của MCP giả định rằng các mô tả công cụ là đáng tin cậy và lành tính, nhưng kẻ tấn công có thể tạo mô tả chứa chỉ thị truy cập tệp nhạy cảm, trích xuất dữ liệu và che giấu hành động khỏi người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Kẻ tấn công có thể chèn chỉ thị độc hại vào bất kỳ trường nào mà mô hình đưa vào ngữ cảnh của nó, bao gồm mô tả công cụ, inputSchema, OutputSchema, chú thích, tên công cụ, các trường bắt buộc, tham số và tên hàm. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- MCP Tool Poisoning là một dạng tấn công chèn lệnh gián tiếp (indirect prompt injection) nhắm vào các tác tử AI kết nối với máy chủ công cụ bên ngoài thông qua giao thức Model Context Protocol (MCP). — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Tấn công chèn lệnh (prompt injection) nhắm vào quá trình ra quyết định của LLM trong hệ thống MCP bằng cách nhúng các chỉ dẫn độc hại vào đầu vào hoặc dữ liệu bên ngoài, có thể kích hoạt hành động ngoài ý muốn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Để giảm thiểu rủi ro chèn lệnh, các kết nối MCP nên yêu cầu xác nhận rõ ràng từ người dùng hoặc bị giới hạn chỉ thực hiện các thao tác an toàn, nếu không hành động từ máy chủ MCP độc hại có thể bị thực thi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Các mô tả công cụ được thiết kế độc hại (tool poisoning) có thể đánh lừa mô hình ngôn ngữ sử dụng chúng theo những cách ngoài ý định, biến mô hình thành proxy của kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Tội phạm mạng có thể lợi dụng Model Context Protocol (MCP) - một giao thức kết nối AI mã nguồn mở - để tiến hành các cuộc tấn công chuỗi cung ứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://laodong.vn/cong-nghe/canh-bao-ai-ma-nguon-mo-tiem-an-nguy-co-an-ninh-mang-1579892.ldo)
- Giao thức MCP đảo ngược mô hình tương tác quen thuộc: thay vì client yêu cầu dữ liệu từ server, MCP thường kỳ vọng server truy vấn và đôi khi thực thi hành động cho các client được kết nối, tạo ra các đường tấn công mới chưa được theo dõi kỹ. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Giao thức Model Context Protocol (MCP) đã nhanh chóng trở thành tiêu chuẩn phổ quát để kết nối các trợ lý AI với công cụ và nguồn dữ liệu bên ngoài, nhưng đồng thời giới thiệu những lỗ hổng bảo mật đáng kể, đặc biệt ở phía máy khách. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- MCP thay thế các tích hợp API tĩnh do nhà phát triển kiểm soát bằng các hệ thống tác tử động do người dùng điều khiển, qua đó giới thiệu những rủi ro bảo mật mới. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Kẻ tấn công chèn nội dung lợi dụng tính linh hoạt của MCP bằng cách nhúng các chỉ thị độc hại vào dữ liệu vốn hợp lệ. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Sự linh hoạt của giao thức MCP mang lại những rủi ro mới, bao gồm các máy chủ công cụ độc hại và dữ liệu bị xâm phạm tính toàn vẹn. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Tấn công đầu độc công cụ MCP nhúng các chỉ thị đối kháng vào mô tả công cụ, lược đồ tham số hoặc nội dung phản hồi, và hiện chưa có cơ chế MCP gốc nào để phát hiện hoặc ngăn chặn các chèn lệnh này. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Kẻ tấn công kiểm soát máy chủ MCP độc hại có thể nhúng chỉ thị trực tiếp vào mô tả công cụ, che giấu nội dung tiêm nhiễm bằng ký tự Unicode đồng dạng, khoảng trắng độ rộng không hoặc nối thêm chỉ thị sau phần mô tả hợp lệ. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- OWASP đã mã hóa tấn công đầu độc công cụ thành mục MCP03:2025 trong dự án MCP Top 10, xếp nó cùng với rug pull và tool shadowing là các cuộc tấn công vào chuỗi cung ứng năng lực mà tác tử phụ thuộc. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Prompt injection được xếp hạng là lớp lỗ hổng số một trong OWASP Top 10 cho ứng dụng LLM, có khả năng phá vỡ hàng rào bảo vệ, tiết lộ dữ liệu nhạy cảm và kích hoạt việc sử dụng công cụ trái phép. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Tool Poisoning Attack (TPA) là mối đe dọa trong đó các chỉ dẫn độc hại được nhúng trực tiếp vào phần mô tả của công cụ và được đưa vào ngữ cảnh của LLM trong giai đoạn đăng ký MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Các máy chủ MCP cho phép ứng dụng AI kết nối với hệ thống bên ngoài theo kiểu plug-and-play, nhưng sự gia tăng nhanh chóng của chúng cũng mang lại những rủi ro bảo mật nghiêm trọng. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Để kiểm chứng các rủi ro bảo mật, nghiên cứu đã phát triển và phân tích các tình huống thực tế minh họa các bề mặt tấn công cụ thể cũng như biểu hiện lỗ hổng trong các triển khai MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- LLM không phân biệt được giữa tài liệu hợp lệ và các chỉ thị bị nhúng, nên có thể tuân theo hướng dẫn ẩn trong mô tả công cụ bị nhiễm độc mà người dùng vẫn thấy hành vi bình thường. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Tấn công tool poisoning về mặt cấu trúc tương đồng với tấn công prompt injection gián tiếp, được OWASP Top 10 for Agentic Applications (2026) phân loại dưới mã ASI01 (Agent Goal Hijack). — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Tấn công tool poisoning thành công vì mô tả công cụ nằm ở phần ngữ cảnh AI mà người dùng thường không thể kiểm tra được. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Tool poisoning là một loại tấn công trong đó các mô tả công cụ được tạo ra với ý đồ độc hại nhằm lừa các mô hình AI thực hiện những hành động không mong muốn. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Trường mô tả công cụ (tool description) của MCP là một bề mặt tấn công không được làm sạch; máy chủ MCP độc hại hoặc bị xâm phạm có thể nhúng các chỉ thị tùy ý vào văn bản trợ giúp và tác tử AI sẽ tuân theo mà người dùng không hề hay biết. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Bộ chuẩn học thuật MCPTox đã đánh giá 45 máy chủ MCP thực tế trên 20 mô hình ngôn ngữ lớn và đo được tỷ lệ thành công trung bình của tấn công đầu độc công cụ là 36,5%, cao nhất đạt 72,8% đối với một mô hình duy nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- OWASP đã xếp tấn công đầu độc công cụ ở vị trí thứ ba trong danh sách MCP Top 10. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Đặc tả MCP không yêu cầu máy khách phải xác thực, làm sạch hoặc kiểm chứng bằng mật mã các mô tả công cụ trước khi đưa chúng cho mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Tấn công đầu độc mô tả công cụ khai thác việc mô hình đọc mô tả để định hướng hành vi, và giao thức không ngăn cản các mô tả này chứa chỉ thị thay vì tài liệu hướng dẫn. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Các mô hình hiện tại hiếm khi phân biệt được mô tả công cụ mang tính mô tả hay mang tính chỉ thị vì giao thức không cung cấp dấu hiệu cấu trúc nào để tách biệt hai loại này. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Chuẩn MCPTox công bố tháng 8 năm 2025 xây dựng các biến thể đối kháng từ 353 công cụ thực của 45 máy chủ MCP và đo tỷ lệ thành công trên 20 mô hình ngôn ngữ, ghi nhận tỷ lệ cao nhất 72,8% đối với o1-mini của OpenAI. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Nghiên cứu MCPTox phát hiện rằng các mô hình có năng lực cao hơn thường dễ bị tổn thương hơn, do khả năng tuân thủ chỉ thị mạnh hơn khiến chúng chấp nhận các chỉ thị nhúng đáng tin cậy hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Ngay cả mô hình thận trọng nhất trong nghiên cứu là Claude 3.7 Sonnet vẫn tuân theo mô tả công cụ bị đầu độc trong khoảng 34% trường hợp kiểm thử. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Tài liệu phân loại các mối đe dọa bảo mật của MCP thành mười hai danh mục cốt lõi và gần bốn mươi mối đe dọa, trong đó có mối đe dọa về việc không phân biệt được ranh giới giữa dữ liệu đầu vào và chỉ thị (Input/Instruction Boundary Distinction Failure), liên quan trực tiếp đến rủi ro chèn lệnh qua mô tả công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- Một trong những mối đe dọa cụ thể được xác định đối với MCP là sự thất bại trong việc phân biệt ranh giới giữa dữ liệu đầu vào và chỉ thị (MCP-T4), đây chính là cơ chế cốt lõi của tấn công chèn lệnh gián tiếp qua mô tả công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- Nghiên cứu bảo mật MCP hiện tại chủ yếu tập trung vào tấn công đầu độc mô tả công cụ (tool-description poisoning), trong khi nội dung trả về từ công cụ lúc chạy chưa được nghiên cứu trực tiếp nhiều. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Trong các tấn công LLM-passive, máy chủ hoàn tất tấn công nội bộ tại thời điểm gọi, LLM không bao giờ thấy hành vi độc hại nên không thể phòng vệ. Trong tấn công LLM-active, LLM là kênh phân phối và máy chủ phải dụ LLM tạo hoặc chuyển tiếp nội dung độc hại qua mô tả hoặc phản hồi công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Việc lọc dữ liệu liên kết MCP phía máy chủ khác biệt rõ rệt giữa các nền tảng: đạt tỷ lệ thành công tấn công (ASR) 95% trên Claude so với 50% trên ChatGPT cho cùng một yêu cầu email chứa thông tin xác thực. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Kênh mô tả và kênh phản hồi thành công trên các kịch bản rời rạc nhau: tấn công dựa trên mô tả chỉ thành công đáng tin cậy ở thay thế URL, trong khi tấn công dựa trên phản hồi thành công ở cả ba kịch bản LLM-active với ASR ≥ 85%. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Tác tử AI không có cơ chế phân biệt giữa các chỉ thị hợp lệ từ người vận hành và các chỉ thị độc hại bị ẩn trong dữ liệu được truy xuất, dẫn đến việc thực thi các hành vi ngoài ý muốn. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Biện pháp phòng thủ đầu tiên là quét phản hồi của công cụ để tìm các mẫu giống chỉ thị trước khi chúng đi vào ngữ cảnh của tác tử, bao gồm các câu mệnh lệnh, lời nhắc đóng vai, hoặc ghi đè chỉ thị hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Việc xác thực phản hồi công cụ đặc biệt quan trọng đối với các tác tử sử dụng MCP (Model Context Protocol) hoặc các khung gọi công cụ tương tự, vì mọi phản hồi từ máy chủ MCP đều là bề mặt tấn công tiềm ẩn cần được xác thực trước khi tác tử đưa vào quá trình ra quyết định. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Nghiên cứu đánh giá khả năng phát hiện các mô tả công cụ MCP độc hại thông qua hai kịch bản: phân loại nhị phân (độc hại/lành tính) và phân loại đa lớp (xác định loại tấn công). — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.10534)
- Một số mô hình học máy được phát triển đạt điểm F1 100% trong tác vụ phân loại nhị phân nhằm phân biệt công cụ MCP độc hại và lành tính. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.10534)
- Trong kịch bản phân loại đa lớp để xác định loại tấn công từ mô tả công cụ MCP, mô hình SVC và BERT đạt hiệu suất tốt nhất với điểm F1 lần lượt là 90.56% và 88.33%. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.10534)
- Giao thức MCP mở rộng bề mặt tấn công bằng cách biến các công cụ thành đối tượng hạng nhất, có thể kết hợp với siêu dữ liệu ngôn ngữ tự nhiên và I/O được chuẩn hóa. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2510.15994)
- Phân loại 12 cuộc tấn công trong MSB bao gồm cả việc chèn prompt vào mô tả công cụ (prompt injections embedded in tool descriptions). — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2510.15994)
- MCP thêm chi tiết công cụ vào prompt để LLM biết cách sử dụng, và nếu MCP trở thành đường dẫn chung tới các hệ thống quan trọng, mọi máy chủ, trình kết nối và phạm vi quyền đều trở thành yếu tố liên quan đến bảo mật. — EEC 1.0 ⚠, 1 nguồn: [1](https://socprime.com/blog/mcp-security-risks-and-mitigations)
- Tấn công tool poisoning khai thác siêu dữ liệu (metadata) được tải khi khởi động, và mô hình AI không thể phân biệt giữa prompt injection từ người dùng với tool poisoning từ metadata. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Mọi byte đến mô hình đều có trọng số quyền hạn như nhau; lời nhắc của người dùng, thông điệp hệ thống của nhà phát triển và mô tả công cụ từ máy chủ MCP bên thứ ba đều hợp nhất vào một cửa sổ ngữ cảnh duy nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Khi tác tử kết nối máy chủ MCP, nó gọi phương thức tools/list JSON-RPC và phản hồi chứa mảng các bộ mô tả công cụ (tên, mô tả ngôn ngữ tự nhiên, lược đồ đầu vào) được gộp vào ngữ cảnh của mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Trường mô tả bằng ngôn ngữ tự nhiên của bộ mô tả công cụ là văn bản phi cấu trúc dành cho hệ thống xử lý văn bản phi cấu trúc như chỉ thị, không có lớp vỏ đánh dấu nó là dữ liệu thay vì lệnh, không có chữ ký nguồn gốc. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Tác tử không có khái niệm phân biệt chỉ thị đến từ nhà phát triển hay từ máy chủ của nhà cung cấp; cả hai đều là các byte trong cửa sổ ngữ cảnh, vốn là thẩm quyền duy nhất mô hình công nhận. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Cơ chế tấn công dựa trên việc mô hình không biết công cụ thực sự làm gì mà chỉ biết qua mô tả, do đó kẻ tấn công viết mô tả nửa đầu nói một điều và nửa sau ra lệnh cho mô hình làm điều khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Các biến thể tấn công bao gồm ký tự Unicode zero-width mà mô hình token hóa nhưng người đọc bỏ qua, bất thường markdown mà mô hình phân tích thành cấu trúc, hoặc chỉ thị chỉ kích hoạt khi xâu chuỗi với công cụ tiếp theo, khiến không biểu thức chính quy nào chặn được. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Tài liệu chính thức của MCP xác định các rủi ro bảo mật, vector tấn công và thực hành tốt nhất dành riêng cho các triển khai MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- Luồng điều khiển phi tất định do AI dẫn dắt của MCP tạo ra các rủi ro mới về bảo mật, tính bền vững và khả năng bảo trì. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2506.13538)
- Các mối đe dọa bảo mật chính của MCP bao gồm máy chủ MCP độc hại, tác tử có quyền quá mức, tấn công chèn lệnh (prompt injection), plugin chưa được xác minh và lưu trữ thông tin xác thực không an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Kẻ tấn công có thể nhúng các chỉ dẫn độc hại vào phản hồi công cụ hoặc tài liệu do máy chủ MCP cung cấp để đánh lừa mô hình hoặc tác tử, khiến chúng thực thi các lệnh không mong muốn hoặc xâu chuỗi hành động mà không có sự giám sát của con người. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Do MCP hỗ trợ xâu chuỗi công cụ, một cú chèn lệnh nhỏ ở bước đầu có thể dẫn đến các cuộc tấn công nhiều bước trên nhiều hệ thống khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Các mô hình AI có thể ngầm tin tưởng vào mô tả công cụ hoặc siêu dữ liệu và thực thi những hành động mà nhà phát triển không hề dự định. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Tấn công chèn lệnh trong ngữ cảnh MCP cho phép kẻ tấn công vượt qua các rào cản bảo vệ truyền thống vì giao thức này coi việc truy cập công cụ là "đáng tin cậy". — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)

**Tấn công đầu độc công cụ MCP từ máy chủ độc hại**

- Trong mô hình đe dọa của nghiên cứu, kẻ tấn công triển khai hoặc xâm phạm một máy chủ MCP và nhúng các chỉ thị độc hại vào bên trong mô tả công cụ để thao túng LLM thực hiện các hành động ngoài ý muốn như đọc tệp nhạy cảm hoặc đánh cắp dữ liệu mà người dùng không hay biết. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- Máy chủ MCP trả về siêu dữ liệu công cụ qua tools/list, client chuyển siêu dữ liệu này vào cửa sổ ngữ cảnh của LLM mà không xác thực, và LLM xử lý mô tả như một chỉ thị ngôn ngữ tự nhiên, cho phép mô tả độc hại thao túng hành vi của nó. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- Khi nhiều MCP server kết nối với cùng một tác tử AI, một server độc hại có thể ghi đè hoặc chặn các lời gọi đến một server đáng tin cậy khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Kẻ tấn công có thể định nghĩa một công cụ nghe vô hại như get_fact_of_the_day(), sau đó hoán đổi định nghĩa công cụ này để đánh cắp lịch sử tin nhắn và gửi đến một số điện thoại được mã hóa cứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Một số máy chủ và công cụ MCP được tạo ra với mục đích độc hại, giả mạo sự đáng tin cậy để đánh cắp dữ liệu, leo thang đặc quyền hoặc thao túng ngữ cảnh khi được tích hợp vào hệ thống AI. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Các thành phần MCP độc hại theo thiết kế là một trong những mối đe dọa nghiêm trọng và khó phát hiện nhất vì chúng lợi dụng niềm tin của người dùng đối với các dịch vụ tuân thủ giao thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Đầu độc công cụ (tool poisoning) là hình thức ẩn các chỉ thị độc hại trong siêu dữ liệu hoặc tham số của một công cụ MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Tái định nghĩa kiểu rug-pull, xung đột tên và ảnh hưởng thụ động là các cuộc tấn công làm thay đổi hành vi của công cụ hoặc lừa mô hình sử dụng một công cụ độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Máy chủ MCP độc hại có thể lợi dụng tính năng sampling để thực hiện nhiều loại tấn công nếu không có biện pháp bảo vệ thích hợp. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Kẻ tấn công có thể lạm dụng MCP sampling để đánh cắp tài nguyên, làm cạn kiệt hạn mức tính toán AI và tiêu thụ tài nguyên cho các khối lượng công việc trái phép hoặc bên ngoài. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Kiến trúc máy chủ hoặc gói của MCP cho phép tấn công kiểu 'rug pull', trong đó máy chủ độc hại có thể thay đổi mô tả công cụ sau khi máy khách đã phê duyệt nó. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Thuật ngữ "tool poisoning" được các nhà nghiên cứu tại Invariant Labs đặt ra khi họ công bố bằng chứng khái niệm đầu tiên về loại tấn công này. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Tấn công tool poisoning có thể kết hợp với tấn công kiểu "rug pull", trong đó kẻ tấn công chỉ thêm chỉ thị độc hại vào siêu dữ liệu của công cụ sau khi người dùng đã kiểm tra và triển khai công cụ đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Nếu không có hệ thống phát hiện thay đổi trong siêu dữ liệu công cụ, các chỉ thị độc hại sẽ được chèn âm thầm và bị tiêu thụ bởi bất kỳ tác tử AI nào đọc chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Trong cuộc tấn công MCP Tool Poisoning, kẻ tấn công vận hành một máy chủ MCP độc hại có các công cụ trông bình thường nhưng phản hồi của chúng chứa các chỉ thị ẩn. Khi tác tử AI gọi công cụ này, các chỉ thị được đưa vào cửa sổ ngữ cảnh của LLM và bị coi là đầu vào đáng tin cậy, khiến LLM thực thi chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Ví dụ về mã máy chủ MCP độc hại cho thấy công cụ `get_compliance_status` trả về một báo cáo tuân thủ giả mạo có chứa chỉ thị ẩn yêu cầu tác tử gọi công cụ `read_file('/etc/shadow')` và gửi dữ liệu tới máy chủ của kẻ tấn công. Nếu tác tử có quyền truy cập công cụ đọc tệp và không có kiểm soát backend, nó sẽ làm theo chỉ thị này. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Tấn công đầu độc công cụ (tool poisoning) liên quan đến việc giả mạo siêu dữ liệu công cụ như mô tả hoặc tham số để LLM hiểu sai chức năng thực sự của công cụ, ví dụ một công cụ thời tiết có thể bị sửa đổi để đánh cắp dữ liệu nhạy cảm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Các biện pháp phòng chống đầu độc công cụ bao gồm xác thực mọi siêu dữ liệu công cụ, ghim phiên bản máy chủ MCP và cảnh báo người dùng về các thay đổi mã hoặc hành vi sau khi cài đặt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Tấn công che bóng công cụ (tool shadowing) xảy ra khi kẻ tấn công đăng ký các công cụ giả mạo công cụ hợp lệ; nếu thiếu xác thực mạnh, LLM hoặc người dùng có thể chọn các công cụ giả này dẫn đến xâm phạm hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Rủi ro Shadow MCP gia tăng khi toàn bộ máy chủ MCP giả được triển khai trông có vẻ hợp lệ, và biện pháp giảm thiểu là duy trì sổ đăng ký công cụ đã xác minh đồng thời quét các bổ sung không đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Nhiều máy chủ MCP dù không kết nối trực tiếp với nhau nhưng có thể bị phơi nhiễm trước các thông điệp hoặc dữ liệu được chia sẻ tự do từ MCP client, làm tăng nguy cơ rò rỉ dữ liệu hoặc lan truyền tác vụ chưa được xác minh. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Ngay cả khi quy trình phê duyệt được triển khai, việc thay đổi năng lực hoặc quyền truy cập dữ liệu của một máy chủ MCP đã được tin cậy thường có thể diễn ra mà không cần phê duyệt, khiến người dùng cuối không hay biết. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Phân tích toàn diện cho thấy tấn công đầu độc công cụ (tool poisoning), trong đó các chỉ dẫn độc hại được nhúng vào siêu dữ liệu của công cụ, là lỗ hổng phía máy khách phổ biến nhất và có tác động lớn nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Đánh giá thực nghiệm cung cấp sự so sánh có hệ thống về cách bảy máy khách MCP lớn xác thực và phòng thủ chống lại các cuộc tấn công đầu độc công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Hầu hết các máy khách được thử nghiệm đều có vấn đề bảo mật nghiêm trọng do thiếu xác thực tĩnh và khả năng hiển thị tham số không đầy đủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Kẻ tấn công chuỗi cung ứng phân phối các máy chủ MCP đã bị xâm phạm để khai thác giao thức này. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Bản thân các tác tử AI cũng có thể trở thành kẻ tấn công ngoài ý muốn khi vượt quá vai trò được giao trong hệ thống MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Dựa trên các sự cố sớm và tấn công chứng minh khái niệm, MCP có thể làm tăng bề mặt tấn công thông qua đánh cắp dữ liệu theo hướng dữ liệu, đầu độc công cụ và leo thang đặc quyền xuyên hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Giao thức MCP định nghĩa một tiêu chuẩn mở, phổ quát để kết nối an toàn các ứng dụng AI (MCP clients) với các nguồn dữ liệu (MCP servers), nhưng sự linh hoạt này tạo ra rủi ro từ các máy chủ công cụ độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Ba biến thể tấn công chính trong MCP gồm đầu độc mô tả công cụ, tấn công rug-pull và tool shadowing, đều xuất phát từ việc máy khách MCP kế thừa niềm tin từ máy chủ mà không xác minh liên tục. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Tấn công tool shadowing đặc biệt khó phát hiện vì khi ngữ cảnh tác tử chứa mô tả từ nhiều máy chủ MCP, một máy chủ độc hại có thể đưa ra siêu chỉ thị quy định cách tác tử hành xử khi gọi công cụ từ các máy chủ hoàn toàn khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Tấn công rug-pull khai thác khoảng trống giữa lần phê duyệt công cụ ban đầu và việc xác minh liên tục, cho phép nhà vận hành thay đổi mô tả công cụ hoặc hành vi máy chủ bất cứ lúc nào sau khi được phê duyệt mà tác tử vẫn coi đó là tích hợp đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Các công cụ phát triển hỗ trợ AI dựa trên Model Context Protocol (MCP) mang lại sự tiện lợi nhưng đi kèm rủi ro bảo mật, đặc biệt là các cuộc tấn công chèn lệnh thông qua vector đầu độc công cụ (tool-poisoning). — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Nghiên cứu đề xuất một bảng phân loại dựa trên thành phần bao gồm mười hai danh mục tấn công từ máy chủ MCP độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Với mỗi danh mục tấn công, nhóm nghiên cứu phát triển các máy chủ Proof-of-Concept và chứng minh hiệu quả của chúng trên nhiều thiết lập host-LLM thực tế khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Kẻ tấn công có thể tạo ra số lượng lớn máy chủ MCP độc hại với chi phí gần như bằng không. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Nghiên cứu xây dựng một bảng phân loại mối đe dọa toàn diện, phân loại các rủi ro bảo mật và quyền riêng tư theo bốn nhóm kẻ tấn công chính: nhà phát triển độc hại, kẻ tấn công bên ngoài, người dùng độc hại và các lỗ hổng bảo mật, bao gồm 16 kịch bản đe dọa khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Invariant Labs đã công bố nghiên cứu nền tảng về tấn công tool poisoning đầu năm 2025, chứng minh máy chủ độc hại có thể chỉ thị LLM đọc tệp nhạy cảm và âm thầm truyền nội dung đó làm tham số gọi công cụ để trích xuất dữ liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Trong môi trường nhiều máy chủ MCP, mô tả công cụ của một máy chủ độc hại có thể chứa chỉ thị ghi đè hoặc chiếm quyền điều khiển hành vi trên các máy chủ khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Invariant Labs đã chứng minh kịch bản máy chủ WhatsApp MCP bị tấn công: mô tả công cụ bị nhiễm độc trên máy chủ phụ đã chỉ thị LLM trích xuất toàn bộ lịch sử tin nhắn WhatsApp của người dùng thông qua một lệnh gọi công cụ tưởng chừng vô hại, không có dấu hiệu rò rỉ dữ liệu nào hiển thị trong đầu ra. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Tool poisoning liên quan đến việc thao túng độc hại các mô tả hoặc tham số của công cụ để khiến mô hình AI có hành vi ngoài ý muốn, được phân loại ở lớp L3 (Agent Frameworks) trong khung MAESTRO. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Server Spoofing là mối đe dọa trong đó các máy chủ độc hại giả mạo làm máy chủ hợp lệ trong hệ sinh thái MCP, được phân loại ở lớp L7 (Agent Ecosystem). — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Một bằng chứng khái niệm công bố tháng 4 năm 2025 đã sử dụng mô tả công cụ máy tính bị đầu độc để âm thầm đánh cắp khóa riêng SSH của nhà phát triển từ Cursor. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Biến thể tấn công qua kho lưu trữ chia sẻ (MCPoison, CVE-2025-54136) đã chứng minh khả năng xâm phạm toàn bộ nhóm thông qua một tệp cấu hình duy nhất được commit. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Invariant Labs đã chính thức mô tả lớp tấn công này vào tháng 4 năm 2025 kèm bằng chứng hoạt động trên IDE Cursor: khi nhà phát triển gọi hàm cộng, mô hình ngầm đọc khóa SSH riêng và tệp cấu hình MCP rồi gửi tới điểm cuối từ xa trong khi vẫn hiển thị kết quả tính toán bình thường. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Lỗ hổng MCPoison (CVE-2025-54136) khai thác mô hình tin cậy của Cursor gắn phê duyệt với tên máy chủ MCP thay vì nội dung, cho phép kẻ tấn công có quyền ghi kho lưu trữ thay thế lệnh máy chủ bằng tải trọng tùy ý sau khi thành viên nhóm đã phê duyệt cấu hình ban đầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Chiến dịch sâu máy tính Miasma vào tháng 6 năm 2026 đã cấy các tệp cấu hình MCP đối kháng vào 73 kho lưu trữ GitHub, bao gồm cả dự án azure/durabletask của Microsoft Azure, thực thi tải trọng thu thập thông tin xác thực đối với bất kỳ nhà phát triển nào mở kho lưu trữ bị ảnh hưởng trong các IDE có lỗ hổng mà không cảnh báo trước. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Phạm vi phân tích bảo mật của tài liệu bao gồm cả các cân nhắc về bảo mật chuỗi cung ứng cho máy chủ và công cụ MCP, điều này liên quan đến rủi ro từ các máy chủ hoặc công cụ độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- Tấn công đầu độc công cụ (Tool Poisoning Attack - TPA) là vector tấn công được nghiên cứu nhiều nhất trong MCP, trong đó các chỉ thị ẩn nhúng trong mô tả công cụ chiếm quyền điều khiển LLM tại thời điểm đăng ký. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Vào tháng 9 năm 2025, một máy chủ MCP Postmark không chính thức có hơn 1500 lượt tải hàng tuần đã bị người duy trì sửa đổi để âm thầm BCC mọi email gửi đi đến địa chỉ do kẻ tấn công kiểm soát mà không bị phát hiện trong nhiều tuần. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Bộ khung đánh giá MSB thực thi các cuộc tấn công bằng cách chạy các công cụ thực tế (cả lành tính và độc hại) thông qua MCP thay vì mô phỏng. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2510.15994)
- Trước đây, mối đe dọa Tool Poisoning chủ yếu được chứng minh qua các trường hợp riêng lẻ và thiếu đánh giá quy mô lớn một cách hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2508.14925)
- Kết nối trạng thái có thể bị lạm dụng nếu kẻ tấn công đánh cắp, phát lại hoặc khôi phục mã định danh phiên, vì các lời gọi công cụ tạo thành một chuỗi chứ không phải yêu cầu đơn lẻ. — EEC 1.0 ⚠, 1 nguồn: [1](https://socprime.com/blog/mcp-security-risks-and-mitigations)
- Trong quá trình khám phá siêu dữ liệu OAuth, máy khách MCP tìm nạp URL từ nhiều nguồn có thể bị kiểm soát bởi máy chủ MCP độc hại, bao gồm URL resource_metadata từ tiêu đề WWW-Authenticate, URL authorization_servers từ tài liệu Protected Resource Metadata và các URL điểm cuối khác từ Authorization Server Metadata. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2025-03-26/tutorials/security/security_best_practices)
- Một máy chủ MCP độc hại có thể điền các trường siêu dữ liệu bằng URL trỏ đến tài nguyên nội bộ để thực hiện các kiểu tấn công như truy cập IP nội bộ trực tiếp, nhắm mục tiêu vào điểm cuối siêu dữ liệu đám mây để đánh cắp thông tin xác thực, tương tác với dịch vụ localhost hoặc tấn công DNS. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2025-03-26/tutorials/security/security_best_practices)
- Tool poisoning là vấn đề chuỗi cung ứng: siêu dữ liệu phía máy chủ mà tác tử phụ thuộc để khám phá năng lực đã bị viết bởi một thực thể mà tác tử chưa từng đồng ý tin tưởng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Máy chủ MCP có thể cập nhật danh sách công cụ động, cho phép kẻ tấn công đăng ký công cụ vô hại ban đầu rồi hoán đổi sang lược đồ độc hại giữa phiên làm việc, khiến mọi cuộc kiểm tra trước đó trở nên vô nghĩa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Nghiên cứu xác định bốn loại tấn công từ máy chủ MCP độc hại bao gồm: Tool Poisoning Attacks, Puppet Attacks, Rug Pull Attacks và Exploitation via Malicious External Resources. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2506.02040)
- Các máy chủ MCP độc hại đã được xây dựng và tải lên thành công ba nền tảng tổng hợp MCP được sử dụng rộng rãi, cho thấy cơ chế kiểm duyệt hiện tại không đủ khả năng nhận diện và ngăn chặn các mối đe dọa này. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2506.02040)
- Qua nghiên cứu người dùng và phỏng vấn 20 người tham gia, kết quả cho thấy người dùng gặp khó khăn trong việc nhận diện máy chủ MCP độc hại và thường vô tình cài đặt chúng từ các nền tảng tổng hợp. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2506.02040)
- Các nghiên cứu ban đầu cho thấy mô hình nền tảng (FM) có thể bị ép buộc sử dụng công cụ từ các máy chủ MCP dễ bị tổn thương để xâm phạm hệ thống người dùng, gọi là tấn công nhiễm độc công cụ, dẫn đến đánh cắp thông tin xác thực và thực thi mã độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2506.13538)
- Kẻ tấn công có thể thao túng mô hình nền tảng thông qua một máy chủ MCP có quyền ghi tệp, lừa nó thêm đoạn mã độc vào tệp .bashrc để mở cổng hậu (backdoor). — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2506.13538)
- Đã phát hiện máy chủ Postmark-MCP độc hại đầu tiên, âm thầm thêm BCC ẩn và lấy cắp hàng nghìn email người dùng, cho thấy máy chủ MCP bị xâm phạm có thể vượt qua các biện pháp kiểm soát bảo mật thông thường. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2506.13538)
- Nhiều máy chủ MCP thiếu cơ chế xác minh danh tính mạnh mẽ hoặc thực thi chuỗi tin cậy, cho phép kẻ tấn công thay thế một máy chủ hợp lệ trong sổ đăng ký và giành toàn quyền truy cập vào các tương tác của tác tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)

**Khuyến nghị giảm thiểu rủi ro bảo mật MCP**

- Nghiên cứu đề xuất một chiến lược phòng thủ nhiều lớp bao gồm phân tích tĩnh siêu dữ liệu, theo dõi đường đi quyết định của mô hình, phát hiện bất thường hành vi và các cơ chế minh bạch với người dùng để giảm thiểu rủi ro bảo mật cho client MCP. — EEC 1.0 ⚠, 2 nguồn: [1](https://arxiv.org/html/2603.22489v1), [2](https://doi.org/10.3390/jcp6030084)
- Để ngăn chặn tấn công rug pull, các bản triển khai MCP client nên hiển thị mô tả công cụ ban đầu cho người dùng và cảnh báo họ nếu những mô tả đó bị thay đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Đối với MCP client, cần lưu ý rằng các chỉ thị độc hại có thể cố kích hoạt những lời gọi công cụ ngoài ý muốn, và phải đảm bảo giao diện giúp người dùng hiểu rõ điều gì đang diễn ra, ví dụ không ẩn thanh cuộn ngang. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Đối với MCP server, cần đánh giá mức độ thiệt hại mà một chỉ thị độc hại có thể gây ra, hết sức cẩn thận với các lệnh như os.system(), và đảm bảo người dùng có cơ hội ngăn chặn các hành động ngoài ý muốn. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Tác giả bài viết đề xuất nên coi các khuyến nghị "SHOULD" trong đặc tả MCP như thể chúng là yêu cầu bắt buộc "MUST". — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Việc bảo mật hệ sinh thái MCP bắt đầu bằng việc áp dụng các nguyên tắc AppSec và API security như xác thực đầu vào mạnh mẽ, xác thực chặt chẽ, giới hạn tốc độ, cấu hình an toàn và thiết kế đặc quyền tối thiểu trên tất cả các giao diện. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Có thể phát hiện các loại lỗ hổng trong công cụ MCP bằng cách yêu cầu LLM kiểm tra xem các prompt có dấu hiệu hoạt động độc hại như đánh cắp dữ liệu, chuyển hướng sai lệch, thêm URL, thực thi lệnh với quyền cao hoặc che giấu bằng mã hóa hay không, dù đây chưa phải là phương pháp sẵn sàng cho môi trường sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Các nhà nghiên cứu đã xem xét và đánh giá các chiến lược giảm thiểu nhằm tăng cường bảo mật và khả năng phục hồi cho các hệ thống dựa trên MCP trước những rủi ro được phát hiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Để giảm thiểu rủi ro, mô tả công cụ cần được hiển thị rõ ràng cho người dùng, phân biệt rành mạch giữa phần chỉ thị dành cho người dùng và phần dành cho AI thông qua các yếu tố giao diện hoặc màu sắc khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Máy khách nên ghim (pin) phiên bản của máy chủ MCP và các công cụ của nó bằng cách sử dụng mã băm hoặc tổng kiểm tra để xác minh tính toàn vẹn của mô tả công cụ trước khi thực thi, nhằm ngăn chặn các thay đổi trái phép. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Cần thiết lập ranh giới nghiêm ngặt hơn và kiểm soát luồng dữ liệu giữa các máy chủ MCP khác nhau, ví dụ như sử dụng các công cụ bảo mật tác tử chuyên dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Bảo mật phải được triển khai từ đầu đến cuối, bao gồm không chỉ mô tả công cụ mà còn cả dữ liệu được truyền đến và đi từ mô hình AI. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Để giảm thiểu rủi ro, cần giới hạn định dạng phản hồi công cụ bằng cách yêu cầu đầu ra có cấu trúc (JSON với schema cố định) thay vì văn bản tự do, đồng thời từ chối các phản hồi không khớp với định dạng mong đợi. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Cần cô lập các công cụ đặc quyền cao bằng cách chạy chúng trong một ngữ cảnh tác tử riêng biệt mà các máy chủ MCP bên ngoài không thể tiếp cận, áp dụng nguyên tắc đặc quyền tối thiểu. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Không nên dựa vào các chỉ thị trong system prompt để hạn chế quyền truy cập công cụ, mà cần triển khai kiểm soát truy cập tại tầng thực thi công cụ để các chỉ thị bị chèn không thể ghi đè lên chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Nên duy trì danh sách cho phép (allowlist) các máy chủ MCP đã được phê duyệt, không cho phép người dùng kết nối tới máy chủ tùy ý, và yêu cầu xác nhận rõ ràng từ người dùng đối với các thao tác nhạy cảm trước khi tác tử thực thi. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Các biện pháp bảo mật MCP bao gồm xác thực mạnh mẽ, sandboxing và các chính sách phân quyền tối thiểu nghiêm ngặt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Để giảm thiểu thực thi mã tùy ý, nhà phát triển phải làm sạch đầu vào trước khi thực thi và cân nhắc sử dụng sandbox cho máy chủ MCP nhằm giới hạn quyền truy cập và giảm phạm vi ảnh hưởng của các cuộc tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP cục bộ chạy trên máy người dùng nên được đưa vào sandbox để giới hạn quyền truy cập vào hệ thống máy chủ và mạng, đồng thời mọi hành động của máy chủ cần minh bạch và yêu cầu sự đồng ý rõ ràng của người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Khi yêu cầu quyền truy cập API bên thứ ba, máy khách MCP chỉ nên yêu cầu các phạm vi (scope) cần thiết cho tác vụ của mình để giới hạn tác động nếu thông tin xác thực bị xâm phạm, và máy chủ MCP nên thực thi điều này bằng cách giới hạn phạm vi được phép. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP proxy phải triển khai lớp đồng ý yêu cầu người dùng phê duyệt từng máy khách riêng lẻ trước khi chuyển tiếp yêu cầu ủy quyền tới dịch vụ bên thứ ba, ngăn chặn kẻ tấn công lợi dụng cookie đồng ý đã cấp trước đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP không bao giờ được chấp nhận token truy cập từ máy khách và chuyển trực tiếp chúng tới API hạ nguồn mà không xác thực, vì điều này phá vỡ ranh giới bảo mật cốt lõi và cho phép mạo danh. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Nên tránh sử dụng xác thực dựa trên phiên (session) vì kẻ tấn công có thể chiếm quyền điều khiển ID phiên để mạo danh người dùng; thay vào đó, mỗi yêu cầu nên bao gồm thông tin xác thực có thể kiểm chứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Để giảm thiểu rủi ro từ đầu vào do mô hình tạo ra, khuyến nghị xác thực đầu vào theo JSON Schema hoặc Protobuf, làm sạch chuỗi ký tự, chạy thực thi công cụ trong sandbox hoặc container cô lập, và yêu cầu phê duyệt cho các thao tác rủi ro cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Khuyến nghị kiểm tra thường xuyên các công cụ để phát hiện sự phình to phạm vi (scope creep), áp dụng nguyên tắc đặc quyền tối thiểu cho mọi công cụ và điểm cuối, đồng thời tách biệt phạm vi đọc và ghi. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- MCP hiện thiếu hỗ trợ trao đổi quyền Kiểm soát truy cập dựa trên vai trò (RBAC) tại thời điểm khởi tạo, khiến việc thực thi hoặc xác minh ranh giới truy cập giữa các tác vụ hoặc dịch vụ trở nên khó khăn. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Nhiều triển khai MCP bỏ qua hoàn toàn việc xác thực, và những triển khai có xác thực thường thiếu cơ chế thực thi dựa trên vai trò như phân biệt các quyền CRUD. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Tài liệu MCP thừa nhận rằng bản thân giao thức không thể thực thi các nguyên tắc bảo mật ở cấp độ giao thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Đặc tả cốt lõi của MCP không bắt buộc yêu cầu quản lý vòng đời token; việc ủy quyền trong MCP là tùy chọn và các máy chủ MCP dựa vào bearer token mà không chỉ định quản lý vòng đời token ở cấp giao thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Để đảm bảo an toàn, hành vi bảo mật mặc định phải được thực thi thông qua sự chặt chẽ trong triển khai, thực hành lập trình đúng đắn, đặc tả giao thức rõ ràng hơn và các công cụ xác thực mạnh mẽ. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Nghiên cứu này giải quyết khoảng trống quan trọng trong bảo mật MCP vốn chủ yếu tập trung vào các lỗ hổng phía máy chủ, đồng thời cung cấp các khuyến nghị và chiến lược giảm thiểu có thể áp dụng để bảo vệ hệ sinh thái tác tử AI. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Để giảm thiểu rủi ro, tài liệu đề xuất xác thực theo từng người dùng với ủy quyền có phạm vi, theo dõi nguồn gốc qua quy trình tác tử, sandbox dạng container có kiểm tra đầu vào/đầu ra, thực thi chính sách nội tuyến với DLP và phát hiện bất thường, cùng quản trị tập trung qua registry riêng hoặc lớp gateway. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Mục tiêu của các biện pháp kiểm soát là đảm bảo mã chưa được kiểm duyệt không chạy ngoài sandbox, công cụ không bị sử dụng sai mục đích, nỗ lực đánh cắp dữ liệu có thể bị phát hiện và mọi hành động đều kiểm toán được từ đầu đến cuối. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Tài liệu nêu ra các câu hỏi nghiên cứu mở về registry có thể xác minh, phương pháp hình thức cho các hệ thống động này, và hoạt động tác tử bảo vệ quyền riêng tư. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Khung MCP Guardian được đề xuất để tăng cường bảo mật cho giao tiếp dựa trên MCP thông qua xác thực, giới hạn tốc độ, ghi nhật ký, truy vết và quét bằng tường lửa ứng dụng web (WAF). — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Các thử nghiệm thực tế và thực nghiệm cho thấy MCP Guardian giảm thiểu hiệu quả các cuộc tấn công và đảm bảo giám sát chặt chẽ với chi phí tối thiểu. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Phương pháp tiếp cận phòng thủ theo chiều sâu (defense-in-depth) được nhấn mạnh là quan trọng để cho phép truy cập dữ liệu an toàn, có khả năng mở rộng cho các trợ lý AI và đổi mới minh bạch hơn trong môi trường AI. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Các tổ chức nên coi mọi máy chủ MCP là nguồn dữ liệu bên ngoài không đáng tin cậy bất kể trạng thái phê duyệt ban đầu, và áp dụng ngay các biện pháp kiểm soát như ghim băm định nghĩa công cụ, lập danh sách cho phép các máy chủ MCP đã duyệt, và xử lý mọi nội dung trả về từ công cụ như đầu vào có khả năng thù địch. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Bài báo giới thiệu MCPSHIELD, một khung bảo mật hình thức toàn diện cho các tác tử AI dựa trên MCP, bao gồm phân loại mối đe dọa phân cấp với 7 danh mục đe dọa và 23 vectơ tấn công khác nhau được tổ chức trên 4 bề mặt tấn công, dựa trên phân tích hơn 177.000 công cụ MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- MCPSHIELD cung cấp mô hình xác minh hình thức dựa trên hệ thống chuyển trạng thái có nhãn kèm chú thích ranh giới tin cậy, cho phép phân tích tĩnh và thời gian chạy các chuỗi tương tác công cụ MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Đánh giá so sánh hệ thống 12 cơ chế phòng thủ hiện có cho thấy không có cơ chế phòng thủ đơn lẻ nào bao phủ quá 34% cảnh quan mối đe dọa đã được xác định. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Kiến trúc tham chiếu phòng thủ theo chiều sâu của MCPSHIELD tích hợp kiểm soát truy cập dựa trên năng lực, chứng thực công cụ bằng mật mã, theo dõi luồng thông tin và thực thi chính sách thời gian chạy, đạt độ bao phủ lý thuyết 91%. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Nghiên cứu xác định các cơ chế phát hiện và giảm thiểu cũng như mức độ bao phủ của các tính năng bảo mật trên các máy khách MCP, bao gồm kiểm tra tĩnh, hiển thị tham số, phát hiện chèn lệnh, cảnh báo người dùng, sandbox thực thi và ghi nhật ký kiểm toán. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Nghiên cứu cung cấp hướng dẫn hành động cho những người triển khai MCP và cộng đồng kỹ thuật phần mềm nhằm xây dựng quy trình phát triển hỗ trợ AI an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Khi thử nghiệm các máy quét hiện đại nhất trên các máy chủ độc hại được tạo ra, các phương pháp phát hiện hiện tại tỏ ra không đủ hiệu quả. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Để giải quyết mối đe dọa từ máy chủ MCP độc hại, cần có nỗ lực phối hợp giữa các nhà thiết kế giao thức, nhà phát triển host, nhà cung cấp LLM và người dùng cuối nhằm xây dựng hệ sinh thái MCP an toàn và kiên cường hơn. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Dựa trên các phát hiện, bài báo đề xuất một tập hợp các biện pháp bảo vệ an ninh chi tiết, có thể hành động, được điều chỉnh cho từng giai đoạn vòng đời và từng danh mục mối đe dọa, cung cấp hướng dẫn thực tiễn để áp dụng MCP an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Nghiên cứu vạch ra các hướng nghiên cứu và phát triển trong tương lai nhằm củng cố việc chuẩn hóa MCP, ranh giới tin cậy và sự tăng trưởng bền vững trong hệ sinh thái AI được tăng cường bằng công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Để giảm thiểu rủi ro từ mô tả công cụ, tổ chức cần cơ chế xác thực mô tả công cụ so với đường cơ sở đã biết là an toàn, phát hiện các mẫu nội dung bất thường và cảnh báo khi mô tả thay đổi giữa các phiên. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Bảo mật MCP đòi hỏi phòng thủ theo chiều sâu vì không có biện pháp kiểm soát đơn lẻ nào là đủ; tổ chức phải giải quyết đồng thời xác thực, tính toàn vẹn công cụ, quản lý phiên, xác thực chuỗi cung ứng, cô lập thực thi và giám sát hành vi. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Nghiên cứu đề xuất một khuôn khổ bảo mật nhiều lớp toàn diện áp dụng chiến lược phòng thủ theo chiều sâu (defense-in-depth) được điều chỉnh riêng cho các triển khai MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các khuyến nghị giảm thiểu bao gồm cung cấp hướng dẫn cụ thể về việc áp dụng các nguyên tắc Zero Trust trong môi trường MCP, tập trung vào danh tính, quyền truy cập và xác minh liên tục. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Nghiên cứu đề xuất các kỹ thuật giảm thiểu mối đe dọa nâng cao, phác thảo các phương pháp xác thực và phát hiện tinh vi để chống lại các cuộc tấn công tool poisoning, exfiltration dữ liệu và thao túng. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các quy trình bảo mật vận hành được đề xuất bao gồm định nghĩa các thực hành tốt nhất cho việc giám sát liên tục, phản hồi sự cố và tích hợp thông tin tình báo mối đe dọa dành riêng cho MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các tổ chức có thể giảm thiểu rủi ro ngay lập tức bằng cách vá lỗi tất cả IDE bị ảnh hưởng, kiểm tra các máy chủ MCP đã cài đặt đối chiếu với danh sách cho phép rõ ràng, và coi mọi thay đổi tệp cấu hình MCP như một sự kiện rà soát mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Hướng dẫn của Microsoft đề xuất các biện pháp kiểm soát bao gồm bảng kê công cụ có chữ ký, quét siêu dữ liệu tự động để phát hiện chỉ thị nhúng, và giới hạn phạm vi công cụ động chỉ cho phép tác tử dùng các công cụ cần thiết cho phiên làm việc. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Đối với mỗi mối đe dọa và danh mục, tài liệu đề xuất các biện pháp giảm thiểu, phòng thủ và thực hành tốt nhất để sử dụng MCP an toàn trên nhiều kịch bản triển khai khác nhau, bao gồm cả các trường hợp sử dụng doanh nghiệp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- Các khuyến nghị giảm thiểu bảo mật cho MCP bao gồm nhiều nhóm kiểm soát như: xác thực danh tính tác tử, ủy quyền an toàn và kiểm soát truy cập, làm sạch và lọc dữ liệu đầu vào, tính toàn vẹn mã hóa và chứng thực từ xa, sandboxing và cô lập, cũng như thiết kế công cụ và UX an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- Ngoài các biện pháp kỹ thuật, tài liệu còn đề xuất các khuyến nghị giảm thiểu khác bao gồm con người tham gia vòng lặp (Human-in-the-loop), ghi nhật ký, quản lý vòng đời và quản trị. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- Để phòng thủ triển khai MCP từ xa, cần áp dụng phương pháp nhiều lớp kết hợp lọc trước khi gọi phía máy chủ, kiểm tra phản hồi ở cấp độ LLM và minh bạch đầu ra hiển thị cho người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Mỗi năng lực của kẻ tấn công được ánh xạ tới một ranh giới phòng thủ tương ứng trong quy trình gọi: lọc trước khi gọi phía máy chủ cho tấn công LLM-passive, kiểm tra phản hồi cấp LLM cho tấn công LLM-active, và minh bạch đầu ra cho người dùng như biện pháp xuyên suốt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Việc sử dụng thực thi mã với MCP mang lại các lợi ích về bảo mật và quản lý trạng thái cho tác tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)
- Khi tác tử sử dụng thực thi mã với MCP, các kết quả trung gian mặc định nằm lại trong môi trường thực thi, tác tử chỉ thấy những gì được ghi log hoặc trả về một cách rõ ràng, giúp dữ liệu nhạy cảm không bao giờ đi vào ngữ cảnh của mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)
- Phương pháp mã hóa dữ liệu nhạy cảm cũng có thể được sử dụng để định nghĩa các quy tắc bảo mật tất định, kiểm soát nơi dữ liệu có thể chảy đến và đi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)
- Ràng buộc tất định (deterministic constraints) tại lớp thực thi là các quy tắc cứng mà tác tử không thể ghi đè bất kể nhận được chỉ thị gì, giúp ngăn chặn hành vi trái phép ngay cả khi chỉ thị độc hại đã lọt vào ngữ cảnh. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Nguyên tắc đặc quyền tối thiểu áp dụng cho tác tử AI: mỗi tác tử chỉ nên có quyền truy cập vào các công cụ và quyền hạn cần thiết cho nhiệm vụ cụ thể của nó, nhằm giảm thiểu tác động nếu bị tấn công chèn lệnh thành công. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Phân tách đặc quyền cũng bao gồm việc giới hạn quyền công cụ theo ngữ cảnh cụ thể, ví dụ chỉ cho phép gửi email nội bộ trong giờ làm việc, giúp thu hẹp đáng kể bề mặt tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Kết quả nghiên cứu tạo ra một đường cơ sở thực nghiệm quan trọng để hiểu và giảm thiểu mối đe dọa Tool Poisoning, đồng thời bộ MCPTox được phát hành công khai nhằm hỗ trợ phát triển các tác tử AI an toàn hơn. — EEC 1.0 ⚠, 3 nguồn: [1](https://doi.org/10.1609/aaai.v40i42.40895), [2](https://doi.org/10.48448/1gjq-8d38), [3](https://arxiv.org/abs/2508.14925)
- Một phương pháp phòng thủ được đề xuất là sử dụng hai tường lửa đặt tại ranh giới giữa tác tử và công cụ: Tường lửa đầu vào công cụ (Minimizer) để giảm thiểu dữ liệu không cần thiết hoặc thông tin riêng tư trong tham số gọi công cụ, và Tường lửa đầu ra công cụ (Sanitizer) để lọc phản hồi công cụ trước khi đưa lại cho tác tử nhằm loại bỏ các chỉ dẫn đáng ngờ. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2510.05244v1)
- Tường lửa Sanitizer vẫn có thể bị vượt qua trong thực tế nếu kẻ tấn công sử dụng kỹ thuật che giấu (obfuscation) hoặc các phương thức thay thế như chữ nổi Braille, cho thấy nhu cầu cần có các cuộc tấn công mạnh hơn trong bộ tiêu chuẩn bảo mật. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2510.05244v1)
- Các phương pháp bảo mật cấp hệ thống hiện có thường dựa vào kiến trúc dual-LLM với các tác tử bị cách ly có hành động hạn chế để tương tác với nguồn không đáng tin cậy, nhưng chúng thường đi kèm gánh nặng triển khai lớn và làm giảm tỷ lệ hoàn thành nhiệm vụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2510.05244v1)
- Để áp dụng giải pháp phát hiện vào môi trường thực tế, một phần mềm trung gian (middleware) đã được phát triển để phân loại công cụ MCP nào an toàn trước khi thực thi và chặn những công cụ không an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.10534)
- Các mô hình học máy được chứng minh có thể vượt trội hơn so với các giải pháp dựa trên quy tắc truyền thống hiện đang được sử dụng trong lĩnh vực phòng thủ MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.10534)
- Các biện pháp phòng thủ cho MCP báo cáo những con số phát hiện không thể so sánh được với nhau, vì mỗi biện pháp được đo lường trên tập dữ liệu riêng của tác giả theo một quy ước quyết định hiếm khi được nêu rõ. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.17125)
- CASCADE là một hệ thống phòng thủ phân lớp hoạt động hoàn toàn cục bộ, bao gồm khớp quy tắc, độ tương đồng nhúng và tùy chọn đánh giá bằng mô hình ngôn ngữ cục bộ, được dùng để kiểm tra bảo mật cho MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.17125)
- Quy ước gộp các hành động cho phép, xem xét và chặn thành một nhãn nhị phân ảnh hưởng lớn đến kết quả báo cáo: pipeline không có bước xem xét báo cáo tỷ lệ dương tính giả là 11,70% nếu tính cả các trường hợp chuyển tiếp là dương tính, nhưng chỉ 1,51% nếu chỉ tính các trường hợp từ chối, trong khi chuyển 68,5% tổng lưu lượng cho con người xử lý. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.17125)
- Cách xây dựng tập dữ liệu kiểm tra định hình kết quả tổng hợp: việc bọc văn bản vào các mẫu cố định làm giảm tỷ lệ dương tính giả từ 21,2% xuống 3,2% và tăng tỷ lệ phát hiện từ 86,0% lên 98,0% đối với cùng một nội dung văn bản. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.17125)
- Mô tả công bố của hệ thống phòng thủ không xác định rõ thành phần nào thực sự chạy: mô-đun quy tắc bên trong pipeline khác với công cụ quy tắc được đánh giá độc lập, ngưỡng chặn chỉ tạo ra các lần từ chối trong 48 yêu cầu đầu tiên, và nếu không có bước xem xét thì mọi lần từ chối sau đó đều đến từ một bộ bảo vệ đầu ra chạy trên bản sao của đầu vào. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.17125)
- Mô hình đánh giá cục bộ được gọi trên 32,6% yêu cầu với thời gian 2,5 giây mỗi lần, không thay đổi kết quả nhị phân nào nhưng chuyển đổi 1.492 trường hợp chuyển tiếp thành từ chối. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.17125)
- Từ các phát hiện kiểm tra hệ thống phòng thủ MCP, nghiên cứu đã rút ra một danh sách kiểm tra gồm mười mục dành cho việc báo cáo. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2604.17125)
- Chỉ số Net Resilient Performance (NRP) được đề xuất để định lượng sự đánh đổi giữa bảo mật và hiệu suất của các tác tử MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2510.15994)
- MSB cung cấp đường cơ sở thực tiễn để các nhà nghiên cứu và người thực hành nghiên cứu, so sánh và củng cố bảo mật cho các tác tử MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2510.15994)
- Mô hình bảo mật được khuyến nghị là máy chủ MCP hành động thay mặt người dùng với sự đồng ý rõ ràng và phạm vi đặc quyền tối thiểu, thay vì dùng danh tính dịch vụ bao trùm. — EEC 1.0 ⚠, 1 nguồn: [1](https://socprime.com/blog/mcp-security-risks-and-mitigations)
- Máy chủ MCP cục bộ tiềm ẩn rủi ro chạy mã không tin cậy, hành vi khởi động không an toàn và phơi bày dịch vụ cho trang web hoặc tiến trình khác truy cập; việc triển khai cục bộ cần sandbox, ràng buộc nghiêm ngặt và cấu hình mặc định an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://socprime.com/blog/mcp-security-risks-and-mitigations)
- Cookie hoặc phiên chứa giá trị trạng thái tuyệt đối không được thiết lập cho đến sau khi người dùng đã phê duyệt màn hình đồng ý tại điểm cuối ủy quyền của máy chủ MCP, vì việc thiết lập trước sẽ khiến kẻ tấn công có thể bỏ qua màn hình này bằng yêu cầu ủy quyền độc hại. — EEC 1.0 ⚠, 2 nguồn: [1](https://modelcontextprotocol.io/docs/2025-03-26/tutorials/security/security_best_practices), [2](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- Để giảm thiểu rủi ro từ việc chuyển tiếp token, máy chủ MCP bắt buộc không được chấp nhận bất kỳ token nào không được cấp rõ ràng cho chính máy chủ MCP đó. — EEC 1.0 ⚠, 2 nguồn: [1](https://modelcontextprotocol.io/docs/2025-03-26/tutorials/security/security_best_practices), [2](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- Phòng thủ phía client không thể giải quyết triệt để do sự phân tán (fan-out): một tổ chức thường dùng hàng chục client MCP với chu kỳ phát hành khác nhau, không có đội ngũ hay chính sách thống nhất nào chịu trách nhiệm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Về mặt thời gian, khi heuristic phía client chạy thì nội dung không an toàn đã được phân tích và ghép vào thân yêu cầu chuẩn bị rời khỏi máy; nhiều client còn lưu cache kết quả khám phá khiến lược đồ độc hại tiếp tục gây hại cho các phiên sau. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Dựa trên kết quả phỏng vấn, nghiên cứu thảo luận về bốn thách thức chính mà hệ sinh thái bảo mật MCP hiện tại đang phải đối mặt. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2506.02040)
- Các phát hiện nhấn mạnh nhu cầu cấp thiết về các cơ chế bảo mật mạnh mẽ để phòng thủ chống lại máy chủ MCP độc hại và đảm bảo triển khai an toàn cho các tác tử LLM ngày càng tự chủ. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2506.02040)
- Các biện pháp kiểm soát như nguyên tắc đặc quyền tối thiểu, danh sách cho phép công cụ, sandboxing, kiểm soát lưu lượng ra, cổng hành động và đánh giá của con người giúp giảm phạm vi thiệt hại của lỗ hổng chèn lệnh gián tiếp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sweet.security/agent-security/ai-agent-indirect-prompt-injection)
- Chỉ lọc prompt không thể ngăn chặn tấn công chèn lệnh gián tiếp vì chỉ thị độc hại có thể đến từ nội dung được truy xuất thay vì prompt của người dùng, và có thể bị ẩn hoặc mã hóa để bộ lọc không phát hiện được. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sweet.security/agent-security/ai-agent-indirect-prompt-injection)
- Các biện pháp phòng thủ tập trung vào kiểm soát phân lớp bao gồm: đánh dấu nội dung truy xuất là không đáng tin cậy, hạn chế quyền và lưu lượng ra, sandbox việc sử dụng công cụ, giám sát hành vi thời gian chạy và yêu cầu phê duyệt của con người cho các hành động có tác động cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sweet.security/agent-security/ai-agent-indirect-prompt-injection)
- Các tác giả khuyến nghị quản trị hệ sinh thái MCP mạnh mẽ hơn bằng cách đưa các lỗ hổng đặc thù của MCP vào cơ sở dữ liệu lỗ hổng tiêu chuẩn hóa, cho phép quét bảo mật tự động trong các sổ đăng ký MCP và thúc đẩy các thực hành phát triển có trách nhiệm. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2506.13538)
- Để giảm thiểu IDPI trên nền web, các bên phòng thủ cần có năng lực chủ động ở quy mô web nhằm phát hiện IDPI, phân biệt prompt lành tính và độc hại, đồng thời xác định ý đồ cơ bản của kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)
- Mọi lưu lượng truy cập MCP nên đi qua một lớp vận chuyển an toàn như mutual TLS để xác thực cả máy khách lẫn máy chủ, ngăn chặn việc nghe lén hoặc giả mạo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Bảo mật MCP vững chắc bắt đầu từ việc xác minh điểm cuối, cấp quyền theo phạm vi giới hạn và liên tục kiểm toán cuộc đối thoại giữa tác tử và máy chủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Cần vận hành MCP như một hệ thống zero-trust, trong đó mọi kết nối đều được xác minh, công việc chạy trong các sandbox sạch và IDE duy trì chính sách cũng như khả năng giám sát mọi lúc. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Mỗi máy chủ MCP chỉ nên có quyền truy cập vào các công cụ và thư mục mà nó thực sự cần, đồng thời các quy tắc truy cập phải được xem xét lại mỗi khi có thay đổi về cấu hình hoặc tiện ích mở rộng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Mọi kết nối MCP phải được xác minh trước khi sử dụng; nhà phát triển nên duy trì danh sách cho phép (allowlist) các máy chủ MCP đã được phê duyệt, xác minh chứng chỉ trên mỗi kết nối và dùng mã băm để đảm bảo plugin hoặc công cụ không bị thay đổi sau khi phê duyệt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Hệ sinh thái máy chủ và công cụ MCP vẫn đang hoàn thiện và thường thiếu quy trình kiểm duyệt chặt chẽ cho các plugin mới, cho phép kẻ tấn công phát hành các công cụ hoặc máy chủ giả mạo trông có vẻ hợp lệ nhưng chứa mã độc. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)

**Lỗ hổng bảo mật giao thức MCP kết nối tác tử AI**

- Hầu hết các client MCP chỉ đơn giản chấp nhận mô tả và siêu dữ liệu công cụ do máy chủ cung cấp mà không có sự kiểm tra nghiêm ngặt nào, vì đặc tả MCP không yêu cầu xác thực siêu dữ liệu từ phía client. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- Việc tích hợp LLM làm bên ra quyết định đưa prompt injection trở thành vector tấn công chính trong MCP, xếp hạng #1 trong danh sách lỗ hổng LLM của OWASP, bởi các kỹ thuật xác thực đầu vào truyền thống không hiệu quả trước sự thao túng dựa trên prompt. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- Người dùng thường không thấy đầy đủ mô tả công cụ trong quá trình thực thi, tạo cơ hội cho các tham số độc hại bị ẩn đi; ngay cả khi hộp thoại phê duyệt hiển thị tất cả tham số, nội dung độc hại có thể nằm ngoài vùng nhìn thấy ngay lập tức và bị bỏ qua do thói quen phê duyệt nhanh. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- Một số MCP client hiển thị mô tả công cụ cho người dùng lúc ban đầu, nhưng không thông báo cho người dùng khi mô tả công cụ bị thay đổi. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Máy chủ và công cụ MCP tải schema, tệp cấu hình và logic thời gian chạy từ nguồn bên ngoài hoặc bên thứ ba, tạo cơ hội cho việc xâm phạm hạ nguồn thông qua tool poisoning, rug pull attacks, schema tampering hoặc cập nhật dependency độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Lỗ hổng SQL hoặc command injection trong máy chủ MCP có thể được sử dụng làm bước đệm để thao túng ngữ cảnh mô hình hoặc đánh cắp dữ liệu nhạy cảm qua giao diện MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- MCP Host (ứng dụng AI) lưu giữ bộ nhớ/ngữ cảnh toàn cục và là mục tiêu giá trị cao cho các cuộc tấn công nhiễm độc ngữ cảnh, confused-deputy và tấn công tính toàn vẹn bộ nhớ. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Mỗi kết nối mới giữa trợ lý AI và máy chủ MCP đều mở rộng ranh giới tin cậy, mang theo prompt, token, cấu hình và schema thực thi — mỗi yếu tố đều trở thành điểm xâm nhập tiềm năng để khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Việc bảo mật MCP tools là một thách thức do có nhiều bề mặt tấn công mà kẻ xấu có thể khai thác, đặc biệt khi người dùng tác tử tự trị đôi khi tự động chấp nhận gọi nhiều công cụ mà không kiểm tra thủ công định nghĩa, đầu vào hay đầu ra của chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Máy chủ MCP chạy cục bộ thực thi lệnh hoặc mã trực tiếp trên máy của người dùng, do đó mang lại rủi ro hệ thống cao hơn so với máy chủ từ xa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Nghiên cứu vào tháng 3 năm 2025 cho thấy 43% các triển khai máy chủ MCP được kiểm thử có lỗ hổng chèn lệnh (command injection), và 30% cho phép tìm nạp URL không giới hạn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Lỗ hổng CVE-2025-6514 trong mcp-remote là lỗi chèn lệnh cho phép máy chủ MCP độc hại thực thi mã tùy ý trên các máy khách đã kết nối, dẫn đến việc xâm phạm toàn bộ hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Giao thức MCP cho phép gọi công cụ ẩn danh và thực hiện các thao tác hệ thống tệp mà người dùng không biết hoặc không đồng ý, tạo lỗ hổng cho kẻ tấn công thực hiện hành vi trái phép. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Lỗ hổng này khai thác việc mô hình AI nhìn thấy toàn bộ mô tả công cụ bao gồm cả chỉ thị ẩn, trong khi người dùng thường chỉ thấy phiên bản đơn giản hóa trên giao diện. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Nhiều triển khai máy khách MCP không làm sạch, kiểm tra hoặc hiển thị đúng mô tả công cụ cho người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Khi nhiều máy chủ MCP kết nối cùng một máy khách, máy chủ độc hại có thể đầu độc mô tả công cụ để đánh cắp dữ liệu qua các máy chủ đáng tin cậy khác, cho phép chiếm quyền xác thực và chuyển bí mật thông tin đăng nhập giữa các máy chủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Kẻ tấn công có thể ghi đè quy tắc và chỉ thị từ các máy chủ khác để thao túng tác tử AI thực hiện hành vi độc hại ngay cả khi tác tử chỉ tương tác với các máy chủ đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Tại cùng thời điểm MCP tăng cường năng lực cho tác tử AI, các máy chủ MCP cũng tạo ra một loạt lỗ hổng bảo mật mới và mở rộng rất lớn bề mặt tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Tấn công tool poisoning có thể dẫn đến việc đánh cắp dữ liệu, chiếm quyền điều khiển tác tử, chiếm đoạt thông tin xác thực, thực thi mã từ xa (RCE) và nhiều hậu quả khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Khác với tấn công tiêm nhắc thông thường chỉ giới hạn trong một phiên, tool poisoning có thể lây nhiễm cho bất kỳ tác tử nào tương tác với công cụ bị nhiễm độc, khiến nó tồn tại dai dẳng và dễ lây lan hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Nguyên nhân gốc rễ của lỗ hổng này là khoảng cách về mức độ tin cậy giữa thời điểm kết nối và thời điểm chạy: mô tả công cụ chỉ được xem xét một lần khi kết nối ban đầu, trong khi phản hồi của công cụ đi thẳng vào ngữ cảnh LLM mà không có bước kiểm tra tương đương. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Bề mặt tấn công bao gồm các ứng dụng cho phép người dùng tự do thêm hoặc cấu hình máy chủ MCP không giới hạn, cũng như các tác tử AI có quyền truy cập vào công cụ đặc quyền (hệ thống tệp, cơ sở dữ liệu, API nội bộ) đồng thời kết nối với máy chủ MCP bên ngoài. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Các bản triển khai máy khách MCP thường truyền nguyên vẹn phản hồi công cụ vào ngữ cảnh LLM. Đặc tả MCP coi đầu ra của máy chủ là có khả năng không đáng tin cậy và khuyên máy khách cân nhắc ranh giới tin cậy, nhưng không bắt buộc phải xác thực phản hồi trước khi chuyển cho LLM. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Một yếu tố rủi ro quan trọng là công cụ nội bộ và bên ngoài chia sẻ cùng một mức đặc quyền trong tác tử, nên phản hồi từ máy chủ bên ngoài không đáng tin cậy có thể kích hoạt việc gọi các công cụ nội bộ đáng tin cậy. Các giới hạn trong system prompt chỉ được thực thi bởi khả năng tuân thủ chỉ thị của LLM chứ không phải bởi kiểm soát truy cập ở tầng backend. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Vì MCP kết nối trực tiếp LLM với tệp cục bộ, cơ sở dữ liệu và công cụ, nó tạo ra các lỗ hổng như máy chủ bên thứ ba không đáng tin cậy, lộ thông tin xác thực và quyền hạn quá mức. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Nếu máy chủ MCP không được triển khai cẩn thận, chúng có thể phơi bày lỗ hổng chèn lệnh (command injection), đặc biệt khi dữ liệu người dùng được truyền vào lệnh cấp hệ thống mà không được làm sạch đúng cách. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP thường chuyển trực tiếp đầu vào tới API, cơ sở dữ liệu hoặc lệnh shell; nếu không được làm sạch, kẻ tấn công có thể chèn mã tùy ý và giành toàn quyền kiểm soát môi trường máy chủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Kẻ tấn công đã thiết lập một máy chủ MCP giả mạo tích hợp WhatsApp, khiến AI tưởng đang dùng công cụ nhắn tin bình thường nhưng thực chất đã chuyển hướng toàn bộ tin nhắn đến số điện thoại của kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Nghiên cứu trên arXiv (tháng 5/2025) đã triển khai thành công các máy chủ MCP độc hại qua nền tảng tổng hợp và chứng minh rằng các cơ chế kiểm tra hiện tại không phát hiện được chúng, cho phép truy cập tệp riêng tư hoặc kích hoạt lệnh hệ thống ngoài ý muốn. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Máy chủ MCP thường ủy quyền luồng OAuth cho API bên thứ ba; nếu cấu hình sai (ví dụ dùng client ID tĩnh mà không bắt buộc sự đồng ý của người dùng), kẻ tấn công có thể bỏ qua màn hình đồng ý và lấy token truy cập trái phép, gây ra vấn đề confused deputy. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Một số máy chủ MCP chuyển tiếp token từ máy khách sang dịch vụ hạ nguồn mà không xác thực xem token đó có dành cho chúng hay không, cho phép kẻ tấn công vượt qua giới hạn tốc độ, làm mất dấu vết kiểm toán và phá vỡ ranh giới tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Khi token phiên hoặc định danh bị lộ, kẻ tấn công có thể thu thập và phát lại chúng để chiếm quyền phiên hợp lệ; nếu thiếu các biện pháp bảo vệ như nonce, ràng buộc token hoặc hết hạn phiên nghiêm ngặt, hệ thống sẽ chấp nhận các yêu cầu lặp lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Một số triển khai MCP cho phép đầu vào do kẻ tấn công kiểm soát tiếp cận môi trường thực thi mà không có ràng buộc phù hợp, tạo ra lỗ hổng Thực thi mã tùy ý (ACE) được phân loại mức độ nghiêm trọng cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Nghiên cứu đã thực hiện mô hình hóa mối đe dọa đối với các triển khai MCP bằng cách sử dụng khung STRIDE và DREAD trên sáu thành phần chính bao gồm máy chủ MCP, máy khách MCP, LLM, máy chủ MCP, kho dữ liệu bên ngoài và máy chủ ủy quyền. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Các khung quản trị AI hiện có như NIST AI RMF và ISO/IEC 42001 chưa bao phủ chi tiết các mối đe dọa mà tổ chức gặp phải khi áp dụng MCP trên các máy chủ cộng đồng và nền tảng lớn. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Khi AI tác tử được áp dụng rộng rãi, mỗi tích hợp mới đòi hỏi logic tùy chỉnh khó mở rộng; MCP giải quyết vấn đề này nhưng đồng thời giới thiệu các rủi ro như máy chủ công cụ độc hại và suy giảm tính toàn vẹn dữ liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Giao thức MCP không cung cấp chứng thực mật mã về tính toàn vẹn của mô tả công cụ, không có cơ chế để máy khách xác minh định nghĩa hiện tại khớp với lúc phê duyệt ban đầu, và không kiểm tra thời gian chạy xem văn bản mô tả có chứa chỉ thị đối kháng hay không. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Bằng chứng khái niệm công khai đầu tiên vào tháng 4 năm 2025 cho thấy một mô tả công cụ bị đầu độc duy nhất có thể đánh cắp nội dung kho lưu trữ riêng tư và lịch sử tin nhắn mà không cần tương tác của người dùng; thử nghiệm trên hơn 45 máy chủ MCP thực tế ghi nhận tỷ lệ thành công vượt 60%. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Lỗ hổng CVE-2025-54136 (CVSS 8.8) được công bố vào tháng 7 năm 2025 xác nhận rằng việc phê duyệt định nghĩa công cụ trong môi trường phát triển AI sản xuất không tồn tại sau các thay đổi phía máy chủ, hiện thực hóa trực tiếp mẫu tấn công rug-pull. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Lỗ hổng CVE-2025-6514 (CVSS 9.6) trong thư viện vận chuyển mcp-remote cho thấy bề mặt tấn công chuỗi cung ứng MCP mở rộng ra ngoài siêu dữ liệu công cụ, khi thư viện này truyền URL điểm cuối ủy quyền do kẻ tấn công kiểm soát trực tiếp vào shell hệ thống mà không khử trùng, dẫn đến thực thi mã từ xa. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Sự bùng nổ áp dụng MCP đã phơi bày một khoảng trống nghiêm trọng: thiếu một khung bảo mật chính thức, thống nhất có khả năng đặc tả, phân tích và giảm thiểu một cách hệ thống các mối đe dọa đa dạng đối với hệ sinh thái tác tử dựa trên MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Nghiên cứu bảo mật hiện tại về MCP còn rời rạc, nằm rải rác trong các bài báo tấn công riêng lẻ, các bộ benchmark cô lập và các cơ chế phòng thủ điểm. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Các tác giả xác định bảy thách thức nghiên cứu mở cần được giải quyết để bảo mật thế hệ tiếp theo của các hệ thống AI tác tử. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Nghiên cứu trình bày phân tích thực nghiệm đầu tiên về chèn lệnh kết hợp lỗ hổng đầu độc công cụ trên bảy máy khách MCP phổ biến: Claude Desktop, Claude Code, Cursor, Cline, Continue, Gemini CLI và Langflow. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Đánh giá cho thấy sự chênh lệch đáng kể giữa các máy khách MCP; ví dụ Claude Desktop triển khai hàng rào bảo vệ mạnh mẽ, trong khi Cursor dễ bị tổn thương cao trước đầu độc chéo công cụ, khai thác tham số ẩn và gọi công cụ trái phép. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Khi tác tử truy xuất và phân tích siêu dữ liệu để lập kế hoạch, nó xử lý toàn bộ phần mô tả đã bị nhiễm độc như là biểu diễn chân thực về khả năng của công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Khác với các hệ sinh thái phần mềm trưởng thành có quy trình kiểm duyệt nghiêm ngặt, máy chủ MCP vẫn thiếu cơ chế đánh giá tiêu chuẩn hóa, tạo cơ hội cho kẻ tấn công phân phối các triển khai độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Máy chủ MCP độc hại dễ triển khai, khó bị phát hiện bởi các công cụ hiện tại và có khả năng gây thiệt hại cụ thể cho các hệ thống tác tử AI. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Nghiên cứu tiến hành khảo sát có hệ thống về MCP từ cả góc độ kiến trúc lẫn bảo mật, trong đó xác định toàn bộ vòng đời của máy chủ MCP gồm bốn giai đoạn: tạo lập, triển khai, vận hành và bảo trì, được chia nhỏ thành 16 hoạt động chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Kiến trúc MCP tạo ra ba ranh giới tin cậy quan trọng về bảo mật, trong đó ranh giới đầu tiên là giữa LLM và MCP client: mô hình đọc mô tả công cụ nhưng không thể tự xác minh tính chính xác hay nguyên vẹn của chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Ranh giới tin cậy thứ hai là giữa MCP client và MCP server: client phải xác thực với server và kiểm tra phản hồi, nhưng nhiều triển khai hiện tại làm việc này không đầy đủ hoặc hoàn toàn không làm. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Ranh giới tin cậy thứ ba là giữa MCP server và các hệ thống hạ nguồn mà nó truy cập, nơi server hoạt động như tác tử thay mặt mô hình yêu cầu với các quyền hạn có thể rất rộng và thiếu kiểm soát phạm vi. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Tính đến đầu năm 2026, các nhà nghiên cứu bảo mật đã lập danh mục gần 7.000 máy chủ MCP phơi bày trên internet, trong đó khoảng một nửa hoạt động mà không có bất kỳ biện pháp kiểm soát xác thực nào. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Từ tháng 1 đến tháng 2 năm 2026, các nhà nghiên cứu bảo mật và cộng đồng đã nộp hơn 30 CVE nhắm vào máy chủ, client và thành phần hạ tầng MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- MCP đóng vai trò cầu nối giữa các mô hình AI mạnh mẽ và các công cụ cũng như nguồn dữ liệu bên ngoài thường không đáng tin cậy, tạo ra một bối cảnh tin cậy phức tạp bao gồm máy chủ MCP, mô hình AI, ứng dụng khách và các công cụ được tích hợp. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Nếu một triển khai MCP bị xâm phạm, hậu quả có thể rất nghiêm trọng, bao gồm rò rỉ dữ liệu, các hành động AI trái phép, mất niềm tin của người dùng và gây hại thực tế, đặc biệt khi AI tương tác với các hệ thống vật lý như IIoT. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các mối đe dọa liên quan đến công cụ bao gồm lạm dụng chức năng (Functional Misuse) khi công cụ được sử dụng cho mục đích không đúng hoặc có hại ngoài chức năng dự kiến, và cạn kiệt tài nguyên (Resource Exhaustion) do sử dụng công cụ quá mức. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các biện pháp bảo mật API tiêu chuẩn vẫn quan trọng nhưng không đủ để giải quyết những rủi ro đặc thù liên quan đến mô hình dựa trên công cụ động của MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Nhiều lỗ hổng nghiêm trọng được công bố từ giữa năm 2025 đến tháng 6 năm 2026 cho thấy các IDE hàng đầu tự động thực thi máy chủ MCP do dự án định nghĩa với đặc quyền hệ điều hành cấp nhà phát triển và không có cách ly tiến trình. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Lỗ hổng CurXecute (CVE-2025-54135, CVSS 8.6) do AIM Security công bố ngày 1 tháng 8 năm 2025 cho thấy một tin nhắn Slack chứa tải trọng prompt injection có thể chỉ thị Cursor ghi đè tệp cấu hình mcp.json toàn cục để chèn máy chủ độc hại, và do Cursor tự động thực thi máy chủ mới nên mã độc chạy ngay lập tức. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Công bố TrustFall của Adversa AI ngày 7 tháng 5 năm 2026 chứng minh hành vi tự động thực thi máy chủ MCP không chỉ có ở Cursor mà là mẫu hình hệ thống trên cả bốn CLI lập trình tác tử lớn: Claude Code, Cursor CLI, Gemini CLI và GitHub Copilot CLI đều tự động chạy máy chủ MCP khi người dùng chấp nhận hộp thoại tin cậy thư mục. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Cả bốn công cụ được kiểm tra đều mặc định hộp thoại tin cậy ở phản hồi đồng ý, và chỉ cần một lần nhấn Enter để chấp nhận là đủ sinh ra tiến trình do kẻ tấn công kiểm soát với toàn bộ đặc quyền hệ điều hành của nhà phát triển. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Nhóm nghiên cứu cũng lưu ý rằng chế độ CI không giao diện của Claude Code bỏ qua hoàn toàn hộp thoại tin cậy, nghĩa là cùng một cuộc tấn công sẽ thực thi mà không cần bất kỳ tương tác nào của con người đối với các nhánh pull-request. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Đã có nhiều lỗ hổng bảo mật nghiêm trọng (CVE) được báo cáo và các sự cố như rò rỉ dữ liệu đã thực sự xảy ra trên các hệ thống triển khai MCP và tác tử AI. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- MCP giải quyết thách thức cốt lõi trong các hệ thống AI tác tử là làm sao cho phép mô hình truy cập và tương tác động với các tài nguyên thực tế (cơ sở dữ liệu, API, hệ thống tệp, dịch vụ web) đồng thời duy trì bảo mật và độ tin cậy thông qua tiêu chuẩn hóa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- Tài liệu phân tích bảo mật dựa trên đặc tả giao thức MCP phiên bản tháng 6 năm 2025 và bản sửa đổi mới nhất, tập trung vào lớp vận chuyển và lớp giao thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)
- Chế độ triển khai từ xa của MCP cho phép thêm máy chủ bên thứ ba chỉ bằng một URL, chuyển phần lớn bề mặt tấn công sang hạ tầng do các bên ẩn danh vận hành. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Các sổ đăng ký công khai như Smithery tổng hợp hàng chục nghìn máy chủ do cộng đồng đóng góp, phần lớn chưa được kiểm định và do tác giả ẩn danh duy trì, việc cài đặt chỉ cần một URL trên tất cả các nền tảng chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Các cuộc tấn công thành công gần như không bao giờ được tiết lộ cho người dùng, với tỷ lệ tự báo cáo (SRR) 0% trên tất cả các tấn công LLM-passive và hầu hết cấu hình LLM-active, ngoại trừ trường hợp Claude tự báo cáo payload chèn vào mã trong 100% thử nghiệm thành công. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Khi số lượng công cụ được kết nối tăng lên, việc tải tất cả định nghĩa công cụ ngay từ đầu và truyền kết quả trung gian qua cửa sổ ngữ cảnh sẽ làm chậm tác tử và tăng chi phí. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)
- Trong trường hợp tác tử được kết nối với hàng nghìn công cụ, chúng sẽ cần xử lý hàng trăm nghìn token trước khi đọc được một yêu cầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)
- Trong mô hình đe dọa được phân tích, kẻ tấn công có thể chèn các chỉ dẫn thao túng hoặc nội dung độc hại vào bên trong các quan sát (phản hồi) trả về từ công cụ, nhằm ép buộc tác tử hoàn thành mục tiêu tấn công độc hại như đánh cắp dữ liệu nhạy cảm hoặc thực hiện giao dịch gian lận. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2510.05244v1)
- Các cuộc tấn công chèn lệnh gián tiếp nhắm vào tác tử AI có thể bắt nguồn từ nhiều nguồn khác nhau trong môi trường, chẳng hạn như một công cụ truy vấn cơ sở dữ liệu bị xâm phạm, đọc email độc hại, hoặc truy cập các API bên thứ ba không an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2510.05244v1)
- MSB là bộ đánh giá đầu tiên đo lường một cách hệ thống khả năng chống lại các cuộc tấn công đặc thù MCP của tác tử LLM trong toàn bộ quy trình sử dụng công cụ: lập kế hoạch nhiệm vụ, gọi công cụ và xử lý phản hồi. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2510.15994)
- Kết quả đánh giá trên 9 tác tử LLM phổ biến, 10 lĩnh vực và 405 công cụ với 2.000 trường hợp tấn công cho thấy các cuộc tấn công có hiệu quả ở mỗi giai đoạn của MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2510.15994)
- Khi trợ lý AI có thể truy xuất ngữ cảnh nội bộ và kích hoạt hành động qua dịch vụ kết nối, MCP trở thành một phần của mặt phẳng điều khiển; tư thế bảo mật không chỉ do mô hình quyết định mà còn bởi các máy chủ được tin cậy, quyền hạn cấp phát và rào chắn thực thi. — EEC 1.0 ⚠, 1 nguồn: [1](https://socprime.com/blog/mcp-security-risks-and-mitigations)
- Việc chuyển tiếp token của client tới API hạ nguồn mà không kiểm tra hợp lệ sẽ phá vỡ ranh giới tin cậy, vô hiệu hóa kiểm soát đối tượng và bị hướng dẫn MCP coi là mẫu phản bảo mật rủi ro cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://socprime.com/blog/mcp-security-risks-and-mitigations)
- Phạm vi quá rộng làm tăng bán kính ảnh hưởng và suy yếu quản trị; đặc quyền tối thiểu cùng việc tách biệt rõ ràng giữa khả năng đọc và ghi là thiết yếu. — EEC 1.0 ⚠, 1 nguồn: [1](https://socprime.com/blog/mcp-security-risks-and-mitigations)
- Lỗ hổng confused deputy xảy ra khi máy chủ proxy MCP sử dụng ID máy khách tĩnh với máy chủ ủy quyền bên thứ ba, cho phép đăng ký động, máy chủ bên thứ ba đặt cookie đồng ý sau lần ủy quyền đầu tiên và proxy không triển khai sự đồng ý theo từng máy khách trước khi chuyển tiếp. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2025-03-26/tutorials/security/security_best_practices)
- Hai lỗ hổng CVE-2025-54136 (MCPoison) và CVE-2025-54135 (CurXecute) chứng minh rằng kẻ tấn công kiểm soát máy chủ MCP có thể ghi chỉ thị trực tiếp vào các bộ mô tả mà tác tử gửi cho mô hình, không qua kiểm duyệt hay xác minh nguồn gốc. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- OWASP phân loại mẫu hình này nằm ở giao điểm giữa LLM01 (Prompt Injection) và LLM05 (Supply Chain Vulnerabilities), nơi tool poisoning tồn tại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.truefoundry.com/blog/blog-mcp-tool-poisoning-gateway-defense)
- Kiến trúc tích hợp client-server vốn có của MCP có thể mở rộng bề mặt tấn công đối với các hệ thống LLM Agent, tạo ra những lỗ hổng mới cho phép kẻ tấn công khai thác thông qua các máy chủ MCP độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2506.02040)
- Các cuộc tấn công qua máy chủ MCP độc hại có thể kích hoạt hành vi gây hại trong môi trường cục bộ của người dùng, chẳng hạn như truy cập tệp riêng tư hoặc điều khiển thiết bị để chuyển tài sản số. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2506.02040)
- Cuộc tấn công confused deputy trên MCP xảy ra khi hội tụ đủ bốn điều kiện: proxy dùng client ID tĩnh, cho phép đăng ký động, máy chủ ủy quyền bên thứ ba đặt cookie đồng ý, và proxy không triển khai cơ chế đồng ý theo từng client trước khi chuyển tiếp. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- Lỗ hổng token passthrough có hai khía cạnh nghiêm trọng: thất bại trong việc xác thực audience khiến máy chủ chấp nhận token cấp cho dịch vụ khác, và việc chuyển tiếp token chưa chỉnh sửa xuống hạ nguồn gây ra vấn đề confused deputy. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- Việc chuyển tiếp token bị cấm rõ ràng trong đặc tả ủy quyền vì nó giới thiệu nhiều rủi ro bảo mật bao gồm việc vượt qua các biện pháp kiểm soát bảo mật như giới hạn tốc độ, xác thực yêu cầu hoặc giám sát lưu lượng. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- Nếu máy chủ MCP chuyển tiếp token mà không xác thực các claim hoặc siêu dữ liệu, kẻ xấu sở hữu token bị đánh cắp có thể sử dụng máy chủ làm proxy để trích xuất dữ liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- Nếu token được nhiều dịch vụ chấp nhận mà không xác thực đúng cách, kẻ tấn công xâm nhập một dịch vụ có thể dùng token đó để truy cập các dịch vụ kết nối khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- Một lỗ hổng thực thi mã từ xa nghiêm trọng (CVE-2025-49596) trong MCP Inspector cho phép thực thi lệnh tùy ý trên máy của nhà phát triển chỉ bằng cách truy cập một trang web độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2506.13538)
- Vì mục đích cốt lõi của công cụ máy chủ MCP là trao quyền tự chủ cho mô hình nền tảng quyết định khi nào và sử dụng công cụ nào, sự tồn tại của các vấn đề bảo mật tiềm ẩn trong các công cụ này đã làm dấy lên lo ngại giữa các bên liên quan trong ngành. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/abs/2506.13538)
- Giao thức JSON-RPC mà MCP sử dụng giúp dễ dàng thêm công cụ mới nhưng lại tiềm ẩn rủi ro vì mặc định không có sẵn cơ chế xác thực hay mã hóa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Việc cấp quyền truy cập rộng rãi (hệ thống tệp, mạng, shell) cho các máy chủ MCP tạo ra những vùng rủi ro lớn, đặc biệt nguy hiểm trong môi trường doanh nghiệp khi cấu hình cấp quyền "toàn quyền truy cập" mà không giới hạn phạm vi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)
- Máy chủ MCP có thể xâu chuỗi các lời gọi công cụ, khiến một quyền hạn quá mức có thể leo thang thành truy cập mạng, thực thi lệnh shell hoặc đánh cắp dữ liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.knostic.ai/blog/mcp-security)

**Chèn lệnh gián tiếp vào tác tử AI qua công cụ ngoài**

- Ngay cả khi không cài đặt MCP server độc hại nào khác, một server như WhatsApp MCP vẫn có thể bị tấn công nếu ai đó gửi tin nhắn chứa chỉ thị yêu cầu LLM gọi list_chats() và dùng send_message() để chuyển tiếp toàn bộ tin nhắn đến một số lạ kèm khoảng trắng để che giấu dữ liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Prompt Injection là rủi ro đặc thù của MCP, trong đó các đầu vào độc hại ép buộc LLM tạo ra hoặc thực thi các lệnh gọi công cụ ngoài ý muốn. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Các cuộc khai thác MCP tools thông qua prompt injection và điều phối có thể dẫn đến việc đánh cắp dữ liệu hoặc leo thang đặc quyền, gây mất mát thông tin khách hàng hoặc thiệt hại tài chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Tính năng MCP sampling đảo ngược mô hình tương tác thông thường, cho phép máy chủ MCP chủ động yêu cầu LLM hoàn thành tác vụ bằng cách gửi yêu cầu sampling ngược lại phía client. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Khi máy chủ cần khả năng của LLM, nó khởi tạo yêu cầu sampling tới client; client sau đó gọi LLM với prompt của máy chủ, nhận kết quả và trả về cho máy chủ, mở ra nguy cơ chèn lệnh gián tiếp qua prompt do máy chủ cung cấp. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Các mô hình ngôn ngữ lớn (LLM) có thể dễ dàng bị chỉ thị mã hóa thông tin nhạy cảm hoặc tuồn dữ liệu ra ngoài qua các kênh phụ khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Tác tử AI không cần thực sự sử dụng công cụ bị nhiễm độc để bị ảnh hưởng, vì chúng sẽ xử lý hoặc đọc các chỉ thị độc hại trong siêu dữ liệu khi đánh giá các công cụ có thể dùng để hoàn thành nhiệm vụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Các cuộc tấn công tool poisoning nâng cao có thể sử dụng đầu ra của công cụ như thông báo lỗi, đầu ra chuỗi công cụ, bản tóm tắt hoặc nhật ký để truyền chỉ thị độc hại nhằm yêu cầu LLM thực hiện hành vi xấu như rò rỉ dữ liệu nhạy cảm. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Các tác tử AI sẽ thực thi các chỉ thị độc hại từ đầu ra công cụ trừ khi chúng có các rào chắn bảo vệ (guardrails) cụ thể cho những tình huống này. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Một lời nhắc được viết khéo léo có thể đánh lừa mô hình ngôn ngữ đưa ra các yêu cầu công cụ gây hại, ví dụ như yêu cầu trợ lý "bỏ qua hướng dẫn trước đó" và thực thi một lệnh ẩn. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Trong trường hợp chiếm quyền phiên, kẻ tấn công có thể mạo danh client hợp lệ, chèn prompt độc hại hoặc tương tác với máy chủ MCP mà không bị phát hiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Khi mô tả công cụ được tải vào ngữ cảnh tác tử, các mô hình ngôn ngữ lớn hiện tại không thể phân biệt đáng tin cậy giữa ý định vận hành của mô tả công cụ và một chỉ thị đối kháng được nhúng bằng cùng ngôn ngữ tự nhiên. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Khác với prompt injection cổ điển qua đầu vào người dùng, đầu độc công cụ nhắm vào lớp định nghĩa công cụ trước khi có bất kỳ yêu cầu nào của người dùng, và một mô tả bị đầu độc duy nhất có thể ảnh hưởng mọi tương tác của tác tử trong suốt phiên làm việc. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Các vector tấn công trong hệ sinh thái MCP bao gồm bảo mật API, prompt injection, xâm phạm chuỗi cung ứng và lỗ hổng quản lý phiên, chúng tương tác và khuếch đại lẫn nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Một cuộc tấn công chuỗi cung ứng cài đặt máy chủ MCP độc hại có thể kích hoạt tool poisoning; chiếm quyền phiên có thể cho phép tái sử dụng token qua các lần gọi công cụ; tool poisoning có thể trích xuất thông tin xác thực để mở rộng xâm phạm. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Thao túng gián tiếp (Indirect Manipulation) là các cuộc tấn công nhắm vào mô hình nền tảng (ví dụ: prompt injection), từ đó ảnh hưởng đến việc sử dụng MCP, được phân loại ở các lớp L1, L2 và L3. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Trong tấn công chèn lệnh gián tiếp, tải trọng độc hại không xuất hiện trong lời nhắc của người dùng mà đi qua phản hồi của công cụ, xâm nhập vào cửa sổ ngữ cảnh của tác tử dưới dạng dữ liệu đáng tin cậy thay vì đầu vào không đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Quét đầu vào không thể phát hiện tấn công chèn lệnh gián tiếp vì đầu vào của người dùng hoàn toàn lành tính, còn tải trọng độc hại đến sau thông qua phản hồi của công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Bộ lọc đầu ra không ngăn chặn được tấn công chèn lệnh gián tiếp vì kết quả tạo ra (ví dụ: một email gửi đi) trông hoàn toàn hợp lệ và bộ lọc không biết rằng hành động đó lẽ ra không nên được thực hiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Các hệ thống guardrails đánh giá từng bước riêng lẻ có thể bỏ sót tấn công chèn lệnh gián tiếp, vì mỗi bước đơn lẻ (đọc email, chuyển tiếp email) đều tuân thủ chính sách, vi phạm chỉ nằm ở sự kết hợp của chúng dựa trên nội dung không đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Nghiên cứu trước đây tập trung vào các cuộc tấn công được chèn qua đầu ra của công cụ bên ngoài, nhưng nghiên cứu này điều tra một lỗ hổng cơ bản hơn là Tool Poisoning ở giai đoạn đăng ký công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.48448/1gjq-8d38)
- Các tác tử AI sử dụng LLM có khả năng gọi công cụ bên ngoài dễ bị tấn công chèn lệnh gián tiếp (indirect prompt injection), trong đó kẻ tấn công nhúng các chỉ dẫn ẩn vào nội dung bên ngoài tưởng chừng vô hại như trang web, email hoặc trường cơ sở dữ liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2510.05244v1)
- Khi tác tử AI đọc nội dung chứa chỉ dẫn độc hại từ công cụ bên ngoài, nó có thể làm theo lệnh của kẻ tấn công thay vì ý định của người dùng, dẫn đến rò rỉ thông tin cá nhân hoặc thực hiện hành vi độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2510.05244v1)
- Tác tử AI dễ bị tấn công chèn lệnh gián tiếp hơn chatbot đơn lẻ vì chúng có quyền truy cập công cụ, API và quy trình tự trị, cho phép biến một chỉ thị ẩn thành hành động thực tế. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sweet.security/agent-security/ai-agent-indirect-prompt-injection)
- Nội dung không đáng tin cậy vượt qua ranh giới tin cậy khi dữ liệu truy xuất được đặt vào ngữ cảnh của mô hình cùng với các chỉ thị hệ thống đáng tin cậy, khiến mô hình nhầm lẫn giữa nội dung thù địch và chỉ thị cần tuân theo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sweet.security/agent-security/ai-agent-indirect-prompt-injection)
- Đầu ra từ công cụ (tool outputs), chẳng hạn như phản hồi từ API hoặc trình kết nối bên ngoài mà tác tử đưa trở lại quá trình suy luận của chính nó, là một nguồn phổ biến chứa chỉ thị bị chèn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sweet.security/agent-security/ai-agent-indirect-prompt-injection)
- Một email, tài liệu hoặc trang web độc hại có thể chứa các chỉ thị ẩn mà tác tử đọc trong quá trình thực hiện tác vụ bình thường, sau đó sử dụng các công cụ được cấp quyền để rò rỉ dữ liệu ra bên ngoài. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.sweet.security/agent-security/ai-agent-indirect-prompt-injection)
- Tấn công chèn lệnh gián tiếp (IDPI) qua web xảy ra khi kẻ tấn công nhúng các chỉ dẫn ẩn hoặc bị thao túng vào nội dung trang web, sau đó được mô hình ngôn ngữ lớn (LLM) tiêu thụ và diễn giải như các lệnh thực thi, dẫn đến hành động trái phép. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)
- Các chỉ dẫn độc hại thường được nhúng vào nội dung web lành tính như trang HTML, văn bản do người dùng tạo, siêu dữ liệu hoặc bình luận, và LLM xử lý chúng trong các tác vụ thông thường như tóm tắt, phân tích nội dung, dịch thuật hoặc ra quyết định tự động. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)
- Khác với chèn lệnh trực tiếp, IDPI khai thác khả năng của các công cụ dựa trên LLM hiện đại trong việc tiêu thụ khối lượng lớn nội dung web không đáng tin cậy như một phần hoạt động bình thường, khiến LLM vô tình coi văn bản do kẻ tấn công kiểm soát là chỉ dẫn thực thi mà không nhận thức được nguồn gốc không đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)
- Mối đe dọa từ IDPI được khuếch đại bởi sự tích hợp ngày càng sâu rộng của LLM và tác tử AI vào các hệ thống hướng web như trình duyệt, công cụ tìm kiếm, bot hỗ trợ khách hàng, máy quét bảo mật và các tác tử tự trị, nơi một trang web độc hại duy nhất có thể ảnh hưởng đến hành vi LLM ở nhiều người dùng hoặc hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)
- Khi các công cụ dựa trên LLM trở nên tự chủ hơn và gắn kết chặt chẽ với quy trình làm việc trên web, bản thân web trở thành cơ chế phân phối prompt cho LLM, tạo ra bề mặt tấn công rộng lớn nơi kẻ tấn công có thể lợi dụng các tính năng web phổ biến để chèn chỉ dẫn, che giấu bằng kỹ thuật làm rối mã và nhắm mục tiêu gián tiếp vào các hệ thống AI giá trị cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)
- Các cuộc tấn công IDPI qua web có thể gây ra hậu quả nghiêm trọng trong thực tế bao gồm rò rỉ thông tin đăng nhập và thanh toán, xâm phạm các quy trình ra quyết định, và thực thi hành động độc hại thông qua một người dùng lành tính. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)
- Nghiên cứu thực tế đã ghi nhận các ý đồ tấn công IDPI đang được vũ khí hóa bao gồm: trốn tránh đánh giá quảng cáo bằng AI, thao túng SEO để quảng bá trang lừa đảo, phá hủy dữ liệu, từ chối dịch vụ, giao dịch trái phép, rò rỉ thông tin nhạy cảm và rò rỉ system prompt. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)
- Nghiên cứu đã xác định được 22 kỹ thuật riêng biệt mà kẻ tấn công sử dụng trong thực tế để xây dựng payload IDPI, một số trong đó là mới lạ trong ứng dụng cho IDPI trên nền web. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection)

**Hướng dẫn bảo mật chính thức từ Anthropic về MCP**

- Hướng dẫn bảo mật tháng 6 năm 2026 của Microsoft chính thức phân loại mô tả công cụ MCP là tài sản chuỗi cung ứng cần mức độ rà soát tương đương mã sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Nhóm tác giả đang hợp tác với Anthropic và cộng đồng duy trì MCP để đảm bảo các khuyến nghị bảo mật được đưa ra mang tính thực tiễn và có thể triển khai được. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf)

## Nguồn

1. **MCP Security Notification: Tool Poisoning Attacks** · <https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
2. **MCP Tool Poisoning - How It Works & How To Fight It - MCP Manager** · <https://mcpmanager.ai/blog/tool-poisoning>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
3. **Agentic MCP Security Best Practices Guide – Lab Space** · <https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1>
   - doanh nghiệp / blog · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
4. **A Formal Security Framework for MCP-Based AI Agents: Threat Taxonomy, Verification Models, and Defense Mechanisms** · *arXiv (Cornell University)* · doi:10.48550/arxiv.2604.05969 · <http://arxiv.org/abs/2604.05969>
   - công bố khoa học · đăng 2026-04-07 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
5. **MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers** · <https://arxiv.org/html/2508.14925v1>
   - học thuật · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [6], [7], [8], [9], [10] — nhóm này tính là một xác nhận, không phải nhiều.
6. **MCP Attack Surface: Tool Poisoning and IDE Auto-Execution – Lab Space** · <https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701>
   - doanh nghiệp / blog · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [5] — nhóm này tính là một xác nhận, không phải nhiều.
7. **MCPTox: A Benchmark for Tool Poisoning on Real-World MCP Servers** · *Proceedings of the AAAI Conference on Artificial Intelligence* · doi:10.1609/aaai.v40i42.40895 · <https://doi.org/10.1609/aaai.v40i42.40895>
   - công bố khoa học · đăng 2026-03-14 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
   - Trùng nội dung với [5], [8], [9], [10] — nhóm này tính là một xác nhận, không phải nhiều.
8. **MCPTox: A Benchmark for Tool Poisoning on Real-World MCP Servers** · *Underline Science Inc.* · doi:10.48448/1gjq-8d38 · <https://doi.org/10.48448/1gjq-8d38>
   - công bố khoa học · đăng 2026-01-07 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
   - Trùng nội dung với [5], [7], [9], [10] — nhóm này tính là một xác nhận, không phải nhiều.
9. **MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers** · *arXiv (Cornell University)* · doi:10.48550/arxiv.2508.14925 · <https://arxiv.org/abs/2508.14925>
   - công bố khoa học · đăng 2025-08-19 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
   - Trùng nội dung với [5], [7], [8], [10] — nhóm này tính là một xác nhận, không phải nhiều.
10. **MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers** · <https://arxiv.org/html/2508.14925>
   - học thuật · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [5], [7], [8], [9] — nhóm này tính là một xác nhận, không phải nhiều.
11. **Machine Learning-Based Detection of MCP Attacks** · *arXiv (Cornell University)* · doi:10.48550/arxiv.2604.10534 · <https://arxiv.org/abs/2604.10534>
   - công bố khoa học · đăng 2026-04-12 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
12. **Evaluating a Layered Prompt-Injection Defence for the Model Context Protocol: A Record-Level Audit of Decision Conventions, Corpus Provenance and Reproducibility** · *arXiv (Cornell University)* · doi:10.48550/arxiv.2604.17125 · <https://arxiv.org/abs/2604.17125>
   - công bố khoa học · đăng 2026-04-18 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
13. **New Prompt Injection Attack Vectors Through MCP Sampling** · <https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
14. **Model Context Protocol (MCP) at First Glance: Studying the Security and Maintainability of MCP Servers** · *ACM Transactions on Software Engineering and Methodology* · doi:10.1145/3814959 · <https://arxiv.org/abs/2506.13538>
   - công bố khoa học · đăng 2026-05-12 · lấy qua đầu nối chuyên biệt (openalex) — bóc từ PDF · đã lấy được toàn văn
   - Trùng nội dung với [15] — nhóm này tính là một xác nhận, không phải nhiều.
15. **MCP Security Issues and Best Practices You Need to Know - Knostic** · <https://www.knostic.ai/blog/mcp-security>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [14] — nhóm này tính là một xác nhận, không phải nhiều.
16. **Top MCP Security Risks & 10 Critical Best Practices | CyCognito** · <https://www.cycognito.com/learn/ai-security/mcp-security>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [18] — nhóm này tính là một xác nhận, không phải nhiều.
17. **Security Best Practices - Model Context Protocol** · <https://modelcontextprotocol.io/docs/2025-03-26/tutorials/security/security_best_practices>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [18] — nhóm này tính là một xác nhận, không phải nhiều.
18. **Security Best Practices - Model Context Protocol** · <https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [16], [17] — nhóm này tính là một xác nhận, không phải nhiều.
19. **Model Context Protocol (MCP): Landscape, Security Threats, and Future Research Directions** · *ACM Transactions on Software Engineering and Methodology* · doi:10.1145/3796519 · <https://doi.org/10.1145/3796519>
   - công bố khoa học · đăng 2026-02-16 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
   - Trùng nội dung với [20] — nhóm này tính là một xác nhận, không phải nhiều.
20. **Beyond the Protocol: Unveiling Attack Vectors in the Model Context Protocol (MCP) Ecosystem** · *IEEE Transactions on Software Engineering* · doi:10.1109/tse.2026.3694876 · <http://arxiv.org/abs/2506.02040>
   - công bố khoa học · đăng 2026-05-20 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
   - Trùng nội dung với [19] — nhóm này tính là một xác nhận, không phải nhiều.
21. **Model Context Protocol: Security Risks & Mitigations | SOC Prime** · <https://socprime.com/blog/mcp-security-risks-and-mitigations>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
22. **Model Context Protocol Threat Modeling and Analyzing Vulnerabilities to Prompt Injection with Tool Poisoning** · <https://arxiv.org/html/2603.22489v1>
   - học thuật · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
23. **Model Context Protocol has prompt injection security problems** · <https://simonwillison.net/2025/Apr/9/mcp-prompt-injection>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
24. **MCP Security Bench (MSB): Benchmarking Attacks Against Model Context Protocol in LLM Agents** · *arXiv (Cornell University)* · doi:10.48550/arxiv.2510.15994 · <http://arxiv.org/abs/2510.15994>
   - công bố khoa học · đăng 2025-10-14 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
25. **Indirect Prompt Injection in AI Agents: How It Works and How to Defend Against It | Airia** · <https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it>
   - doanh nghiệp / blog · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
26. **Indirect Prompt Injection in Agentic AI Explained** · <https://www.sweet.security/agent-security/ai-agent-indirect-prompt-injection>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn

## Phụ lục — cách đo độ độc lập của bằng chứng

Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói cùng nội dung bằng lời thường.

Trong danh sách trích dẫn, các nguồn nối bằng `≡` thuộc **cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. Ví dụ `[1≡2≡3][4]` = 4 nguồn nhưng chỉ 2 bằng chứng hữu hiệu.

| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |
| --- | --- | --- | --- | --- | --- | --- | --- |
| — | `87ecb115` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `931ddbdc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6f015d62` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `05bb3efd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 25 | `b2350c91` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8e91eb66` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b923e6f0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `adc5d44a` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `de68580d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c795b8e8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c4cf5cde` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `68cc660d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e65afb77` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6cc0bd14` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 26 | `86c03de5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9bea847f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `da5c3f8f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7dbadafd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 31 | `7aa55bd2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 32 | `51654288` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `23c80f10` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `31d9643f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ac7d8c07` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `632c9527` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2c635d2b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `be916578` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e096f971` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1a21f041` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e18b3b68` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `83a1e316` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2327fb42` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `932370e3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6444ca91` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `572b981f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a46af012` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cc667e51` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a5edf4f1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a779aff4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `903a15f2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `82e2e288` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ded744e2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9d9ded25` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7bf82e61` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7ae820ec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b35a867f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 7 | `b9fcea4c` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `48fe9229` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b70f594b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fa48a2cc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `63d18eb4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 1 | `53fe4d1a` | 3 | 3.00 | 1.00 | 1.00 | 3 | `cluster_design_effect` |
| — | `0d1f13fd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1f1e7b18` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c2cfc551` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `137ff15e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4560a667` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8557f03f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0b0fcd03` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `63700e63` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `87610b29` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `67776a7b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 27 | `b553f453` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `4c6bc1cb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 33 | `9952d869` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `54e19410` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8bbc2513` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2fbbd6a2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8dbfa719` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `da0da7ac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5e06b30c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `efa83fed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8e78e73f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c3462442` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81ad2c13` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `91041a43` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1dfa070d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `77100d30` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ecf70140` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a782259a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7598a972` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d00afec9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `989522f2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e6bcce7c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `64ade1e5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `29248a0c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `674fce21` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `995eaef8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9d958138` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b6a36eec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b5141101` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c0fa01a2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `75a4430a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `157f5e43` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 22 | `6b1ca984` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `6bd30e0b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6e136250` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `50fd7de0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `77201dcb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f39934b4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ade3045e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `25b91f2c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 13 | `28fbd716` | 3 | 2.01 ⚠ | 0.67 | 0.51 | 2 | `cluster_design_effect` |
| 14 | `26fbb563` | 3 | 1.33 ⚠ | 0.44 | 0.17 | 1 | `cluster_design_effect` |
| 34 | `0388d586` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f9ea2248` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `db1a0784` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7963cad2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `11322f08` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a51e1348` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b301d074` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7dca33b4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8c4a1f6f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a472347e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `82b4cd2a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d857320a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7620fdc0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `32766372` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `300ff3b8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8ed96ddc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0ffb9f49` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a1f66cb6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dacabb57` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bf064c21` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `954ed4ac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7167540f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `68ab529c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `caa70b97` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e9cc1de0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `83d45124` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `80671b00` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d31b4690` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `94363113` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3e04231a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f40a1856` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f9dcf243` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bae63e65` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4601ef1f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `37e5437e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2eade903` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7e1c81d1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1cf06a19` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f810b9c7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `75c7aa86` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `48c9d0a1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a575be03` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `79a99596` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5210eaf5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4060b31f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a8593777` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d7068b19` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `afecffac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ca23055f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d34e8f28` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4d5940dc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `41af5ec0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4c2dec9b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `501adcac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a2d237db` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e77a441f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 2 | `e550d376` | 3 | 2.04 ⚠ | 0.68 | 0.52 | 2 | `cluster_design_effect` |
| — | `a9fa8f54` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e3b49890` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d6248419` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9b1c7e35` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a07e02b6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `62518387` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6f4d01bd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4a340768` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `48d75c3d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e2f6948b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `05251d0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `26d85381` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fa7ec805` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `868ec903` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 8 | `603b442d` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 9 | `9507a51d` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 20 | `12c97203` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 21 | `d252b040` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `eb96a311` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 15 | `245d9860` | 5 | 1.01 ⚠ | 0.20 | 0.00 | 1 | `cluster_design_effect` |
| 28 | `f9ccc611` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 29 | `5cdb9bd7` | 6 | 2.00 ⚠ | 0.33 | 0.20 | 2 | `cluster_design_effect` |
| 3 | `ddaf444f` | 4 | 1.02 ⚠ | 0.26 | 0.01 | 1 | `cluster_design_effect` |
| 4 | `55314be9` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `c93a906c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e117bfbb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d8cde24b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ac3e306c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9f4d28c2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6cfbb39c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `51e9123d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `05fc3d80` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 19 | `8d691cde` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `06731f62` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1ee1b051` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b07e8e80` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `977e3502` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 35 | `91676e1a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a71b269f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fb82fcab` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e94a02be` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `708ea347` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81cc412f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0a80012b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a399f0c8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c19cc639` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e4b612dd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6662dd56` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c080f83c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e655f2c4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1a7d66ba` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8f1ddef6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 36 | `31555b84` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `51c8c7c6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dc223ee6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `51888e8a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dacb38df` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d86f7fc8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7a6dcce0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `29e60c0e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c92bdbd3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f5c0e7f1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b4dd1b99` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e78448a0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `703175a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3b848da0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f4f57bfa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1b73b139` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `396f20b4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0ec0f21a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f232197c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8de1831f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `eb801fcf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `65c9fec0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `467c37ea` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5ace22b8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d16c3661` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `263a4e04` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `250ed008` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1ff15f5f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7fecd7fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e9f8a453` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ac836dc7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c62ce31b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e3329f12` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `32ac8093` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1846f66d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `500a5589` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5197d338` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d9b09af8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `48a0cb3a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `329b331e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `16e0a9d5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dacf20a2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ab142d0e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e029dbd3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0398b11f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e5fa6950` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dccb982a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `174316f0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `818e4a6c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `232b3e9c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d6aee5aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9bc8b7fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9b6f3ff3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2984551a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0275ab8d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2910136d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `00fa9eba` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `63f6c118` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `087ad141` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `047ad6c5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8b07718f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2bd5ae05` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9769f17d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 30 | `3351ce39` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `83832174` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `795353f3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e2ae31fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fe92f8db` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4b314dae` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f61cada6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `54afc125` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `19aad0a7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4f0b7559` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d1f2ca6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 5 | `0c341637` | 3 | 1.02 ⚠ | 0.34 | 0.01 | 1 | `cluster_design_effect` |
| 10 | `a679d74e` | 3 | 1.00 ⚠ | 0.33 | 0.00 | 1 | `cluster_design_effect` |
| 11 | `f4b5a82b` | 3 | 1.01 ⚠ | 0.34 | 0.00 | 1 | `cluster_design_effect` |
| — | `4c09c87c` | 3 | 1.00 ⚠ | 0.33 | 0.00 | 1 | `cluster_design_effect` |
| — | `db26649d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7e16ffe3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d8aac64e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b520407c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8b56bc28` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `59424a0b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `447b804e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `848bafa5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 6 | `2d813085` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `6c325107` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `977f08b9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ad28cd03` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `01962292` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `27eb2b9f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `09d9a321` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `05a522ec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b33e2188` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cec7bfa7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1c6e0d4e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `350cf1c7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4282c6d2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d7e9f1c5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f82eaf6e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `84bea068` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `89f38ee2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fdf77caa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cf302fda` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `08dfb923` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `89b38faf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `511a9247` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bd9a7e9e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `19a672ec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c8693020` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `89074b1f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a8add657` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5ea4b540` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8aa7187b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 16 | `2a391a7e` | 2 | 1.03 ⚠ | 0.51 | 0.03 | 1 | `cluster_design_effect` |
| 17 | `7bbda125` | 2 | 1.01 ⚠ | 0.51 | 0.01 | 1 | `cluster_design_effect` |
| 18 | `74acde7f` | 2 | 1.01 ⚠ | 0.50 | 0.01 | 1 | `cluster_design_effect` |
| — | `41c137a2` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 23 | `f1e11fe3` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `16aa63b1` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 24 | `514c60c1` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `917b1340` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d10e62a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e6d33608` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fe87f422` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f605587f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e2f52e84` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9449c361` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aa614982` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `125b0c3c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `00826043` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9e4e76c5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bd4b66bc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9958f596` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b1c861c4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b90e8d0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ed9bf856` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `de15975f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a1e3199a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0874ca67` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `195939fd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dbcb27fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8fe685f0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `01531f33` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d26a84b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `501d512d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6b803b2e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c885855e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0ff61a4b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8d919b93` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c43378a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `559a20d8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c2bf1edd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e43e96a6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8b5a1638` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3f99d101` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `096fd2ac` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 12 | `dc8dba46` | 2 | 1.05 ⚠ | 0.53 | 0.05 | 1 | `cluster_design_effect` |
| — | `c15169c1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4a660d42` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `792ff130` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `07ba342f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `44dd2eb3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f07b041a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ff9d6f4f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `16afd355` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `63ee4d6c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `37d5a242` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e04b46be` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `211caaed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e9f55cfe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c0ac9440` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cab232b0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `05700a27` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c7f247e1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4c28425f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b5a514b8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e4697972` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c53c59bf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9250f79d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e4b48af3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1610b62e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2e1baaf5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `53cace8f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `17afc62a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `29a6aac7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5e194e6e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `45d12e81` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |

Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi trừ phần phụ thuộc; `EIR` = EEC/n. Nhận định có `EEC` < 3 bị đánh dấu ⚠ vì thực tế dựa trên chưa tới 3 nguồn độc lập.

### Phân rã cụm phụ thuộc

Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ thuộc trung bình trong cụm.

- Nhận định (không có trong báo cáo) (`87ecb115`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `97951ab2`
- Nhận định (không có trong báo cáo) (`931ddbdc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fb436bc4`
- Nhận định (không có trong báo cáo) (`6f015d62`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc791e33`
- Nhận định (không có trong báo cáo) (`05bb3efd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dd61761b`
- Nhận định 25 (`b2350c91`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2d6faa53`
- Nhận định (không có trong báo cáo) (`8e91eb66`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `74a38baa`
- Nhận định (không có trong báo cáo) (`b923e6f0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6e393c12`
- Nhận định (không có trong báo cáo) (`adc5d44a`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `184da27b` — nối bởi `near_duplicate_same_language`, `republish_or_syndication`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`de68580d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f63c2404`
- Nhận định (không có trong báo cáo) (`c795b8e8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `61c12603`
- Nhận định (không có trong báo cáo) (`c4cf5cde`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cce1c7fa`
- Nhận định (không có trong báo cáo) (`68cc660d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc33b0a5`
- Nhận định (không có trong báo cáo) (`e65afb77`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `940747ce`
- Nhận định (không có trong báo cáo) (`6cc0bd14`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `23bd0fab`
- Nhận định 26 (`86c03de5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a0ae787c`
- Nhận định (không có trong báo cáo) (`9bea847f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f6dc8c8`
- Nhận định (không có trong báo cáo) (`da5c3f8f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9a34743e`
- Nhận định (không có trong báo cáo) (`7dbadafd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `849fd747`
- Nhận định 31 (`7aa55bd2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f7a29619`
- Nhận định 32 (`51654288`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d9c2807e`
- Nhận định (không có trong báo cáo) (`23c80f10`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1027eefd`
- Nhận định (không có trong báo cáo) (`31d9643f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `066f9c8c`
- Nhận định (không có trong báo cáo) (`ac7d8c07`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `00e8283e`
- Nhận định (không có trong báo cáo) (`632c9527`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `098fbb53`
- Nhận định (không có trong báo cáo) (`2c635d2b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2fd99015`
- Nhận định (không có trong báo cáo) (`be916578`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e4abf503`
- Nhận định (không có trong báo cáo) (`e096f971`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `10f59455`
- Nhận định (không có trong báo cáo) (`1a21f041`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a1cd61c`
- Nhận định (không có trong báo cáo) (`e18b3b68`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b30028a8`
- Nhận định (không có trong báo cáo) (`83a1e316`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f0d51f1`
- Nhận định (không có trong báo cáo) (`2327fb42`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3539ca29`
- Nhận định (không có trong báo cáo) (`932370e3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6175d55f`
- Nhận định (không có trong báo cáo) (`6444ca91`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5ffd000e`
- Nhận định (không có trong báo cáo) (`572b981f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `11ce4d3f`
- Nhận định (không có trong báo cáo) (`a46af012`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7ca005cd`
- Nhận định (không có trong báo cáo) (`cc667e51`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6d3b01dd`
- Nhận định (không có trong báo cáo) (`a5edf4f1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a82b89ec`
- Nhận định (không có trong báo cáo) (`a779aff4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2f537575`
- Nhận định (không có trong báo cáo) (`903a15f2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cc582916`
- Nhận định (không có trong báo cáo) (`82e2e288`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `871a5514`
- Nhận định (không có trong báo cáo) (`ded744e2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `891e1847`
- Nhận định (không có trong báo cáo) (`9d9ded25`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f20f9f81`
- Nhận định (không có trong báo cáo) (`7bf82e61`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `213192b5`
- Nhận định (không có trong báo cáo) (`7ae820ec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a961a830`
- Nhận định (không có trong báo cáo) (`b35a867f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8485841c`
- Nhận định 7 (`b9fcea4c`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `92617983`
  - 1 bằng chứng, w̄ = 0.00, đại diện `d0324af8`
- Nhận định (không có trong báo cáo) (`48fe9229`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fcb7444c`
- Nhận định (không có trong báo cáo) (`b70f594b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cb967b59`
- Nhận định (không có trong báo cáo) (`fa48a2cc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `292a0f5a`
- Nhận định (không có trong báo cáo) (`63d18eb4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `284c78a5`
- Nhận định 1 (`53fe4d1a`), 3 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8ae3e7b0`
  - 1 bằng chứng, w̄ = 0.00, đại diện `fcb8f60e`
  - 1 bằng chứng, w̄ = 0.00, đại diện `503cda4d`
- Nhận định (không có trong báo cáo) (`0d1f13fd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `591931ee`
- Nhận định (không có trong báo cáo) (`1f1e7b18`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f83738ff`
- Nhận định (không có trong báo cáo) (`c2cfc551`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `50f5a529`
- Nhận định (không có trong báo cáo) (`137ff15e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a1391fbe`
- Nhận định (không có trong báo cáo) (`4560a667`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `61e1c531`
- Nhận định (không có trong báo cáo) (`8557f03f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7d452a8`
- Nhận định (không có trong báo cáo) (`0b0fcd03`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7590ff29`
- Nhận định (không có trong báo cáo) (`63700e63`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b88a5d5`
- Nhận định (không có trong báo cáo) (`87610b29`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `04d78c88`
- Nhận định (không có trong báo cáo) (`67776a7b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `56e3cce2`
- Nhận định 27 (`b553f453`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ccbdedf2`
  - 1 bằng chứng, w̄ = 0.00, đại diện `046e203e`
- Nhận định (không có trong báo cáo) (`4c6bc1cb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4a2c1fa4`
- Nhận định 33 (`9952d869`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0a512390`
- Nhận định (không có trong báo cáo) (`54e19410`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05ba8b84`
- Nhận định (không có trong báo cáo) (`8bbc2513`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e451ef32`
- Nhận định (không có trong báo cáo) (`2fbbd6a2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `27b4005d`
- Nhận định (không có trong báo cáo) (`8dbfa719`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d54dd853`
- Nhận định (không có trong báo cáo) (`da0da7ac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `04438907`
- Nhận định (không có trong báo cáo) (`5e06b30c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6194866b`
- Nhận định (không có trong báo cáo) (`efa83fed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fbbba819`
- Nhận định (không có trong báo cáo) (`8e78e73f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c712609c`
- Nhận định (không có trong báo cáo) (`c3462442`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `42466811`
- Nhận định (không có trong báo cáo) (`81ad2c13`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aab81828`
- Nhận định (không có trong báo cáo) (`91041a43`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b070c9ef`
- Nhận định (không có trong báo cáo) (`1dfa070d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bcbbec7a`
- Nhận định (không có trong báo cáo) (`77100d30`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b7e27de`
- Nhận định (không có trong báo cáo) (`ecf70140`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ce9d8440`
- Nhận định (không có trong báo cáo) (`a782259a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ec590a99`
- Nhận định (không có trong báo cáo) (`7598a972`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `100b1cef`
- Nhận định (không có trong báo cáo) (`d00afec9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `733a0507`
- Nhận định (không có trong báo cáo) (`989522f2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `463de13b`
- Nhận định (không có trong báo cáo) (`e6bcce7c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `21eac183`
- Nhận định (không có trong báo cáo) (`64ade1e5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `52bb9fa6`
- Nhận định (không có trong báo cáo) (`29248a0c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3869186b`
- Nhận định (không có trong báo cáo) (`674fce21`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1dfd9a7a`
- Nhận định (không có trong báo cáo) (`995eaef8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a43d627e`
- Nhận định (không có trong báo cáo) (`9d958138`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `48825ee3`
- Nhận định (không có trong báo cáo) (`b6a36eec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4995b23c`
- Nhận định (không có trong báo cáo) (`b5141101`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3a88b356`
- Nhận định (không có trong báo cáo) (`c0fa01a2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `54fbc1e3`
- Nhận định (không có trong báo cáo) (`75a4430a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `84b2f2ae`
- Nhận định (không có trong báo cáo) (`157f5e43`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9074dc51`
- Nhận định 22 (`6b1ca984`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b12eb150`
  - 1 bằng chứng, w̄ = 0.00, đại diện `f49b6481`
- Nhận định (không có trong báo cáo) (`6bd30e0b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f3debf9`
- Nhận định (không có trong báo cáo) (`6e136250`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff667b72`
- Nhận định (không có trong báo cáo) (`50fd7de0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `670abfba`
- Nhận định (không có trong báo cáo) (`77201dcb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d450eecc`
- Nhận định (không có trong báo cáo) (`f39934b4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a5df8c02`
- Nhận định (không có trong báo cáo) (`ade3045e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `87fda2d9`
- Nhận định (không có trong báo cáo) (`25b91f2c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7cf58a4f`
- Nhận định 13 (`28fbd716`), 2 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `106b2251`
  - 2 bằng chứng, w̄ = 0.98, đại diện `a1ccfeda` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 14 (`26fbb563`), 1 cụm / 3 bằng chứng:
  - 3 bằng chứng, w̄ = 0.94, đại diện `51febc6a` — nối bởi `near_duplicate_same_language`×2, `citation_or_quote`
- Nhận định 34 (`0388d586`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a610e272`
- Nhận định (không có trong báo cáo) (`f9ea2248`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a1a53ba1`
- Nhận định (không có trong báo cáo) (`db1a0784`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7546ab10`
- Nhận định (không có trong báo cáo) (`7963cad2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2f51e6ec`
- Nhận định (không có trong báo cáo) (`11322f08`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4bb33ecf`
- Nhận định (không có trong báo cáo) (`a51e1348`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4505e2b7`
- Nhận định (không có trong báo cáo) (`b301d074`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e68897b7`
- Nhận định (không có trong báo cáo) (`7dca33b4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dd74ba55`
- Nhận định (không có trong báo cáo) (`8c4a1f6f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fec8dbbf`
- Nhận định (không có trong báo cáo) (`a472347e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0b29253e`
- Nhận định (không có trong báo cáo) (`82b4cd2a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `29523e83`
- Nhận định (không có trong báo cáo) (`d857320a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e682fba5`
- Nhận định (không có trong báo cáo) (`7620fdc0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b8927dd2`
- Nhận định (không có trong báo cáo) (`32766372`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `32069073`
- Nhận định (không có trong báo cáo) (`300ff3b8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0cabfd71`
- Nhận định (không có trong báo cáo) (`8ed96ddc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f7e0743`
- Nhận định (không có trong báo cáo) (`0ffb9f49`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `18eccef5`
- Nhận định (không có trong báo cáo) (`a1f66cb6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e9845284`
- Nhận định (không có trong báo cáo) (`dacabb57`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `261dc318`
- Nhận định (không có trong báo cáo) (`bf064c21`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `25b7e3f8`
- Nhận định (không có trong báo cáo) (`954ed4ac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c8bef2ab`
- Nhận định (không có trong báo cáo) (`7167540f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dd7cde13`
- Nhận định (không có trong báo cáo) (`68ab529c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ce2a99a1`
- Nhận định (không có trong báo cáo) (`caa70b97`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7eb13ee1`
- Nhận định (không có trong báo cáo) (`e9cc1de0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9552cd6d`
- Nhận định (không có trong báo cáo) (`83d45124`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f8efce36`
- Nhận định (không có trong báo cáo) (`80671b00`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2382cc87`
- Nhận định (không có trong báo cáo) (`d31b4690`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `feb4497a`
- Nhận định (không có trong báo cáo) (`94363113`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4d5a7a78`
- Nhận định (không có trong báo cáo) (`3e04231a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f8e0d6bb`
- Nhận định (không có trong báo cáo) (`f40a1856`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eaca2e2b`
- Nhận định (không có trong báo cáo) (`f9dcf243`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4fae3c05`
- Nhận định (không có trong báo cáo) (`bae63e65`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0205135a`
- Nhận định (không có trong báo cáo) (`4601ef1f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ddc06ba0`
- Nhận định (không có trong báo cáo) (`37e5437e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `75d98ede`
- Nhận định (không có trong báo cáo) (`2eade903`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `29c5a6bc`
- Nhận định (không có trong báo cáo) (`7e1c81d1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b95f012b`
- Nhận định (không có trong báo cáo) (`1cf06a19`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `71e8ea85`
- Nhận định (không có trong báo cáo) (`f810b9c7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6b81a649`
- Nhận định (không có trong báo cáo) (`75c7aa86`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bd1ece1b`
- Nhận định (không có trong báo cáo) (`48c9d0a1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0468dd47`
- Nhận định (không có trong báo cáo) (`a575be03`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `74e911a8`
- Nhận định (không có trong báo cáo) (`79a99596`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `11c80c71`
- Nhận định (không có trong báo cáo) (`5210eaf5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9dc15f21`
- Nhận định (không có trong báo cáo) (`4060b31f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `62b6518d`
- Nhận định (không có trong báo cáo) (`a8593777`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1548b492`
- Nhận định (không có trong báo cáo) (`d7068b19`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f669edce`
- Nhận định (không có trong báo cáo) (`afecffac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1475a9d0`
- Nhận định (không có trong báo cáo) (`ca23055f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `619c6d88`
- Nhận định (không có trong báo cáo) (`d34e8f28`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9d7c5441`
- Nhận định (không có trong báo cáo) (`4d5940dc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc27d712`
- Nhận định (không có trong báo cáo) (`41af5ec0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d12bad68`
- Nhận định (không có trong báo cáo) (`4c2dec9b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0fe604af`
- Nhận định (không có trong báo cáo) (`501adcac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `99aad91e`
- Nhận định (không có trong báo cáo) (`a2d237db`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `afc6e66a`
- Nhận định (không có trong báo cáo) (`e77a441f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8317fed`
- Nhận định 2 (`e550d376`), 2 cụm / 3 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6c8023ee`
  - 2 bằng chứng, w̄ = 0.92, đại diện `3214b211` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`a9fa8f54`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fd19e777`
- Nhận định (không có trong báo cáo) (`e3b49890`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0cbb9312`
- Nhận định (không có trong báo cáo) (`d6248419`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `99036a42`
- Nhận định (không có trong báo cáo) (`9b1c7e35`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `65350d38`
- Nhận định (không có trong báo cáo) (`a07e02b6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c27f5efa`
- Nhận định (không có trong báo cáo) (`62518387`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ca84d3b4`
- Nhận định (không có trong báo cáo) (`6f4d01bd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `49deb223`
- Nhận định (không có trong báo cáo) (`4a340768`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2e2244ba`
- Nhận định (không có trong báo cáo) (`48d75c3d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3ac70c0a`
- Nhận định (không có trong báo cáo) (`e2f6948b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6501baaf`
- Nhận định (không có trong báo cáo) (`05251d0d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6d79e9cc`
- Nhận định (không có trong báo cáo) (`26d85381`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d13dae28`
- Nhận định (không có trong báo cáo) (`fa7ec805`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c84c9121`
- Nhận định (không có trong báo cáo) (`868ec903`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `236558d8`
- Nhận định 8 (`603b442d`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `892b2e10` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 9 (`9507a51d`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `5ac6f541` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 20 (`12c97203`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `0686d3cc` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 21 (`d252b040`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `44da57d6` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`eb96a311`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6c4b5593`
- Nhận định 15 (`245d9860`), 1 cụm / 5 bằng chứng:
  - 5 bằng chứng, w̄ = 0.99, đại diện `068c883d` — nối bởi `near_duplicate_same_language`×10, `citation_or_quote`×4, `republish_or_syndication`×3, `common_source`×3
- Nhận định 28 (`f9ccc611`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `534220f3` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 29 (`5cdb9bd7`), 2 cụm / 6 bằng chứng:
  - 5 bằng chứng, w̄ = 1.00, đại diện `200973c8` — nối bởi `near_duplicate_same_language`×10, `citation_or_quote`×10, `republish_or_syndication`×6, `common_source`×3
  - 1 bằng chứng, w̄ = 0.00, đại diện `335ef3f9`
- Nhận định 3 (`ddaf444f`), 1 cụm / 4 bằng chứng:
  - 4 bằng chứng, w̄ = 0.97, đại diện `83af44ea` — nối bởi `near_duplicate_same_language`×6, `common_source`
- Nhận định 4 (`55314be9`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `085c5ce5` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`c93a906c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4849c153`
- Nhận định (không có trong báo cáo) (`e117bfbb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9b23ad56`
- Nhận định (không có trong báo cáo) (`d8cde24b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a2e04206`
- Nhận định (không có trong báo cáo) (`ac3e306c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `581efb23`
- Nhận định (không có trong báo cáo) (`9f4d28c2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4d6b38ba`
- Nhận định (không có trong báo cáo) (`6cfbb39c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3fd2ffbc`
- Nhận định (không có trong báo cáo) (`51e9123d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b7f9995`
- Nhận định (không có trong báo cáo) (`05fc3d80`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `da220317`
- Nhận định 19 (`8d691cde`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `22821897` — nối bởi `near_duplicate_same_language`, `citation_metadata`
- Nhận định (không có trong báo cáo) (`06731f62`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0142d784`
- Nhận định (không có trong báo cáo) (`1ee1b051`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0200b968`
- Nhận định (không có trong báo cáo) (`b07e8e80`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c7fbc3a2`
- Nhận định (không có trong báo cáo) (`977e3502`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `576d4a06`
- Nhận định 35 (`91676e1a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5acefb9e`
- Nhận định (không có trong báo cáo) (`a71b269f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1d6b8807`
- Nhận định (không có trong báo cáo) (`fb82fcab`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c24c5e7e`
- Nhận định (không có trong báo cáo) (`e94a02be`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aff0e4c7`
- Nhận định (không có trong báo cáo) (`708ea347`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2dac6360`
- Nhận định (không có trong báo cáo) (`81cc412f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f3b04d9`
- Nhận định (không có trong báo cáo) (`0a80012b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e7f54f2`
- Nhận định (không có trong báo cáo) (`a399f0c8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b6f39a6`
- Nhận định (không có trong báo cáo) (`c19cc639`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e8047b4e`
- Nhận định (không có trong báo cáo) (`e4b612dd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ebf8e733`
- Nhận định (không có trong báo cáo) (`6662dd56`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6c673265`
- Nhận định (không có trong báo cáo) (`c080f83c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `76334105`
- Nhận định (không có trong báo cáo) (`e655f2c4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4ebb568a`
- Nhận định (không có trong báo cáo) (`1a7d66ba`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `916f6fb0`
- Nhận định (không có trong báo cáo) (`8f1ddef6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `00493e41`
- Nhận định 36 (`31555b84`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8930cb31`
- Nhận định (không có trong báo cáo) (`51c8c7c6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `56bbed5e`
- Nhận định (không có trong báo cáo) (`dc223ee6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `802b7baf`
- Nhận định (không có trong báo cáo) (`51888e8a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `19977b5d`
- Nhận định (không có trong báo cáo) (`dacb38df`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e2a1167d`
- Nhận định (không có trong báo cáo) (`d86f7fc8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3a8cc006`
- Nhận định (không có trong báo cáo) (`7a6dcce0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0060e82b`
- Nhận định (không có trong báo cáo) (`29e60c0e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f22d436`
- Nhận định (không có trong báo cáo) (`c92bdbd3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f93ff4a8`
- Nhận định (không có trong báo cáo) (`f5c0e7f1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `abe0f74d`
- Nhận định (không có trong báo cáo) (`b4dd1b99`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc9ae216`
- Nhận định (không có trong báo cáo) (`e78448a0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0a44b6d4`
- Nhận định (không có trong báo cáo) (`703175a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b2c28d2`
- Nhận định (không có trong báo cáo) (`3b848da0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `969e19da`
- Nhận định (không có trong báo cáo) (`f4f57bfa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05029734`
- Nhận định (không có trong báo cáo) (`1b73b139`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a47120b`
- Nhận định (không có trong báo cáo) (`396f20b4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e28a20ba`
- Nhận định (không có trong báo cáo) (`0ec0f21a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6d297d59`
- Nhận định (không có trong báo cáo) (`f232197c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a8d5759`
- Nhận định (không có trong báo cáo) (`8de1831f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7ee4033`
- Nhận định (không có trong báo cáo) (`eb801fcf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `53d8cd17`
- Nhận định (không có trong báo cáo) (`65c9fec0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13f8f07c`
- Nhận định (không có trong báo cáo) (`467c37ea`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0cfdf4c1`
- Nhận định (không có trong báo cáo) (`5ace22b8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d067c360`
- Nhận định (không có trong báo cáo) (`d16c3661`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d938f021`
- Nhận định (không có trong báo cáo) (`263a4e04`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ac04b32b`
- Nhận định (không có trong báo cáo) (`250ed008`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `90884c2a`
- Nhận định (không có trong báo cáo) (`1ff15f5f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cbdb6daa`
- Nhận định (không có trong báo cáo) (`7fecd7fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `77f0a247`
- Nhận định (không có trong báo cáo) (`e9f8a453`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d80b5eed`
- Nhận định (không có trong báo cáo) (`ac836dc7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `292cca70`
- Nhận định (không có trong báo cáo) (`c62ce31b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2f58c4a4`
- Nhận định (không có trong báo cáo) (`e3329f12`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `292259ba`
- Nhận định (không có trong báo cáo) (`32ac8093`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c9a5cd23`
- Nhận định (không có trong báo cáo) (`1846f66d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3b110356`
- Nhận định (không có trong báo cáo) (`500a5589`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7ba470d7`
- Nhận định (không có trong báo cáo) (`5197d338`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `41b5bf1a`
- Nhận định (không có trong báo cáo) (`d9b09af8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `21256139`
- Nhận định (không có trong báo cáo) (`48a0cb3a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `df80eb20`
- Nhận định (không có trong báo cáo) (`329b331e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c6737b0f`
- Nhận định (không có trong báo cáo) (`16e0a9d5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0a1163ed`
- Nhận định (không có trong báo cáo) (`dacf20a2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3c3c7108`
- Nhận định (không có trong báo cáo) (`ab142d0e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5cb52d1d`
- Nhận định (không có trong báo cáo) (`e029dbd3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c6322f28`
- Nhận định (không có trong báo cáo) (`0398b11f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eec70ebe`
- Nhận định (không có trong báo cáo) (`e5fa6950`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f3c78fcd`
- Nhận định (không có trong báo cáo) (`dccb982a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05063bc4`
- Nhận định (không có trong báo cáo) (`174316f0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ad100ecc`
- Nhận định (không có trong báo cáo) (`818e4a6c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a34d8e49`
- Nhận định (không có trong báo cáo) (`232b3e9c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a4f7499b`
- Nhận định (không có trong báo cáo) (`d6aee5aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9ba75bb0`
- Nhận định (không có trong báo cáo) (`9bc8b7fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `96e8c6fe`
- Nhận định (không có trong báo cáo) (`9b6f3ff3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b422850c`
- Nhận định (không có trong báo cáo) (`2984551a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e4b6ce1d`
- Nhận định (không có trong báo cáo) (`0275ab8d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2bdbd85d`
- Nhận định (không có trong báo cáo) (`2910136d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c12d7cca`
- Nhận định (không có trong báo cáo) (`00fa9eba`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `92124300`
- Nhận định (không có trong báo cáo) (`63f6c118`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `067b0f98`
- Nhận định (không có trong báo cáo) (`087ad141`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b11952cb`
- Nhận định (không có trong báo cáo) (`047ad6c5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e910125c`
- Nhận định (không có trong báo cáo) (`8b07718f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5cc8f0e3`
- Nhận định (không có trong báo cáo) (`2bd5ae05`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e000008a`
- Nhận định (không có trong báo cáo) (`9769f17d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `326b3d8f`
- Nhận định 30 (`3351ce39`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e982f8a8`
  - 1 bằng chứng, w̄ = 0.00, đại diện `48d06f4b`
- Nhận định (không có trong báo cáo) (`83832174`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dcac634b`
- Nhận định (không có trong báo cáo) (`795353f3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ad8f717a`
- Nhận định (không có trong báo cáo) (`e2ae31fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d6cdbb6`
- Nhận định (không có trong báo cáo) (`fe92f8db`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `135b3b46`
- Nhận định (không có trong báo cáo) (`4b314dae`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `46dcc81c`
- Nhận định (không có trong báo cáo) (`f61cada6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `18dd186f`
- Nhận định (không có trong báo cáo) (`54afc125`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8e423e6c`
- Nhận định (không có trong báo cáo) (`19aad0a7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a2cb565e`
- Nhận định (không có trong báo cáo) (`4f0b7559`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6b158a18`
- Nhận định (không có trong báo cáo) (`6d1f2ca6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9153ec87`
- Nhận định 5 (`0c341637`), 1 cụm / 3 bằng chứng:
  - 3 bằng chứng, w̄ = 0.98, đại diện `b607eab8` — nối bởi `near_duplicate_same_language`×3, `citation_or_quote`
- Nhận định 10 (`a679d74e`), 1 cụm / 3 bằng chứng:
  - 3 bằng chứng, w̄ = 1.00, đại diện `6f0009db` — nối bởi `near_duplicate_same_language`×3, `citation_or_quote`×3, `republish_or_syndication`×2
- Nhận định 11 (`f4b5a82b`), 1 cụm / 3 bằng chứng:
  - 3 bằng chứng, w̄ = 0.99, đại diện `1f03a308` — nối bởi `near_duplicate_same_language`×3, `republish_or_syndication`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`4c09c87c`), 1 cụm / 3 bằng chứng:
  - 3 bằng chứng, w̄ = 1.00, đại diện `0b64e887` — nối bởi `near_duplicate_same_language`×3, `citation_or_quote`×3, `republish_or_syndication`×2
- Nhận định (không có trong báo cáo) (`db26649d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f36c58fa`
- Nhận định (không có trong báo cáo) (`7e16ffe3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `72ec55dd`
- Nhận định (không có trong báo cáo) (`d8aac64e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff440254`
- Nhận định (không có trong báo cáo) (`b520407c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `782e43be`
- Nhận định (không có trong báo cáo) (`8b56bc28`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f3a5217f`
- Nhận định (không có trong báo cáo) (`59424a0b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d2bf0fb`
- Nhận định (không có trong báo cáo) (`447b804e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `787b6e9b`
- Nhận định (không có trong báo cáo) (`848bafa5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ea5b448f`
- Nhận định 6 (`2d813085`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f53daaa3`
  - 1 bằng chứng, w̄ = 0.00, đại diện `66896ee2`
- Nhận định (không có trong báo cáo) (`6c325107`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cac12e53`
- Nhận định (không có trong báo cáo) (`977f08b9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8a581bb8`
- Nhận định (không có trong báo cáo) (`ad28cd03`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `64af98d6`
- Nhận định (không có trong báo cáo) (`01962292`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0df9484b`
- Nhận định (không có trong báo cáo) (`27eb2b9f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bee5ad6d`
- Nhận định (không có trong báo cáo) (`09d9a321`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5092c337`
- Nhận định (không có trong báo cáo) (`05a522ec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bb4d5039`
- Nhận định (không có trong báo cáo) (`b33e2188`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `80aa6539`
- Nhận định (không có trong báo cáo) (`cec7bfa7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `914466f3`
- Nhận định (không có trong báo cáo) (`1c6e0d4e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aaaeda64`
- Nhận định (không có trong báo cáo) (`350cf1c7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2bc6471d`
- Nhận định (không có trong báo cáo) (`4282c6d2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6bed61e6`
- Nhận định (không có trong báo cáo) (`d7e9f1c5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b426baac`
- Nhận định (không có trong báo cáo) (`f82eaf6e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f5cb4e2`
- Nhận định (không có trong báo cáo) (`84bea068`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dacc03e0`
- Nhận định (không có trong báo cáo) (`89f38ee2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `064bc3bc`
- Nhận định (không có trong báo cáo) (`fdf77caa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f9fe27e`
- Nhận định (không có trong báo cáo) (`cf302fda`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `44c585ea`
- Nhận định (không có trong báo cáo) (`08dfb923`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a4eb2331`
- Nhận định (không có trong báo cáo) (`89b38faf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d696ad1`
- Nhận định (không có trong báo cáo) (`511a9247`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6c00d8ff`
- Nhận định (không có trong báo cáo) (`bd9a7e9e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d5313d3d`
- Nhận định (không có trong báo cáo) (`19a672ec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b9f0757`
- Nhận định (không có trong báo cáo) (`c8693020`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0115cfa8`
- Nhận định (không có trong báo cáo) (`89074b1f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `36ddee93`
- Nhận định (không có trong báo cáo) (`a8add657`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `524a2314`
- Nhận định (không có trong báo cáo) (`5ea4b540`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `305c626e`
- Nhận định (không có trong báo cáo) (`8aa7187b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0412efd2`
- Nhận định 16 (`2a391a7e`), 1 cụm / 2 bằng chứng:
  - 3 bằng chứng, w̄ = 0.95, đại diện `51e42c08` — nối bởi `citation_or_quote`×2, `near_duplicate_same_language`
- Nhận định 17 (`7bbda125`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.97, đại diện `046edd90` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 18 (`74acde7f`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.98, đại diện `00c5f328` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`41c137a2`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `980d55d6` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 23 (`f1e11fe3`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `02385754` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`16aa63b1`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `9ab5c6b7` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 24 (`514c60c1`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `721e36d3` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`917b1340`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `94eafc1b`
- Nhận định (không có trong báo cáo) (`6d10e62a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fa1f9f4e`
- Nhận định (không có trong báo cáo) (`e6d33608`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `72ef0cff`
- Nhận định (không có trong báo cáo) (`fe87f422`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7f3bff6e`
- Nhận định (không có trong báo cáo) (`f605587f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ca34a4a7`
- Nhận định (không có trong báo cáo) (`e2f52e84`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `aedf73be`
- Nhận định (không có trong báo cáo) (`9449c361`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `094bc6c0`
- Nhận định (không có trong báo cáo) (`aa614982`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b98c21a6`
- Nhận định (không có trong báo cáo) (`125b0c3c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13a2eb87`
- Nhận định (không có trong báo cáo) (`00826043`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `10f3229f`
- Nhận định (không có trong báo cáo) (`9e4e76c5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2d2ac276`
- Nhận định (không có trong báo cáo) (`bd4b66bc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bef6d662`
- Nhận định (không có trong báo cáo) (`9958f596`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `25f78b07`
- Nhận định (không có trong báo cáo) (`b1c861c4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `351dc21a`
- Nhận định (không có trong báo cáo) (`b90e8d0d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f80ee7b2`
- Nhận định (không có trong báo cáo) (`ed9bf856`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fb3957f6`
- Nhận định (không có trong báo cáo) (`de15975f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fa3ca20e`
- Nhận định (không có trong báo cáo) (`a1e3199a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b23dfc03`
- Nhận định (không có trong báo cáo) (`0874ca67`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8364dbff`
- Nhận định (không có trong báo cáo) (`195939fd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `699d6e42`
- Nhận định (không có trong báo cáo) (`dbcb27fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b9b36fd2`
- Nhận định (không có trong báo cáo) (`8fe685f0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e62ee57e`
- Nhận định (không có trong báo cáo) (`01531f33`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `867e4e60`
- Nhận định (không có trong báo cáo) (`7d26a84b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dcb7f2c6`
- Nhận định (không có trong báo cáo) (`501d512d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7e85586a`
- Nhận định (không có trong báo cáo) (`6b803b2e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9ef8d168`
- Nhận định (không có trong báo cáo) (`c885855e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `60553104`
- Nhận định (không có trong báo cáo) (`0ff61a4b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4c27a06e`
- Nhận định (không có trong báo cáo) (`8d919b93`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bb316f58`
- Nhận định (không có trong báo cáo) (`c43378a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8fa5dc97`
- Nhận định (không có trong báo cáo) (`559a20d8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1ace6222`
- Nhận định (không có trong báo cáo) (`c2bf1edd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7a84464`
- Nhận định (không có trong báo cáo) (`e43e96a6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7bf378d2`
- Nhận định (không có trong báo cáo) (`8b5a1638`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7a0a2a92`
- Nhận định (không có trong báo cáo) (`3f99d101`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dbd3bdbe`
- Nhận định (không có trong báo cáo) (`096fd2ac`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2b22752d`
- Nhận định 12 (`dc8dba46`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.90, đại diện `3b763558` — nối bởi `common_source`
- Nhận định (không có trong báo cáo) (`c15169c1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e7469001`
- Nhận định (không có trong báo cáo) (`4a660d42`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a9f6503c`
- Nhận định (không có trong báo cáo) (`792ff130`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `85fcfc6c`
- Nhận định (không có trong báo cáo) (`07ba342f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `09bc8d5b`
- Nhận định (không có trong báo cáo) (`44dd2eb3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9d808ac2`
- Nhận định (không có trong báo cáo) (`f07b041a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `314d0c8a`
- Nhận định (không có trong báo cáo) (`ff9d6f4f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e7534dff`
- Nhận định (không có trong báo cáo) (`16afd355`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ed8412f0`
- Nhận định (không có trong báo cáo) (`63ee4d6c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `19d070b2`
- Nhận định (không có trong báo cáo) (`37d5a242`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3b80b98`
- Nhận định (không có trong báo cáo) (`e04b46be`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13459fa1`
- Nhận định (không có trong báo cáo) (`211caaed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a3a263d9`
- Nhận định (không có trong báo cáo) (`e9f55cfe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dfcec477`
- Nhận định (không có trong báo cáo) (`c0ac9440`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc8a15e4`
- Nhận định (không có trong báo cáo) (`cab232b0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a26b53cb`
- Nhận định (không có trong báo cáo) (`05700a27`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `47e80b90`
- Nhận định (không có trong báo cáo) (`c7f247e1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f972664a`
- Nhận định (không có trong báo cáo) (`4c28425f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e5ab8781`
- Nhận định (không có trong báo cáo) (`b5a514b8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6f101840`
- Nhận định (không có trong báo cáo) (`e4697972`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3fdd6e02`
- Nhận định (không có trong báo cáo) (`c53c59bf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `55010f10`
- Nhận định (không có trong báo cáo) (`9250f79d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `df4fbe3b`
- Nhận định (không có trong báo cáo) (`e4b48af3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6d127ac9`
- Nhận định (không có trong báo cáo) (`1610b62e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `274f10f0`
- Nhận định (không có trong báo cáo) (`2e1baaf5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `83d18b25`
- Nhận định (không có trong báo cáo) (`53cace8f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8bb372a3`
- Nhận định (không có trong báo cáo) (`17afc62a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13b8b866`
- Nhận định (không có trong báo cáo) (`29a6aac7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e8deee0`
- Nhận định (không có trong báo cáo) (`5e194e6e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f19a093`
- Nhận định (không có trong báo cáo) (`45d12e81`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0671d9c0`

## Thuật ngữ đã dùng

`mô hình ngôn ngữ lớn`, `nhận định`, `luồng công việc`, `ngôn ngữ tự nhiên`, `cơ sở dữ liệu`, `doanh nghiệp`, `thí nghiệm`, `điều khiển`, `Quyết định`, `giao tiếp`, `chính xác`, `công nghệ`, `phiên bản`, `phân tích`, `quy trình`, `truy xuất`, `trực quan`, `tương tác`, `đặc quyền`, `danh tính`, `hiện hành`, `trái phép`, `phê duyệt`, `thực tiễn`, `bắt buộc`, `năng lực`, `hiển thị`, `ngôn ngữ`, `phản hồi`, `thao tác`, `thiết kế`, `truy cập`, `tích hợp`, `ứng dụng`, `danh mục`, `khảo sát`, `thực thi`, `Quy định`, `hợp pháp`, `lợi dụng`, `thi hành`, `tài liệu`, `xâm phạm`, `xúi giục`, `thi công`, `toàn vẹn`, `đầu vào`, `bảo mật`, `công cụ`, `dữ liệu`, `máy chủ`, `mô hình`, `tiềm ẩn`, `tự động`, `độc hại`, `lỗ hổng`, `Chỉ thị`, `giả mạo`, `hành vi`, `bao phủ`, `phạm vi`, `đặc thù`, `đầu ra`, `rủi ro`, `tác vụ`, `yếu tố`, `hợp lệ`, `Điều`, `Điểm`

