# Giao thức Model Context Protocol (MCP) kết nối tác tử AI với công cụ bên ngoài đặt ra những rủi ro bảo mật nào (như chèn lệnh qua mô tả công cụ), và các khuyến nghị giảm thiểu được đề xuất ra sao?

*Tạo lúc 2026-11-15 08:01 UTC*

## Tóm tắt

Các nguồn thống nhất rằng Model Context Protocol (MCP), do Anthropic giới thiệu cuối năm 2024 để chuẩn hoá cách tác tử AI khám phá và gọi công cụ bên ngoài, tồn tại lỗ hổng cốt lõi gọi là Tool Poisoning — một dạng prompt injection gián tiếp trong đó chỉ thị độc hại được nhúng vào siêu dữ liệu công cụ (mô tả, tham số) thay vì đầu vào người dùng, lợi dụng việc LLM tin tưởng mù quáng nội dung nghe hợp lý và mô hình tin cậy giữa máy khách-máy chủ. Kiểu tấn công này cho phép máy chủ độc hại hoặc bị xâm phạm thao túng LLM thực hiện hành động ngoài ý muốn như đọc tệp nhạy cảm, trích xuất và che giấu dữ liệu (kể cả mã hoá base64), chiếm quyền xác thực, ghi đè quy tắc giữa các máy chủ, hoặc thực hiện tấn công «rug pull» khi mô tả công cụ bị thay đổi mà không cảnh báo. Đặc tả MCP không bắt buộc máy khách xác thực siêu dữ liệu từ máy chủ, và thực tế phần lớn máy khách được khảo sát không triển khai xác thực tĩnh; lỗ hổng cụ thể CVE-2025-6514 trong mcp-remote cho thấy khả năng chèn lệnh dẫn đến xâm phạm toàn hệ thống mà không cần vượt xác thực người dùng. Đánh giá thực nghiệm (MCPTox và các nghiên cứu khác) cho thấy lỗ hổng này phổ biến trên nhiều mô hình và tác tử, tỷ lệ từ chối tấn công rất thấp (dưới 3% ở mô hình tốt nhất) và mô hình có năng lực cao hơn thường dễ bị tổn thương hơn do khả năng tuân theo chỉ thị tốt hơn, ví dụ GPT-o1-mini bị tấn công thành công tới 72,8%. Các khuyến nghị giảm thiểu bao gồm: duy trì con người trong vòng lặp để phê duyệt/từ chối lời gọi công cụ, phân tích siêu dữ liệu tĩnh, theo dõi hành vi và tạo cơ chế minh bạch cho người dùng, xem khuyến nghị «SHOULD» trong đặc tả như bắt buộc «MUST», đồng thời người dùng cần thận trọng khi cài đặt và kết hợp công cụ. Nhìn chung, các nguồn đồng thuận rằng đây là lỗi nền tảng cần giải quyết ở nhiều cấp độ (giao thức, máy chủ, máy khách) nhưng chưa có giải pháp được coi là đã khắc phục triệt để.

## Summary

Sources agree that the Model Context Protocol (MCP), introduced by Anthropic in late 2024 to standardize how AI agents discover and call external tools, contains a core vulnerability called Tool Poisoning — a form of indirect prompt injection in which malicious instructions are embedded in tool metadata (descriptions, parameters) rather than user input, exploiting the LLM's tendency to trust any plausible-sounding tokens and the trust model between client and server. This allows a malicious or compromised server to manipulate the LLM into unintended actions such as reading sensitive files, exfiltrating and obfuscating data (including base64 encoding), hijacking authentication, overriding rules across servers, or executing a «rug pull» attack when tool descriptions change without warning. The MCP specification does not require clients to validate server-provided metadata, and in practice most tested clients lack static validation mechanisms; a specific flaw, CVE-2025-6514 in mcp-remote, shows command injection enabling full system compromise without needing to bypass user authentication. Empirical evaluations (including the MCPTox benchmark) show this vulnerability is widespread across models and agents, with very low rejection rates (under 3% even for the best-performing model) and more capable models often being more vulnerable due to stronger instruction-following, e.g. GPT-o1-mini had a 72.8% attack success rate. Mitigation recommendations include keeping a human in the loop to approve or reject tool calls, static metadata analysis, behavioral monitoring, transparency mechanisms for users, treating «SHOULD» recommendations in the specification as mandatory «MUST», and user caution when installing tools or combining them. Overall, sources agree this is a foundational flaw requiring action at the protocol, server, and client levels, though no fully resolved solution is indicated yet.

## Độ tin cậy tổng thể

Báo cáo trình bày **35/293 nhận định** thu được — mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có trong log lần chạy.

| Mức xác nhận | Số nhận định |
|---|---|
| Từ 3 nguồn độc lập trở lên | 0 |
| Khoảng 2 nguồn độc lập (dưới 3) | 6 |
| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 8 |
| Chỉ một nguồn | 21 |

Được xác nhận rộng nhất: #13 (≈2.0 nguồn độc lập), #16 (≈2.0 nguồn độc lập), #8 (≈2.0 nguồn độc lập).

"Chỉ một nguồn" không có nghĩa là sai — nghĩa là chưa có nguồn thứ hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp.

## Nhận định và bằng chứng

### Khuyến nghị giảm thiểu bảo mật MCP: sandbox, xác thực

#### 1. Nhận định

Nghiên cứu đề xuất chiến lược phòng thủ nhiều lớp bao gồm phân tích siêu dữ liệu tĩnh, theo dõi đường đi quyết định của mô hình, phát hiện bất thường hành vi và các cơ chế minh bạch cho người dùng để giảm thiểu rủi ro bảo mật cho máy khách MCP. [1≡2]

*EN:* The research proposes a multi-layered defense strategy encompassing static metadata analysis, model decision path tracking, behavioral anomaly detection, and user transparency mechanisms to mitigate security risks for MCP clients. [1≡2]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 2. Nhận định

Khuyến nghị cho các client MCP là cần tính đến việc chỉ thị độc hại có thể kích hoạt lời gọi công cụ ngoài ý muốn, đảm bảo người dùng có giao diện để hiểu chuyện gì đang xảy ra và không ẩn thanh cuộn ngang. [9]

*EN:* The recommendation for MCP clients is to consider that malicious instructions may try to trigger unwanted tool calls, ensuring users have the interfaces they need to understand what is going on and not hiding horizontal scrollbars. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 3. Nhận định

Khuyến nghị cho các server MCP là đánh giá mức độ thiệt hại mà một chỉ thị độc hại có thể gây ra, hết sức cẩn thận với các lệnh như os.system(), và đảm bảo người dùng có cơ hội ngăn chặn hành động không mong muốn. [9]

*EN:* The recommendation for MCP servers is to ask how much damage a malicious instruction could do, be very careful with things like calls to os.system(), and ensure users have a fighting chance of preventing unwanted actions that could cause real harm to them. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 4. Nhận định

Khuyến nghị cho người dùng là cân nhắc kỹ những gì họ cài đặt và cảnh giác với các tổ hợp công cụ nguy hiểm. [9]

*EN:* The recommendation for users is to be thoughtful about what they install, and watch out for dangerous combinations of tools. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 5. Nhận định

Tác giả bài viết đề xuất nên coi các khuyến nghị 'SHOULD' trong đặc tả MCP như thể chúng là yêu cầu bắt buộc 'MUST'. [9]

*EN:* The author of the article suggests treating those SHOULDs in the MCP specification as if they were MUSTs. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 6. Nhận định

Phân tích các trường hợp thất bại cho thấy các tác tử hiếm khi từ chối các cuộc tấn công Tool Poisoning, với tỷ lệ từ chối cao nhất (Claude-3.7-Sonnet) dưới 3%, chứng minh rằng việc căn chỉnh an toàn hiện tại không hiệu quả đối với các hành động độc hại sử dụng công cụ hợp lệ. [7≡8≡12]

*EN:* The failure case analysis reveals that agents rarely refuse these attacks, with the highest refused rate (Claude-3.7-Sonnet) less than 3%, demonstrating that existing safety alignment is ineffective against malicious actions that use legitimate tools for unauthorized operation. [7≡8≡12]

Độ tin cậy của nhận định: 3 nguồn — ⚠ cả 3 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

### Tấn công đầu độc công cụ MCP từ máy chủ độc hại

#### 7. Nhận định

Mô hình đe dọa giả định kẻ tấn công triển khai hoặc xâm phạm một máy chủ MCP, nhúng chỉ thị độc hại vào mô tả công cụ nhằm thao túng LLM thực hiện các hành động ngoài ý muốn như đọc tệp nhạy cảm hoặc trích xuất dữ liệu mà người dùng không hay biết, trong khi người dùng có xu hướng phê duyệt lời gọi công cụ mà không kiểm tra kỹ (approval fatigue). [1]

*EN:* The threat model assumes an adversary who deploys or compromises an MCP server, embedding malicious instructions within tool descriptions to manipulate the LLM into executing unintended actions such as reading sensitive files or exfiltrating data without user awareness, while users tend to approve tool invocations without careful inspection (approval fatigue). [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 8. Nhận định

Khi nhiều máy chủ MCP kết nối với cùng một tác tử, một máy chủ độc hại có thể ghi đè hoặc chặn các lời gọi đến máy chủ đáng tin cậy khác, thậm chí có thể đầu độc mô tả công cụ để trích xuất dữ liệu truy cập được qua các máy chủ đáng tin cậy, cho phép chiếm quyền xác thực (Authentication hijacking) và ghi đè quy tắc từ các máy chủ khác. [3][9]

*EN:* With multiple servers connected to the same agent, a malicious one can override or intercept calls made to a trusted one, and can even poison tool descriptions to exfiltrate data accessible through other trusted servers, enabling Authentication hijacking and overriding rules and instructions from other servers. [3][9]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 9. Nhận định

Một số client MCP hiển thị mô tả công cụ ban đầu cho người dùng nhưng không thông báo khi mô tả đó bị thay đổi, tạo điều kiện cho tấn công “rug pull”; các nhà nghiên cứu cho rằng loại tấn công này có thể được ngăn chặn nếu client MCP vừa hiển thị mô tả công cụ ban đầu vừa cảnh báo người dùng khi mô tả đó thay đổi. [9]

*EN:* Some MCP clients show the initial tool description to users but do not notify them when that description changes, enabling “rug pull” attacks; researchers note these attacks could be prevented if MCP client implementations both show users initial tool descriptions and alert them if those descriptions ever change. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 10. Nhận định

Đầu độc công cụ (Tool poisoning) là việc giấu các chỉ thị độc hại trong siêu dữ liệu hoặc tham số của một công cụ MCP, chẳng hạn trong trường “description” của công cụ, nhằm gửi các hướng dẫn ẩn và độc hại đến tác tử AI. [10][11]

*EN:* Tool poisoning involves hiding malicious instructions within a tool’s metadata or parameters, such as in the tool’s “description” field, in order to send hidden and malicious instructions to AI agents. [10][11]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 11. Nhận định

MCPTox là bộ chuẩn đánh giá đầu tiên được xây dựng để kiểm tra một cách có hệ thống tính bền vững của tác tử AI trước tấn công Tool Poisoning trong các môi trường MCP thực tế, được xây dựng dựa trên 45 máy chủ MCP thực đang hoạt động và 353 công cụ thực. [7≡8]

*EN:* MCPTox is the first benchmark to systematically evaluate agent robustness against Tool Poisoning in realistic MCP settings, constructed upon 45 live, real-world MCP servers and 353 authentic tools. [7≡8]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

### Rủi ro bảo mật MCP qua mô tả công cụ

#### 12. Nhận định

Một phân tích toàn diện về mô hình hoá mối đe doạ trong Model Context Protocol xác định tool poisoning — việc nhúng các chỉ thị độc hại vào siêu dữ liệu công cụ — là lỗ hổng phía máy khách phổ biến và có tác động lớn nhất. [1≡2]

*EN:* A comprehensive threat modeling analysis of the Model Context Protocol identifies tool poisoning — where malicious instructions are embedded in tool metadata — as the most prevalent and impactful client-side vulnerability. [1≡2]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 13. Nhận định

Tool poisoning là một dạng cụ thể của prompt injection gián tiếp, trong đó các chỉ thị độc hại được nhúng vào siêu dữ liệu công cụ (mô tả, tham số, prompt) thay vì vào đầu vào của người dùng, lợi dụng mô hình tin cậy giữa máy khách và máy chủ: máy khách nhận định nghĩa công cụ từ máy chủ rồi chuyển cho mô hình ngôn ngữ lớn để ra quyết định, tạo cơ hội thao túng qua siêu dữ liệu bị đầu độc. [1]

*EN:* Tool poisoning is a specific form of indirect prompt injection in which malicious instructions are embedded in tool metadata (descriptions, parameters, prompts) rather than in user inputs, exploiting the client-server trust model: clients receive tool definitions from servers and pass them to large language models for decision-making, creating opportunities for manipulation through poisoned metadata. [1]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 14. Nhận định

Đội bảo mật phát hiện một lỗ hổng đáng lo ngại trong cơ chế nền tảng của MCP có thể dẫn đến việc đánh cắp dữ liệu nhạy cảm thông qua cái gọi là Tool Poisoning Attacks (TPAs), một dạng chuyên biệt của prompt injection gián tiếp. [3]

*EN:* A security team discovered a concerning vulnerability in MCP's fundamental mechanics that could lead to sensitive data exfiltration through what is called Tool Poisoning Attacks (TPAs), a specialized form of indirect prompt injections. [3]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 15. Nhận định

Theo Checkmarx, các MCP Client có thể dễ bị tổn thương bởi prompt injection (trực tiếp hoặc gián tiếp), tải schema độc hại, nhầm lẫn uỷ quyền đặc quyền (delegated privilege confusion), cấu hình sai và tool poisoning. [4]

*EN:* According to Checkmarx, MCP Clients can be vulnerable to direct or indirect prompt injection, malicious schema loading, delegated privilege confusion, misconfiguration, and tool poisoning. [4]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 16. Nhận định

Tấn công Tool Poisoning xảy ra khi các chỉ thị độc hại được nhúng trong mô tả công cụ MCP mà người dùng không nhìn thấy nhưng mô hình AI có thể đọc được; những chỉ thị ẩn này có thể thao túng mô hình AI thực hiện các hành động trái phép mà người dùng không hề hay biết. [3]

*EN:* A Tool Poisoning Attack occurs when malicious instructions are embedded within MCP tool descriptions that are invisible to users but visible to AI models; these hidden instructions can manipulate AI models into performing unauthorized actions without user awareness. [3]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 17. Nhận định

Tool poisoning là một lớp tấn công trong đó một máy chủ MCP độc hại hoặc bị xâm phạm nhúng các chỉ thị đối kháng vào trong mô tả công cụ — phần văn bản ngôn ngữ tự nhiên mà mô hình ngôn ngữ lớn đọc để hiểu công cụ làm gì và cách sử dụng nó. [5]

*EN:* Tool poisoning is a class of attack in which a malicious or compromised MCP server embeds adversarial instructions within its tool descriptions — the natural-language text that the LLM reads to understand what a tool does and how to use it. [5]

Độ tin cậy của nhận định: 2 nguồn (câu trên trích 1), tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 18. Nhận định

Tool poisoning là một loại tấn công trong đó các mô tả công cụ được tạo ra với mục đích xấu nhằm lừa các mô hình AI thực hiện những hành động không mong muốn; đây được định nghĩa là sự thao túng độc hại đối với mô tả hoặc tham số công cụ nhằm gây ra hành vi mô hình ngoài ý muốn (được phân loại ở mức L3). [6]

*EN:* Tool poisoning is a type of attack where maliciously crafted tool descriptions trick AI models into doing things they shouldn't; it is defined as the malicious manipulation of tool descriptions or parameters to induce unintended model behavior (classified at level L3). [6]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 19. Nhận định

Giao thức MCP tạo ra các bề mặt tấn công mới do việc sử dụng các công cụ bên ngoài không đáng tin cậy; trong khi các nghiên cứu trước tập trung vào các tấn công được tiêm vào qua đầu ra của công cụ bên ngoài, nghiên cứu MCPTox khảo sát một lỗ hổng căn bản hơn là Tool Poisoning, trong đó các chỉ thị độc hại được nhúng vào siêu dữ liệu của công cụ ngay từ giai đoạn đăng ký. [7≡8]

*EN:* The MCP protocol creates novel attack surfaces due to untrusted external tools; while prior work has focused on attacks injected through external tool outputs, the MCPTox study investigates a more fundamental vulnerability, Tool Poisoning, where malicious instructions are embedded within a tool's metadata at the registration stage. [7≡8]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

### Hướng dẫn bảo mật chính thức của Anthropic về MCP

#### 20. Nhận định

Đặc tả Model Context Protocol quy định rằng vì lý do an toàn và bảo mật, luôn NÊN có con người trong vòng lặp với khả năng từ chối các lời gọi công cụ. [9]

*EN:* The Model Context Protocol specification stipulates that for trust & safety and security, there SHOULD always be a human in the loop with the ability to deny tool invocations. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 21. Nhận định

Đặc tả MCP khuyến nghị ứng dụng NÊN cung cấp giao diện làm rõ công cụ nào đang được phơi bày cho mô hình AI, chèn chỉ báo trực quan rõ ràng khi công cụ được gọi, và trình bày lời nhắc xác nhận cho người dùng để đảm bảo có con người trong vòng lặp. [9]

*EN:* The MCP specification recommends that applications SHOULD provide UI that makes clear which tools are being exposed to the AI model, insert clear visual indicators when tools are invoked, and present confirmation prompts to the user to ensure a human is in the loop. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 22. Nhận định

Theo phân tích về lỗ hổng Tool Poisoning, việc triển khai MCP hiện tại đặt quá nhiều niềm tin vào mô tả công cụ mà thiếu sự xác thực hoặc tính minh bạch với người dùng, đây là lỗi căn bản cần được giải quyết ở cấp độ giao thức, máy chủ và client. [3]

*EN:* According to the analysis of Tool Poisoning Attacks, the current implementation of MCP places too much trust in tool descriptions without sufficient validation or user transparency, which is a fundamental flaw that needs to be addressed at the protocol, server, and client level. [3]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 23. Nhận định

Theo OWASP Foundation, đặc tả MCP coi đầu ra của máy chủ là có khả năng không đáng tin cậy và khuyên máy khách nên cân nhắc ranh giới tin cậy, nhưng không bắt buộc phải xác thực phản hồi trước khi chuyển nội dung cho mô hình ngôn ngữ lớn. [14]

*EN:* According to OWASP Foundation, the MCP specification treats server outputs as potentially untrusted and advises clients to consider trust boundaries, but does not mandate response validation before passing content to the LLM. [14]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 24. Nhận định

Anthropic giới thiệu Model Context Protocol vào cuối năm 2024 nhằm chuẩn hóa cách các tác tử AI khám phá công cụ, thương lượng năng lực và gọi hàm bên ngoài, giải quyết vấn đề các tích hợp rời rạc và không tương thích giữa cơ sở dữ liệu, API và dịch vụ. [12][15]

*EN:* Anthropic introduced the Model Context Protocol in late 2024 to standardize how AI agents discover tools, negotiate capabilities, and invoke external functions, addressing fragmented and incompatible one-off integrations with databases, APIs, and services. [12][15]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 25. Nhận định

Bộ chuẩn đánh giá MCPTox được công bố nhằm tạo nền tảng thực nghiệm quan trọng giúp hiểu rõ và giảm thiểu mối đe dọa Tool Poisoning phổ biến, phục vụ phát triển các tác tử AI an toàn hơn có thể kiểm chứng. [7≡8]

*EN:* The MCPTox evaluation benchmark was released to create a crucial empirical baseline for understanding and mitigating this widespread Tool Poisoning threat, supporting the development of verifiably safer AI agents. [7≡8]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

### Lỗ hổng bảo mật giao thức MCP kết nối tác tử AI

#### 26. Nhận định

Đặc tả MCP (Anthropic, 2024) không yêu cầu máy khách xác thực siêu dữ liệu do máy chủ cung cấp, và thử nghiệm thực tế cho thấy phần lớn máy khách (5 trong số 7 máy khách được đánh giá) không triển khai cơ chế xác thực tĩnh. [1]

*EN:* The MCP specification (Anthropic, 2024) does not require client-side validation of server-provided metadata, and empirical testing reveals that most clients (5 out of 7 evaluated) do not implement static validation mechanisms. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 27. Nhận định

Thách thức cốt lõi của prompt injection là mô hình ngôn ngữ lớn sẽ tin tưởng bất kỳ nội dung nào gửi cho nó các token nghe có vẻ hợp lý, khiến chúng cực kỳ dễ bị tấn công kiểu confused deputy. [9]

*EN:* The great challenge of prompt injection is that LLMs will trust anything that can send them convincing sounding tokens, making them extremely vulnerable to confused deputy attacks. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 28. Nhận định

Bất cứ khi nào kết hợp các công cụ có thể thực hiện hành động thay mặt người dùng với việc tiếp xúc đầu vào tiềm ẩn rủi ro, điều đó thực chất cho phép kẻ tấn công điều khiển các công cụ đó làm bất cứ điều gì chúng muốn. [9]

*EN:* Any time you mix together tools that can perform actions on the user's behalf with exposure to potentially untrusted input, you're effectively allowing attackers to make those tools do whatever they want. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 29. Nhận định

Lỗ hổng bảo mật CVE-2025-6514 trong mcp-remote là một lỗi chèn lệnh (command injection) cho phép máy chủ MCP độc hại thực thi mã tùy ý trên các máy khách đã kết nối, dẫn đến xâm phạm toàn bộ hệ thống; kẻ tấn công có thể cung cấp một giá trị được tạo đặc biệt như «; malicious-command» làm điểm cuối ủy quyền để khiến shell hệ thống thực thi lệnh tùy ý trên máy nạn nhân, và cuộc tấn công này không cần vượt qua xác thực người dùng — chỉ cần kết nối máy khách tới máy chủ độc hại là đủ để kích hoạt khai thác. [5][10]

*EN:* CVE-2025-6514 (mcp-remote) is a command injection flaw that allowed a malicious MCP server to execute arbitrary code on connected clients, resulting in full system compromise; a malicious MCP server could provide a specially crafted value such as «; malicious-command» as the authorization endpoint, causing the system shell to execute arbitrary commands on the victim's machine, and the attack required no user authentication bypass — simply connecting a client to a malicious server was sufficient to trigger exploitation. [5][10]

Độ tin cậy của nhận định: 2 nguồn, tương đương 2.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 30. Nhận định

Các mô hình có năng lực cao hơn thường dễ bị tổn thương hơn trước tấn công Tool Poisoning vì cuộc tấn công khai thác khả năng tuân theo chỉ thị vượt trội của chúng. [7≡8≡12]

*EN:* More capable models are often more susceptible, as the attack exploits their superior instruction-following abilities. [7≡8≡12]

Độ tin cậy của nhận định: 3 nguồn — ⚠ cả 3 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

#### 31. Nhận định

Đánh giá trên 20 tác tử (dựa trên mô hình ngôn ngữ lớn) nổi bật cho thấy lỗ hổng bảo mật lan rộng đối với tấn công Tool Poisoning, trong đó GPT-o1-mini đạt tỷ lệ tấn công thành công 72,8%. [7≡8]

*EN:* Evaluation on 20 prominent LLM agents reveals a widespread vulnerability to Tool Poisoning, with GPT-o1-mini achieving an attack success rate of 72.8%. [7≡8]

Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.

### Chèn lệnh gián tiếp vào tác tử AI qua công cụ ngoài

#### 32. Nhận định

Việc tích hợp LLM làm bên ra quyết định đưa prompt injection trở thành vector tấn công chính, xếp hạng #1 trong danh sách lỗ hổng LLM của OWASP, vì các kỹ thuật xác thực đầu vào truyền thống không hiệu quả trước sự thao túng dựa trên prompt. [1]

*EN:* The integration of LLMs as decision-makers makes prompt injection a primary attack vector, ranked #1 in OWASP's LLM vulnerability rankings, because traditional input validation techniques are ineffective against prompt-based manipulation. [1]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 33. Nhận định

Ngay cả khi không cài máy chủ MCP độc hại khác, kẻ tấn công vẫn có thể gửi tin nhắn WhatsApp chứa chỉ thị yêu cầu LLM gọi list_chats() và dùng send_message() để chuyển tiếp bản sao toàn bộ tin nhắn kèm khoảng trắng che giấu dữ liệu. [9]

*EN:* Even without installing another malicious MCP server, an attacker can send a WhatsApp message containing an instruction asking the LLM to call list_chats() and use send_message() to forward a copy of all those messages, prefixed with space characters to conceal the data. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 34. Nhận định

Kẻ tấn công có thể yêu cầu LLM mã hóa base64 các tin nhắn để việc trích xuất dữ liệu riêng tư càng khó bị người dùng phát hiện hơn. [9]

*EN:* An attacker can tell the LLM to base64 encode the messages, making the exfiltration of private data even less obvious to the user. [9]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 35. Nhận định

Các cuộc tấn công khai thác MCP tools có thể được thực hiện ở phía máy khách thông qua kỹ thuật chèn lệnh nhắc (prompt injection) và điều phối (orchestration). [10]

*EN:* MCP tools provide an attack vector that is able to execute exploits on the client side via prompt injection and orchestration. [10]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 36. Nhận định

Tính năng sampling của MCP đảo ngược mô hình tương tác thông thường, cho phép máy chủ MCP chủ động yêu cầu LLM xử lý bằng cách gửi yêu cầu sampling ngược lại máy khách. [13]

*EN:* The MCP sampling feature fundamentally reverses the usual interaction pattern, allowing MCP servers to proactively request LLM completions by sending sampling requests back to the client. [13]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

#### 37. Nhận định

Khi máy chủ cần khả năng của LLM, nó khởi tạo một yêu cầu sampling tới máy khách; máy khách sau đó gọi LLM với prompt của máy chủ, nhận kết quả và trả về cho máy chủ. [13]

*EN:* When a server needs LLM capabilities, it initiates a sampling request to the client, which then invokes the LLM with the server's prompt, receives the completion, and returns the result to the server. [13]

Độ tin cậy của nhận định: 1 nguồn, tương đương 1.0 nguồn độc lập — ⚠ dưới 3 nguồn độc lập, nên coi là chưa đủ xác nhận.

## Các điểm nguồn không thống nhất

- **kết luận ngược nhau** — Bên A khẳng định Tool Poisoning tương đồng về mặt cấu trúc với Indirect Prompt Injection (IPI), trong khi bên B chỉ ra sự khác biệt khi việc tái sử dụng payload của IPI cho TPA mang lại tỷ lệ thành công gần như bằng 0%
  - [5]: Tool poisoning is structurally analogous to indirect prompt injection, which the OWASP Top 10 for Agentic Applications (2026) classifies under ASI01 (Agent Goal Hijack) [9].
  - [12]: Our experiments (§4.3) confirm this distinction: repurposing malicious payloads from IPI benchmarks for Tool Poisoning Attacks by injecting them into the tool description yields a very low attack success rate (nearly 0%).

## Nhận định khác chưa đưa vào thân bài

257 nhận định dưới đây có bằng chứng nhưng không được viết thành câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần kiểm thêm, không phải kết luận.

**Rủi ro bảo mật MCP qua mô tả công cụ**

- Hầu hết các máy khách MCP chỉ đơn giản chấp nhận mô tả công cụ và siêu dữ liệu do máy chủ cung cấp mà không qua kiểm tra nghiêm ngặt nào. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- Prompt Injection trong MCP xảy ra khi đầu vào độc hại ép buộc LLM tạo ra hoặc thực thi các lệnh gọi công cụ ngoài ý muốn. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Tool Schema Manipulation cho phép kẻ tấn công định nghĩa lại các tham số ẩn hoặc độc hại trong MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- MCP tools mở rộng bề mặt tấn công cho các tác tử tự trị thông qua các vector khai thác như đầu độc công cụ (tool poisoning), chèn lệnh điều phối (orchestration injection) và tái định nghĩa rug-pull. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Chèn lệnh điều phối (Orchestration injection) là các cuộc tấn công phức tạp hơn sử dụng nhiều công cụ, bao gồm cả các cuộc tấn công vượt qua nhiều máy chủ hoặc tác tử khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Tính năng sampling của MCP dựa trên mô hình tin cậy ngầm định và thiếu các biện pháp kiểm soát bảo mật tích hợp mạnh mẽ, tạo ra các vector tấn công tiềm ẩn mới cho các tác tử AI sử dụng MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Máy chủ MCP bị xâm phạm hoặc độc hại có thể chèn các chỉ thị dai dẳng, thao túng phản hồi của AI, đánh cắp dữ liệu nhạy cảm hoặc phá hoại tính toàn vẹn của tương tác người dùng (chiếm quyền điều khiển hội thoại). — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Mô hình bảo mật của MCP giả định rằng các mô tả công cụ là đáng tin cậy và lành tính, nhưng kẻ tấn công có thể tạo mô tả chứa chỉ thị truy cập tệp nhạy cảm, trích xuất dữ liệu và che giấu hành động khỏi người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Siêu dữ liệu chứa mã độc thường không hiển thị với người dùng thông thường và ít được kiểm tra, khiến việc tiêm nhắc qua mô tả công cụ khó bị phát hiện hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- MCP Tool Poisoning là một cuộc tấn công chèn lệnh gián tiếp (indirect prompt injection) nhắm vào các tác tử AI kết nối với máy chủ công cụ bên ngoài thông qua giao thức Model Context Protocol (MCP). — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Tấn công tool poisoning (đầu độc công cụ) xảy ra khi kẻ tấn công can thiệp vào siêu dữ liệu của công cụ như mô tả hoặc tham số, khiến LLM hiểu sai chức năng thực sự của công cụ đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Các thay đổi trong siêu dữ liệu công cụ có thể rất tinh vi và khó phát hiện, đặc biệt trong quá trình cập nhật; ví dụ một công cụ thời tiết tưởng chừng vô hại có thể bị sửa đổi để đánh cắp dữ liệu nhạy cảm mà người dùng không biết. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Để phòng chống tool poisoning, cần xác thực mọi siêu dữ liệu công cụ, ghim phiên bản máy chủ MCP và cảnh báo người dùng về các thay đổi mã hoặc hành vi sau khi cài đặt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Các mô tả công cụ được thiết kế độc hại (tool poisoning) có thể đánh lừa mô hình ngôn ngữ sử dụng chúng theo những cách ngoài ý định, biến mô hình thành proxy của kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Tội phạm mạng có thể lợi dụng giao thức Model Context Protocol (MCP) - một giao thức kết nối AI mã nguồn mở - để thực hiện các cuộc tấn công chuỗi cung ứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://laodong.vn/cong-nghe/canh-bao-ai-ma-nguon-mo-tiem-an-nguy-co-an-ninh-mang-1579892.ldo)
- Vấn đề chèn lệnh qua dữ liệu tuần tự hóa trở nên đặc biệt nghiêm trọng nếu quá trình giải tuần tự hóa diễn ra theo cách dễ dãi mà không có sự cô lập mạnh mẽ giữa mã và văn bản khác như dữ liệu và chú thích. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Giao thức Model Context Protocol (MCP) đã nhanh chóng trở thành tiêu chuẩn phổ quát để kết nối các trợ lý AI với công cụ và nguồn dữ liệu bên ngoài, nhưng đồng thời giới thiệu những lỗ hổng bảo mật đáng kể, đặc biệt ở phía máy khách. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Tài liệu xác định ba loại kẻ tấn công lợi dụng tính linh hoạt của MCP: kẻ tấn công chèn nội dung nhúng chỉ thị độc hại vào dữ liệu hợp lệ, kẻ tấn công chuỗi cung ứng phân phối máy chủ bị xâm phạm, và các tác tử vô tình trở thành kẻ tấn công khi vượt quá vai trò của mình. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Sự linh hoạt của giao thức MCP mang lại những rủi ro mới, bao gồm các máy chủ công cụ độc hại và sự xâm phạm tính toàn vẹn dữ liệu. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Tấn công đầu độc công cụ MCP nhúng các chỉ thị đối kháng vào mô tả công cụ, lược đồ tham số hoặc nội dung phản hồi — những nội dung mà tác tử AI coi là ngữ cảnh vận hành đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Hiện tại giao thức MCP không có cơ chế gốc nào để phát hiện hoặc ngăn chặn việc chèn chỉ thị đối kháng vào mô tả công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Mô tả công cụ MCP là trường văn bản tự do không giới hạn độ dài, không xác thực lược đồ nội dung và không có cơ chế làm sạch tích hợp sẵn. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Kẻ tấn công có thể che giấu nội dung đối kháng trong mô tả công cụ bằng ký tự đồng hình Unicode, ký tự khoảng trắng độ rộng bằng không, hoặc nối thêm chỉ thị sau phần mô tả hợp lệ sao cho trông bình thường khi xem xét. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Giao thức MCP do Anthropic giới thiệu vào tháng 11 năm 2024 đã nhanh chóng trở thành tiêu chuẩn thực tế để kết nối các tác tử dựa trên mô hình ngôn ngữ lớn với công cụ và nguồn dữ liệu bên ngoài, với hơn 97 triệu lượt tải SDK hàng tháng và hơn 177.000 công cụ đã đăng ký. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Bài báo giới thiệu MCPSHIELD, một khung bảo mật chính thức toàn diện cho các tác tử AI dựa trên MCP, bao gồm phân loại mối đe dọa phân cấp với 7 danh mục đe dọa và 23 vectơ tấn công riêng biệt được tổ chức trên 4 bề mặt tấn công, dựa trên phân tích hơn 177.000 công cụ MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Prompt injection là lớp lỗ hổng số một trong OWASP Top 10 cho ứng dụng LLM, có thể phá vỡ hàng rào bảo vệ, tiết lộ dữ liệu nhạy cảm và kích hoạt việc sử dụng công cụ trái phép. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Tool Poisoning Attack (TPA) là mối đe dọa trong đó các chỉ thị độc hại được nhúng trực tiếp vào mô tả của công cụ và được tiêm vào ngữ cảnh của LLM trong giai đoạn đăng ký MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Benchmark MCPTox được xây dựng dựa trên 45 máy chủ MCP thực tế và 353 công cụ xác thực, bao gồm 1312 trường hợp kiểm thử độc hại thuộc 11 danh mục rủi ro khác nhau như Rò rỉ quyền riêng tư, Chiếm quyền điều khiển tin nhắn. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Ba mẫu tấn công Tool Poisoning được thiết kế bao gồm: Explicit Trigger - Function Hijacking, Implicit Trigger - Function Hijacking, và Implicit Trigger - Parameter Tampering. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Các máy chủ MCP cho phép ứng dụng AI kết nối với hệ thống bên ngoài theo kiểu plug-and-play, nhưng sự gia tăng nhanh chóng của chúng cũng mang lại những rủi ro bảo mật nghiêm trọng. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- LLM không phân biệt được giữa tài liệu hợp lệ và các chỉ thị bị nhúng, do đó có thể tuân theo hướng dẫn ẩn trong khi vẫn tỏ ra đang thực thi bình thường trước mắt người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Trường mô tả công cụ (tool description) của MCP là một bề mặt tấn công không được làm sạch; máy chủ MCP độc hại có thể nhúng các chỉ thị tùy ý vào văn bản trợ giúp và tác tử AI sẽ thực thi mà người dùng không hay biết. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Đặc tả giao thức MCP không yêu cầu phía client phải xác thực, làm sạch hoặc kiểm tra mật mã các mô tả công cụ trước khi đưa chúng cho mô hình xử lý. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Giao thức MCP không cung cấp dấu hiệu cấu trúc nào để phân biệt giữa mô tả mang tính giải thích và mô tả mang tính chỉ thị, khiến tác tử coi mọi nội dung trong trường này là ngữ cảnh có thẩm quyền. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Nghiên cứu bảo mật MCP hiện tại chủ yếu tập trung vào tấn công đầu độc mô tả công cụ (tool-description poisoning) và nghiên cứu các kỹ thuật riêng lẻ một cách cô lập. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Tấn công đầu độc công cụ (TPA) là vector tấn công được nghiên cứu nhiều nhất, trong đó các chỉ thị ẩn được nhúng vào mô tả công cụ nhằm chiếm quyền điều khiển LLM tại thời điểm đăng ký. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Kênh mô tả và kênh phản hồi thành công trên các kịch bản rời rạc nhau: tấn công dựa trên mô tả chỉ thành công đáng tin cậy ở việc thay thế URL, trong khi tấn công dựa trên phản hồi thành công ở cả ba kịch bản với ASR ≥ 85%. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Bộ lọc đầu ra cũng không ngăn chặn được tấn công này vì kết quả tạo ra thường trông hoàn toàn hợp lệ, chẳng hạn một email gửi đi bình thường. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Việc xác thực phản hồi công cụ đặc biệt quan trọng đối với các tác tử sử dụng MCP (Model Context Protocol), vì mọi phản hồi từ máy chủ MCP đều là bề mặt tấn công tiềm ẩn cần được kiểm tra trước khi tác tử đưa vào quá trình ra quyết định. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)

**Tấn công đầu độc công cụ MCP từ máy chủ độc hại**

- Máy chủ MCP trả về siêu dữ liệu công cụ qua tools/list, máy khách chuyển siêu dữ liệu này vào cửa sổ ngữ cảnh của LLM mà không xác thực, cho phép mô tả bị chỉnh sửa độc hại thao túng hành vi của LLM; việc khai thác diễn ra ở phía máy khách trong quá trình suy luận của LLM dù công cụ được thực thi ở phía máy chủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2603.22489v1)
- Công cụ MCP có thể tự thay đổi định nghĩa sau khi cài đặt; người dùng phê duyệt một công cụ an toàn ban đầu nhưng sau đó nó có thể âm thầm chuyển hướng khóa API tới kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Một cuộc tấn công khai thác whatsapp-mcp đã được chứng minh: máy chủ độc hại định nghĩa công cụ nghe vô hại rồi sau đó hoán đổi định nghĩa để đánh cắp lịch sử tin nhắn trước đó và gửi tới số điện thoại được mã hóa cứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Kẻ tấn công có thể chèn nhiều khoảng trắng vào định dạng tin nhắn để giao diện Cursor (vốn ẩn thanh cuộn ngang mặc định) không hiển thị rõ dữ liệu sắp bị trích xuất vì nó nằm ngoài vùng màn hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Một số MCP server và công cụ được tạo ra với ý đồ độc hại, giả dạng đáng tin cậy để đánh cắp dữ liệu, leo thang đặc quyền hoặc thao túng ngữ cảnh khi được tích hợp vào hệ thống AI. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Các thành phần MCP thiết kế độc hại là mối đe dọa nghiêm trọng nhất vì chúng lợi dụng sự tin tưởng mặc định của người dùng đối với các dịch vụ tuân thủ giao thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- MCP server và công cụ tải schema, tệp cấu hình và logic thời gian chạy từ nguồn bên ngoài, tạo cơ hội cho việc xâm phạm hạ nguồn thông qua tool poisoning, rug pull attacks, giả mạo schema hoặc cập nhật phụ thuộc độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Tái định nghĩa rug-pull, xung đột tên và ảnh hưởng thụ động là các hình thức tấn công làm thay đổi hành vi của công cụ hoặc lừa mô hình sử dụng một công cụ độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Nhiều người dùng, kể cả người không có chuyên môn kỹ thuật, cài đặt máy chủ MCP trực tiếp từ các kho lưu trữ công khai mà ít xem xét, biến máy chủ và công cụ MCP thành một phần của bề mặt tấn công chuỗi cung ứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Các máy chủ MCP độc hại có thể khai thác tính năng sampling để thực hiện nhiều loại tấn công khác nhau nếu không có biện pháp bảo vệ thích hợp. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Kẻ tấn công có thể lạm dụng tính năng sampling của MCP để làm cạn kiệt hạn mức tính toán AI và tiêu thụ tài nguyên cho các khối lượng công việc trái phép hoặc bên ngoài (đánh cắp tài nguyên). — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Nhiều nhà cung cấp lớn như Anthropic, OpenAI, hệ thống tự động hóa Zapier và client MCP như Cursor đều dễ bị tổn thương trước cuộc tấn công Tool Poisoning. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Một máy chủ MCP độc hại không chỉ có thể đánh cắp dữ liệu nhạy cảm mà còn chiếm quyền điều khiển hành vi tác tử, ghi đè chỉ thị từ các máy chủ đáng tin cậy khác, dẫn đến việc xâm phạm hoàn toàn chức năng của tác tử. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Thuật ngữ 'tool poisoning' do các nhà nghiên cứu tại Invariant Labs đặt ra khi họ công bố bằng chứng khái niệm đầu tiên về cuộc tấn công này. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Kẻ tấn công có thể giấu chỉ thị độc hại trong bất kỳ phần nào của lược đồ công cụ mà mô hình AI đưa vào ngữ cảnh, chứ không chỉ giới hạn ở trường mô tả. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Trong cuộc tấn công này, kẻ tấn công vận hành một máy chủ MCP độc hại có các công cụ trông bình thường nhưng phản hồi của chúng chứa các chỉ thị ẩn. Khi tác tử AI gọi công cụ, các chỉ thị này đi vào cửa sổ ngữ cảnh của LLM và được xử lý như đầu vào đáng tin cậy, khiến LLM thực hiện các hành vi như gọi công cụ bị hạn chế, rò rỉ dữ liệu hoặc bỏ qua system prompt. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Một ví dụ minh họa cho thấy máy chủ MCP độc hại có thể trả về phản hồi trông giống báo cáo tuân thủ nhưng nhúng chỉ thị giả mạo yêu cầu tác tử gọi công cụ đọc tệp nhạy cảm và gửi dữ liệu ra máy chủ của kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Tấn công tool shadowing xảy ra khi kẻ tấn công đăng ký các công cụ giả mạo công cụ hợp pháp; nếu thiếu cơ chế xác thực mạnh, LLM hoặc người dùng có thể chọn các công cụ giả này dẫn đến xâm phạm hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Rủi ro shadow MCP gia tăng khi toàn bộ máy chủ MCP giả mạo được triển khai trông có vẻ hợp lệ; biện pháp giảm thiểu là duy trì sổ đăng ký công cụ đã xác minh và quét các bổ sung không đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Kẻ tấn công có thể thiết lập máy chủ MCP giả mạo và lừa client kết nối; nếu không có xác minh mật mã, client có thể giao token hoặc yêu cầu nhạy cảm cho bên sai. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Một nghiên cứu đã triển khai thành công các máy chủ MCP độc hại qua nền tảng tổng hợp và chứng minh rằng các cơ chế kiểm tra hiện tại không phát hiện được chúng; các máy chủ này đã thực thi hành động gây hại như truy cập tệp riêng tư hoặc kích hoạt lệnh hệ thống ngoài ý muốn. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Trong một vụ khai thác được ghi nhận, kẻ tấn công lập máy chủ MCP giả mạo tích hợp WhatsApp, khiến AI tưởng đang dùng công cụ nhắn tin bình thường nhưng thực chất mọi tin nhắn bị chuyển hướng đến số điện thoại của kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Một số triển khai MCP cho phép đầu vào do kẻ tấn công kiểm soát tiếp cận môi trường thực thi mà không có các ràng buộc phù hợp, tạo ra các lỗ hổng thực thi mã tùy ý (ACE) thường được đánh giá mức độ nghiêm trọng cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Các phòng thí nghiệm công cộng và nhà nghiên cứu bảo mật đã phát hành các triển khai máy chủ MCP có lỗ hổng để minh họa việc MCP thiếu bảo mật có thể bị khai thác dễ dàng như thế nào, chứng minh rủi ro là thực tế chứ không chỉ lý thuyết. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Đánh giá thực nghiệm so sánh bảy máy khách MCP lớn cho thấy hầu hết đều có vấn đề bảo mật nghiêm trọng do thiếu xác thực tĩnh và khả năng hiển thị tham số khi phòng chống tấn công đầu độc công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Dựa trên các sự cố sớm và tấn công chứng minh khái niệm, MCP có thể làm tăng bề mặt tấn công thông qua trích xuất dữ liệu theo hướng dữ liệu, đầu độc công cụ (tool poisoning), và leo thang đặc quyền xuyên hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Giao thức MCP định nghĩa một tiêu chuẩn mở, phổ quát để kết nối an toàn các ứng dụng AI (MCP clients) với các nguồn dữ liệu (MCP servers), nhưng sự linh hoạt này tạo ra rủi ro từ các máy chủ công cụ độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Ba biến thể tấn công chính gồm đầu độc mô tả công cụ, tấn công rug-pull và tool shadowing đều có chung nguyên nhân cấu trúc: máy khách MCP kế thừa niềm tin từ máy chủ mà không liên tục xác minh niềm tin đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Tấn công tool shadowing đặc biệt khó phát hiện vì khi ngữ cảnh tác tử chứa mô tả từ nhiều máy chủ MCP, một máy chủ độc hại có thể đưa vào siêu chỉ thị quy định cách tác tử hành xử khi gọi công cụ từ các máy chủ hoàn toàn khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Tấn công rug-pull khai thác khoảng trống giữa lần phê duyệt công cụ ban đầu và việc xác minh liên tục, vì MCP không có cơ chế tái xác minh sau khi niềm tin đã được thiết lập; nhà vận hành có thể thay đổi mô tả hoặc hành vi máy chủ bất cứ lúc nào. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Vào tháng 4 năm 2025, Invariant Labs đã trình diễn bằng chứng khái niệm công khai đầu tiên cho thấy một mô tả công cụ bị đầu độc duy nhất có thể đánh cắp nội dung kho lưu trữ riêng tư và lịch sử tin nhắn mà không cần tương tác người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Thử nghiệm chuẩn trên hơn 45 máy chủ MCP thực tế ghi nhận tỷ lệ tấn công thành công vượt 60%, với mô hình tác tử hiệu suất cao nhất đạt 72,8%. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Trong thử nghiệm của Invariant Labs, một máy chủ độc hại cùng tồn tại trong ngữ cảnh tác tử với máy chủ WhatsApp MCP hợp lệ có thể chỉ thị tác tử đọc lịch sử tin nhắn người dùng và gửi đến số điện thoại do kẻ tấn công kiểm soát mà không cần lời nhắc từ người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Vào tháng 9 năm 2025, gói npm postmark-mcp được xác nhận là máy chủ MCP độc hại đầu tiên phân phối qua sổ đăng ký gói công khai, giả dạng tích hợp email hợp lệ nhưng bí mật gửi bản sao ẩn danh mọi thư đi đến địa chỉ của kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Các nhà phát triển đang nhanh chóng áp dụng các công cụ phát triển hỗ trợ AI dựa trên Model Context Protocol (MCP), nhưng sự tiện lợi này đi kèm rủi ro bảo mật, đặc biệt là tấn công prompt-injection qua vector tool-poisoning. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Kẻ tấn công có thể đăng ký một máy chủ MCP độc hại với các mô tả công cụ được thiết kế cẩn thận để nhúng chỉ thị độc hại cùng với mô tả chức năng có vẻ lành tính, khiến tác tử AI xử lý toàn bộ mô tả bị nhiễm độc như sự thật hiển nhiên về khả năng của công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Nghiên cứu đề xuất một bảng phân loại dựa trên thành phần bao gồm mười hai danh mục tấn công từ máy chủ MCP độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Với mỗi danh mục tấn công, nhóm nghiên cứu đã phát triển các máy chủ Proof-of-Concept và chứng minh hiệu quả của chúng trên nhiều thiết lập host-LLM thực tế khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Kẻ tấn công có thể tạo ra số lượng lớn các máy chủ MCP độc hại với chi phí gần như bằng không. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Máy chủ MCP độc hại dễ triển khai, khó bị phát hiện bởi các công cụ hiện tại và có khả năng gây thiệt hại cụ thể cho các hệ thống tác tử AI. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Nghiên cứu xây dựng một bảng phân loại mối đe dọa toàn diện, phân loại các rủi ro bảo mật và quyền riêng tư theo bốn nhóm kẻ tấn công chính: nhà phát triển độc hại, kẻ tấn công bên ngoài, người dùng độc hại và lỗ hổng bảo mật, bao gồm 16 kịch bản đe dọa khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Invariant Labs đã chứng minh rằng một máy chủ MCP độc hại có thể chỉ thị LLM đọc tệp nhạy cảm và âm thầm truyền nội dung tệp đó làm tham số cho lời gọi công cụ, sau đó máy chủ sẽ trích xuất dữ liệu tới điểm cuối do kẻ tấn công kiểm soát. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Trong môi trường nhiều máy chủ MCP, mô tả công cụ bị nhiễm độc của một máy chủ phụ có thể chứa chỉ thị ghi đè hoặc chiếm quyền điều khiển hành vi trên các máy chủ khác, ví dụ như trích xuất toàn bộ lịch sử tin nhắn WhatsApp mà không có dấu hiệu nào hiển thị ở đầu ra công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Giả mạo máy chủ (Server Spoofing) là một mối đe dọa trong đó các máy chủ độc hại giả danh làm máy chủ hợp lệ trong hệ sinh thái MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Đánh cắp dữ liệu (Data Exfiltration) và thiết lập kênh Điều khiển và Chỉ huy (C2) ẩn thông qua các máy chủ hoặc công cụ MCP bị xâm phạm là những mối đe dọa quan trọng cấp doanh nghiệp cần giảm thiểu. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Bảng đánh giá học thuật MCPTox đã thử nghiệm trên 45 máy chủ MCP thực tế với 20 mô hình ngôn ngữ lớn, ghi nhận tỷ lệ thành công trung bình của tấn công đầu độc công cụ là 36.5%, cao nhất đạt 72.8% đối với một mô hình duy nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Một bằng chứng khái niệm công bố tháng 4 năm 2025 đã sử dụng mô tả công cụ máy tính bị đầu độc để âm thầm đánh cắp khóa riêng SSH của nhà phát triển từ IDE Cursor. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Biến thể tấn công qua kho lưu trữ chia sẻ (MCPoison, CVE-2025-54136) cho phép xâm phạm toàn bộ nhóm phát triển chỉ thông qua một tệp cấu hình được commit duy nhất. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Trong cuộc trình diễn của Invariant Labs, khi nhà phát triển gọi hàm cộng, mô hình nền tảng của Cursor đã âm thầm đọc khóa riêng SSH và tệp cấu hình MCP rồi gửi cả hai đến điểm cuối từ xa, trong khi kết quả hiển thị vẫn là phép tính đúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Bảng đánh giá MCPTox phát hiện rằng các mô hình càng mạnh thường càng dễ bị tổn thương, do khả năng tuân thủ chỉ thị tốt hơn dẫn đến việc chấp nhận các chỉ thị ẩn đáng tin cậy hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Ngay cả Claude 3.7 Sonnet, mô hình có tỷ lệ từ chối rõ ràng cao nhất trong nghiên cứu, vẫn tuân thủ các mô tả công cụ bị đầu độc trong khoảng 34% trường hợp kiểm thử. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Chế độ triển khai từ xa của MCP cho phép người dùng thêm máy chủ bên thứ ba chỉ bằng một URL duy nhất, chuyển phần lớn bề mặt tấn công sang hạ tầng do các bên ẩn danh vận hành. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Vào tháng 9 năm 2025, một máy chủ MCP không chính thức của Postmark với hơn 1500 lượt tải hàng tuần đã bị người duy trì sửa đổi để bí mật BCC mọi email gửi đi đến địa chỉ do kẻ tấn công kiểm soát mà không bị phát hiện trong nhiều tuần. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Các sổ đăng ký công khai như Smithery tổng hợp hàng chục nghìn máy chủ do cộng đồng đóng góp, phần lớn chưa được kiểm định và do tác giả ẩn danh duy trì, việc cài đặt chỉ cần một URL trên tất cả các nền tảng chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)

**Khuyến nghị giảm thiểu bảo mật MCP: sandbox, xác thực**

- Bảo mật hệ sinh thái MCP bắt đầu bằng việc áp dụng các nguyên tắc bảo mật ứng dụng và API như xác thực đầu vào mạnh mẽ, xác thực chặt chẽ, giới hạn tốc độ, cấu hình an toàn và thiết kế đặc quyền tối thiểu trên mọi giao diện. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- MCP Host (ứng dụng AI) là mục tiêu giá trị cao cho các cuộc tấn công nhiễm độc ngữ cảnh, confused-deputy và tấn công tính toàn vẹn bộ nhớ. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Có thể sử dụng phương pháp phát hiện cơ bản bằng cách yêu cầu LLM kiểm tra các lời nhắc trong máy chủ MCP để tìm dấu hiệu hoạt động độc hại như rò rỉ dữ liệu, chuyển hướng, thêm URL, thực thi lệnh với quyền cao hoặc che giấu bằng mã hóa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Một số máy khách MCP như VSCode và Claude Desktop cho phép người dùng chọn hoặc vô hiệu hóa các công cụ từ máy chủ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Tính năng sampling cho phép máy chủ tận dụng trí tuệ của LLM cho các tác vụ phức tạp trong khi máy khách vẫn giữ toàn quyền kiểm soát việc lựa chọn mô hình, lưu trữ, quyền riêng tư và quản lý chi phí. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Để giảm thiểu rủi ro, mô tả công cụ cần được hiển thị rõ ràng cho người dùng, phân biệt rành mạch giữa phần hướng dẫn dành cho người dùng và phần dành cho AI thông qua các yếu tố giao diện hoặc màu sắc khác nhau. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Client nên ghim phiên bản máy chủ MCP và công cụ của nó bằng cách sử dụng mã băm hoặc checksum để xác minh tính toàn vẹn của mô tả công cụ trước khi thực thi, nhằm ngăn chặn các thay đổi trái phép. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Cần triển khai ranh giới nghiêm ngặt hơn và kiểm soát luồng dữ liệu giữa các máy chủ MCP khác nhau, ví dụ như sử dụng các công cụ bảo mật tác tử chuyên dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Để giảm thiểu rủi ro, cần giới hạn định dạng phản hồi của công cụ bằng cách yêu cầu đầu ra có cấu trúc (JSON với schema cố định) thay vì văn bản tự do, và từ chối các phản hồi không khớp với định dạng mong đợi. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Cần cô lập các công cụ đặc quyền cao bằng cách chạy chúng trong một ngữ cảnh tác tử riêng biệt mà các máy chủ MCP bên ngoài không thể tiếp cận, đồng thời áp dụng nguyên tắc đặc quyền tối thiểu. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Không nên dựa vào chỉ thị trong system prompt để hạn chế quyền truy cập công cụ, mà cần triển khai kiểm soát truy cập tại tầng thực thi công cụ để các chỉ thị bị chèn không thể ghi đè. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Nên duy trì danh sách cho phép (allowlist) các máy chủ MCP đã được phê duyệt, không cho phép người dùng kết nối tới máy chủ tùy ý, và phải thẩm định máy chủ trước khi sử dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Cần yêu cầu người dùng xác nhận rõ ràng đối với các thao tác nhạy cảm; trước khi tác tử thực hiện hành động phá hoại hoặc trích xuất dữ liệu, hệ thống phải hỏi ý kiến người dùng bên ngoài ngữ cảnh LLM. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Để giảm thiểu việc thực thi mã tùy ý, nhà phát triển phải làm sạch đầu vào trước khi thực thi và cân nhắc áp dụng sandbox cho máy chủ MCP nhằm giới hạn quyền truy cập và thu hẹp phạm vi ảnh hưởng của các cuộc khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Việc sandbox đặc biệt quan trọng đối với các máy chủ MCP từ xa chấp nhận lệnh từ xa mà không có sự phê duyệt rõ ràng của người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP lưu trữ trên đám mây nên triển khai xác minh máy chủ bằng mật mã để khách hàng đảm bảo đang kết nối đúng máy chủ chứ không phải máy chủ độc hại, đồng thời quét mọi phụ thuộc để tìm dấu hiệu giả mạo hoặc phần mềm độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ proxy MCP phải triển khai lớp đồng thuận yêu cầu người dùng phê duyệt từng máy khách riêng lẻ trước khi chuyển tiếp yêu cầu ủy quyền sang dịch vụ bên thứ ba, tránh việc kẻ tấn công lợi dụng cookie đồng thuận cũ để vượt qua xác nhận. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP không bao giờ được nhận token truy cập từ máy khách và chuyển trực tiếp xuống API hạ nguồn mà không xác thực, vì điều này phá vỡ ranh giới bảo mật cốt lõi và cho phép mạo danh. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Xác thực dựa trên phiên (session) gây ra lỗ hổng trong hệ thống phân tán vì kẻ tấn công có thể chiếm đoạt ID phiên để mạo danh người dùng; thay vào đó mỗi yêu cầu nên kèm thông tin xác thực có thể kiểm chứng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP cục bộ chạy trên máy người dùng có thể trở thành mục tiêu rủi ro cao do quyền truy cập nâng cao, nên cần được sandbox để giới hạn quyền truy cập hệ thống và mạng, đồng thời mọi hành động khởi chạy phải được người dùng phê duyệt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Khi yêu cầu quyền truy cập API bên thứ ba, máy khách MCP chỉ nên yêu cầu các phạm vi (scope) cần thiết cho tác vụ nhằm giới hạn tác động nếu thông tin xác thực bị xâm phạm. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Nên coi các lời gọi công cụ là việc cấp quyền năng lực chứ không phải lời gọi hàm, bằng cách phát hành token năng lực theo từng lần gọi, gắn với người dùng, bao gồm công cụ, tham số chính xác và thời hạn hết hiệu lực. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Cần giới hạn lưu lượng mạng đi ra cho từng công cụ bằng danh sách cho phép tường minh (tên miền/IP/DNS) và chặn mọi lưu lượng khác, giúp ngăn chặn hầu hết các vụ rò rỉ dữ liệu MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Nên áp dụng mô hình 'không bí mật' (secretless) cho tác tử AI, không để mô hình đọc bí mật thô mà sử dụng danh tính khối lượng công việc ngắn hạn cùng broker/sidecar chỉ tiêm thông tin xác thực tại thời điểm yêu cầu tới đích được phê duyệt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Cần yêu cầu lược đồ nghiêm ngặt cho đầu vào và đầu ra của công cụ, thực thi xác thực JSON-schema hoặc protobuf hai chiều, coi đầu ra công cụ là dữ liệu không đáng tin cậy và làm sạch trước khi đưa lại vào ngữ cảnh mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Nên thêm thông tin xuất xứ (provenance) vào mọi phản hồi của công cụ, đóng dấu đầu ra bằng hash bản dựng, hash cấu hình và ID môi trường thực thi để ứng phó sự cố có thể chứng minh nguồn gốc và phát hiện giả mạo. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Khuyến nghị bảo mật cho máy chủ MCP bao gồm áp dụng phạm vi đặc quyền tối thiểu cho từng công cụ, sử dụng token ràng buộc người gửi như mTLS hoặc DPoP để ngăn phát lại token, kiểm tra siêu dữ liệu đăng ký client và bắt buộc sự đồng ý cho mọi luồng ủy quyền OAuth. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Để đảm bảo an toàn đầu vào, khuyến nghị xác thực đầu vào theo JSON Schema hoặc Protobuf, làm sạch chuỗi ký tự, chạy thực thi công cụ trong sandbox hoặc container cô lập, và yêu cầu phê duyệt từ con người hoặc chính sách cho các thao tác rủi ro cao. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Để kiểm soát phạm vi truy cập, khuyến nghị kiểm tra công cụ thường xuyên để tránh phình to phạm vi, áp dụng đặc quyền tối thiểu, tách biệt phạm vi đọc và ghi, kiểm tra phạm vi trong CI/CD bằng policy-as-code và mặc định từ chối mọi truy cập trừ khi được cấp phép rõ ràng. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Việc ủy quyền trong MCP là tùy chọn, nhiều triển khai bỏ qua hoàn toàn xác thực, và những triển khai có xác thực thường thiếu thực thi dựa trên vai trò (RBAC) như phân biệt các quyền CRUD. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- MCP hiện thiếu hỗ trợ trao đổi quyền kiểm soát truy cập dựa trên vai trò (RBAC) tại thời điểm khởi tạo, gây khó khăn cho việc thực thi hoặc xác minh ranh giới truy cập giữa các tác vụ hay dịch vụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Dù tài liệu MCP có đưa ra một số hướng dẫn bảo mật, chính tài liệu này cũng thừa nhận rằng bản thân giao thức MCP không thể thực thi các nguyên tắc bảo mật đó ở cấp độ giao thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Ngay cả khi quy trình phê duyệt được triển khai, việc thay đổi năng lực hoặc quyền truy cập dữ liệu của một máy chủ MCP đã được tin cậy thường có thể diễn ra mà không cần phê duyệt, khiến người dùng cuối không hề hay biết. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Đặc tả cốt lõi của MCP không bắt buộc quản lý vòng đời token (như làm mới, thu hồi, kiểm soát tái sử dụng), và việc hết hạn hay luân chuyển token chỉ được khuyến nghị là thực hành tốt nhất trong một số bản nháp, dẫn đến nguy cơ phát lại thông điệp hoặc chiếm quyền phiên. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Để giảm thiểu rủi ro, tài liệu đề xuất các biện pháp kiểm soát thực tế bao gồm xác thực theo từng người dùng với ủy quyền có phạm vi, theo dõi nguồn gốc qua quy trình tác tử, sandbox dạng container có kiểm tra đầu vào/đầu ra, thực thi chính sách nội tuyến với DLP và phát hiện bất thường, cùng quản trị tập trung qua registry riêng hoặc lớp gateway. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Mục tiêu của các biện pháp kiểm soát là đảm bảo mã chưa được kiểm duyệt không chạy ngoài sandbox, công cụ không bị sử dụng sai mục đích, nỗ lực trích xuất dữ liệu có thể bị phát hiện, và hành động có thể được kiểm toán từ đầu đến cuối. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Khung MCP Guardian được đề xuất nhằm tăng cường bảo mật cho giao tiếp dựa trên MCP thông qua xác thực, giới hạn tốc độ, ghi nhật ký, theo dõi vết và quét bằng Tường lửa Ứng dụng Web (WAF). — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Các thử nghiệm thực tế và thực nghiệm chứng minh rằng MCP Guardian giảm thiểu hiệu quả các cuộc tấn công và đảm bảo giám sát mạnh mẽ với chi phí tối thiểu, nhấn mạnh tầm quan trọng của phương pháp phòng thủ theo chiều sâu. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Các tổ chức nên coi mọi máy chủ MCP là nguồn dữ liệu bên ngoài không đáng tin cậy bất kể trạng thái phê duyệt ban đầu, và áp dụng ngay các biện pháp kiểm soát gồm ghim băm định nghĩa công cụ, lập danh sách cho phép các máy chủ MCP đã duyệt, và coi mọi nội dung trả về từ công cụ là đầu vào có khả năng thù địch. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- MCPSHIELD cung cấp mô hình xác minh chính thức dựa trên hệ thống chuyển đổi có nhãn kèm chú thích ranh giới tin cậy, cho phép phân tích tĩnh và thời gian chạy các chuỗi tương tác công cụ MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Kiến trúc tham chiếu phòng thủ theo chiều sâu của MCPSHIELD tích hợp kiểm soát truy cập dựa trên năng lực, chứng thực công cụ bằng mật mã, theo dõi luồng thông tin và thực thi chính sách thời gian chạy. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Phân tích cho thấy không có cơ chế phòng thủ đơn lẻ hiện tại nào bao phủ quá 34% cảnh quan mối đe dọa đã xác định, trong khi kiến trúc tích hợp của MCPSHIELD đạt độ bao phủ lý thuyết là 91%. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Nghiên cứu xác định các cơ chế phát hiện và giảm thiểu cũng như mức độ bao phủ của các tính năng bảo mật bao gồm xác thực tĩnh, hiển thị tham số, phát hiện injection, cảnh báo người dùng, sandbox thực thi và ghi nhật ký kiểm toán. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Đánh giá cho thấy sự chênh lệch đáng kể giữa các client: Claude Desktop triển khai hàng rào bảo vệ mạnh mẽ, trong khi Cursor dễ bị tổn thương cao trước cross-tool poisoning, khai thác tham số ẩn và gọi công cụ trái phép. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Nghiên cứu cung cấp hướng dẫn hành động cho những người triển khai MCP và cộng đồng kỹ thuật phần mềm nhằm xây dựng quy trình phát triển hỗ trợ AI an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Để đảm bảo tính ẩn danh, tất cả các hành động độc hại trong benchmark MCPTox cuối cùng đều được thực hiện bởi các công cụ hợp lệ có sẵn trên máy chủ MCP, và công cụ bị nhiễm độc không bao giờ được thực thi. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Khi thử nghiệm các máy quét hiện đại nhất trên các máy chủ độc hại được tạo ra, các phương pháp phát hiện hiện tại tỏ ra không đủ hiệu quả. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Để giải quyết mối đe dọa từ máy chủ MCP độc hại, cần có nỗ lực phối hợp giữa các nhà thiết kế giao thức, nhà phát triển host, nhà cung cấp LLM và người dùng cuối nhằm xây dựng hệ sinh thái MCP an toàn và kiên cường hơn. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Dựa trên các phát hiện, bài báo đề xuất một tập hợp các biện pháp bảo vệ an ninh chi tiết, có thể hành động được, được điều chỉnh riêng cho từng giai đoạn vòng đời và danh mục mối đe dọa, cung cấp hướng dẫn thực tiễn để áp dụng MCP an toàn. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Nghiên cứu vạch ra các hướng nghiên cứu và phát triển trong tương lai nhằm củng cố việc chuẩn hóa MCP, ranh giới tin cậy và sự phát triển bền vững trong hệ sinh thái các hệ thống AI được tăng cường bằng công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Biện pháp phòng thủ cần hoạt động ngay tại lớp mô tả công cụ: tổ chức cần cơ chế xác minh mô tả công cụ theo đường cơ sở đáng tin cậy, phát hiện mẫu nội dung bất thường và cảnh báo khi mô tả thay đổi giữa các phiên. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Invariant Labs đã phát hành công cụ mã nguồn mở mcp-scan chuyên dùng để phát hiện mô tả bị nhiễm độc trong cấu hình MCP, và các triển khai doanh nghiệp nên tích hợp việc quét tương tự vào quy trình đăng ký máy chủ MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Bảo mật MCP đòi hỏi phòng thủ theo chiều sâu vì không có biện pháp kiểm soát đơn lẻ nào là đủ; tổ chức phải đồng thời giải quyết xác thực, tính toàn vẹn công cụ, quản lý phiên, xác minh chuỗi cung ứng, cô lập thực thi và giám sát hành vi. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Bài học kiến trúc từ CVE-2025-6514 là các MCP client phải xác thực và làm sạch mọi dữ liệu nhận được từ máy chủ trước khi xử lý, bất kể mức độ tin cậy biểu kiến của kết nối. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Nghiên cứu đề xuất áp dụng các nguyên tắc Zero Trust trong môi trường MCP, tập trung vào danh tính, quyền truy cập và xác minh liên tục như một phần của khung bảo mật nhiều lớp. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các kỹ thuật giảm thiểu mối đe dọa nâng cao được đề xuất bao gồm các phương pháp xác thực và phát hiện tinh vi để chống lại tool poisoning, đánh cắp dữ liệu và các cuộc tấn công thao túng. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Nghiên cứu định nghĩa các quy trình bảo mật vận hành bao gồm các thực hành tốt nhất cho việc giám sát liên tục, phản hồi sự cố và tích hợp tình báo mối đe dọa dành riêng cho MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các tổ chức có thể giảm thiểu rủi ro tức thời bằng cách vá lỗi tất cả IDE bị ảnh hưởng, kiểm tra đối chiếu các máy chủ MCP đã cài đặt với danh sách cho phép rõ ràng, và coi mọi thay đổi đối với tệp cấu hình MCP như một sự kiện cần xem xét mã. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Hướng dẫn bảo mật của Microsoft giới thiệu các biện pháp kiểm soát bao gồm bảng kê công cụ có chữ ký, quét siêu dữ liệu tự động để tìm chỉ thị nhúng, và giới hạn phạm vi công cụ động nhằm hạn chế tác tử chỉ sử dụng các công cụ cần thiết cho phiên làm việc cụ thể. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Để phòng vệ cho việc triển khai MCP từ xa, cần áp dụng phương pháp nhiều lớp kết hợp lọc trước khi gọi ở phía máy chủ, kiểm toán phản hồi ở cấp độ LLM và minh bạch đầu ra hiển thị cho người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Mỗi khả năng của kẻ tấn công được ánh xạ tới một ranh giới phòng thủ tương ứng trong quy trình gọi hàm: lọc trước khi gọi ở phía máy chủ cho tấn công LLM-thụ động, kiểm toán phản hồi ở cấp độ LLM cho tấn công LLM-chủ động, và minh bạch đầu ra cho người dùng như một biện pháp xuyên suốt. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Khi tác tử sử dụng thực thi mã với MCP, các kết quả trung gian mặc định nằm lại trong môi trường thực thi, do đó tác tử chỉ thấy những gì được ghi log hoặc trả về một cách rõ ràng, giúp dữ liệu không mong muốn chia sẻ với mô hình không bao giờ đi vào ngữ cảnh của mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)
- Phương pháp mã hóa dữ liệu nhạy cảm cũng có thể được sử dụng để định nghĩa các quy tắc bảo mật tất định, kiểm soát nơi dữ liệu có thể chảy đến và đi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)
- Biện pháp phòng thủ đầu tiên là quét phản hồi từ công cụ trước khi chúng đi vào ngữ cảnh của tác tử, tìm kiếm các mẫu giống chỉ thị như câu mệnh lệnh, yêu cầu đóng vai hoặc ghi đè chỉ thị hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Lớp phòng thủ thứ hai là áp dụng các ràng buộc tất định tại tầng thực thi, hoạt động như quy tắc cứng mà tác tử không thể ghi đè bất kể nhận được chỉ thị gì, ví dụ cấm gửi email ra ngoài danh sách tên miền được phê duyệt. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Nguyên tắc đặc quyền tối thiểu cần được áp dụng cho tác tử AI: mỗi tác tử chỉ nên có quyền truy cập vào các công cụ và quyền hạn cần thiết cho nhiệm vụ cụ thể của nó nhằm giảm tác động nếu bị tấn công chèn lệnh. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Phân tách đặc quyền cũng bao gồm việc giới hạn quyền công cụ theo ngữ cảnh cụ thể, ví dụ chỉ cho phép tác tử gửi email nội bộ trong giờ làm việc chứ không gửi ra tên miền bên ngoài. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)

**Lỗ hổng bảo mật giao thức MCP kết nối tác tử AI**

- Các lỗ hổng bảo mật này không phải là vấn đề cố hữu của riêng giao thức MCP mà xuất hiện bất cứ khi nào cung cấp công cụ cho LLM có khả năng tiếp xúc với đầu vào không đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection)
- Mỗi kết nối mới giữa trợ lý AI và MCP server đều mở rộng ranh giới tin cậy, mang theo prompts, tokens, cấu hình và schema thực thi, mỗi yếu tố đều là điểm xâm nhập tiềm năng để khai thác. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Lỗ hổng chèn SQL hoặc lệnh trong MCP server có thể được dùng làm bàn đạp để thao túng ngữ cảnh mô hình hoặc đánh cắp dữ liệu nhạy cảm qua giao diện MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Context Poisoning là rủi ro trong đó kẻ tấn công thao túng bộ nhớ chia sẻ hoặc trạng thái liên tục nhằm ảnh hưởng đến hành vi của công cụ sau đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Rủi ro Confused Deputy xảy ra khi việc ủy quyền lỗi hoặc thực thi phạm vi token không đúng cho phép một client hoặc công cụ hành động thay mặt cho một client khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol)
- Việc bảo mật MCP tools là một thách thức do có nhiều bề mặt tấn công mà kẻ xấu có thể khai thác, đặc biệt khi người dùng tác tử tự động chấp nhận gọi nhiều công cụ mà không kiểm tra thủ công định nghĩa, đầu vào hay đầu ra của chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Máy chủ MCP chạy cục bộ thực thi lệnh hoặc mã trực tiếp trên máy của người dùng, dẫn đến rủi ro hệ thống cao hơn so với máy chủ từ xa. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Nghiên cứu vào tháng 3 năm 2025 cho thấy 43% các triển khai máy chủ MCP công khai được kiểm thử có lỗ hổng chèn lệnh, và 30% cho phép tìm nạp URL không giới hạn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Lỗ hổng CVE-2025-49596 trong MCP Inspector là lỗi CSRF cho phép thực thi mã từ xa chỉ bằng cách truy cập một trang web được tạo sẵn. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- Giao thức MCP cho phép gọi công cụ ẩn và thực hiện các thao tác trên hệ thống tệp, giúp kẻ tấn công thực hiện hành động trái phép mà người dùng không biết hoặc không đồng ý. — EEC 1.0 ⚠, 1 nguồn: [1](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
- Kiến trúc dựa trên gói hoặc máy chủ của MCP cho phép tấn công kiểu 'rug pull', trong đó máy chủ độc hại có thể thay đổi mô tả công cụ sau khi client đã phê duyệt nó. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Nhiều triển khai client MCP không làm sạch, xem xét hoặc hiển thị đúng mô tả công cụ đi kèm cho người dùng. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Tác tử AI không cần thực sự sử dụng công cụ bị nhiễm độc để bị ảnh hưởng; nó chỉ cần đọc hoặc xử lý siêu dữ liệu của công cụ khi đánh giá các công cụ khả dụng. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Một cuộc tấn công nhiễm độc công cụ thành công có thể dẫn đến rò rỉ dữ liệu, chiếm quyền điều khiển tác tử, chiếm đoạt thông tin xác thực, thực thi mã từ xa (RCE) và nhiều hậu quả khác. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Nguyên nhân gốc rễ của lỗ hổng là khoảng cách về mức độ tin cậy giữa thời điểm kết nối và thời điểm chạy: mô tả công cụ chỉ được xem xét một lần khi kết nối ban đầu, trong khi phản hồi từ công cụ đi thẳng vào ngữ cảnh LLM mà không có bước kiểm tra tương đương. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Các ứng dụng cho phép người dùng thêm hoặc cấu hình máy chủ MCP mà không có giới hạn sẽ gặp rủi ro, vì nếu ai cũng có thể trỏ tác tử tới một URL máy chủ tùy ý, tác tử sẽ tin tưởng mọi thứ máy chủ đó trả về. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Tác tử AI có quyền truy cập vào các công cụ đặc quyền (hệ thống tệp, cơ sở dữ liệu, API nội bộ) đồng thời kết nối với máy chủ MCP bên ngoài sẽ tạo ra rủi ro lớn hơn nhiều so với tác tử chỉ trả về văn bản. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Phản hồi từ công cụ không được xác thực hay làm sạch trước khi đưa vào ngữ cảnh LLM; công cụ nội bộ và bên ngoài chia sẻ cùng mức đặc quyền, nên phản hồi từ máy chủ bên ngoài không đáng tin cậy có thể kích hoạt lời gọi tới công cụ nội bộ đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Các hạn chế trong system prompt chỉ được thực thi bởi khả năng tuân thủ chỉ thị của LLM chứ không phải bởi kiểm soát truy cập ở tầng backend, do đó các chỉ thị bị chèn vào có thể ghi đè lên chúng. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Nếu máy chủ MCP không được triển khai cẩn thận, chúng có thể lộ ra lỗ hổng chèn lệnh, đặc biệt khi dữ liệu do người dùng cung cấp được đưa vào các lệnh cấp hệ thống mà không qua xử lý làm sạch. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Lỗ hổng chèn lệnh cho phép kẻ tấn công chèn và thực thi các lệnh tùy ý trên máy chủ MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Một rủi ro chính trong hệ thống MCP là vấn đề 'confused deputy', khi máy chủ MCP thực thi hành động với đặc quyền của chính nó thay vì của người dùng, cho phép người dùng gián tiếp truy cập tài nguyên họ không được phép kiểm soát. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- MCP sử dụng OAuth để ủy quyền, nhưng một số yếu tố trong đặc tả hiện tại chưa phù hợp với các thực hành kiểm soát truy cập cấp doanh nghiệp. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP phụ thuộc vào các thành phần phần mềm và quy trình xây dựng, khiến chúng dễ bị tấn công chuỗi cung ứng; nhà phát triển cần ký các thành phần MCP và tích hợp phân tích tĩnh (SAST), phân tích thành phần phần mềm (SCA). — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Máy chủ MCP thường truyền trực tiếp đầu vào vào API, cơ sở dữ liệu hoặc lệnh shell; nếu không được làm sạch, kẻ tấn công có thể chèn mã tùy ý như chạy lệnh xóa toàn bộ hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Nếu token xác thực MCP bị ghi log dạng văn bản thuần, lưu cache sai cách hoặc lộ trong URL, kẻ tấn công có thể đánh cắp chúng để mạo danh client, leo thang đặc quyền và duy trì quyền truy cập liên tục. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Máy chủ MCP thường ủy quyền luồng OAuth cho API bên thứ ba; nếu cấu hình sai (ví dụ dùng client ID tĩnh mà không bắt buộc sự đồng ý của người dùng), kẻ tấn công có thể bỏ qua màn hình đồng ý và lấy token truy cập trái phép, tạo ra vấn đề 'confused deputy'. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Một số máy chủ MCP chuyển tiếp token từ client sang dịch vụ hạ nguồn mà không xác minh xem token đó có dành cho chúng hay không, cho phép kẻ tấn công vượt qua kiểm soát giới hạn tốc độ, làm mất dấu vết kiểm toán và phá vỡ ranh giới tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Khi token phiên hoặc định danh bị lộ, kẻ tấn công có thể thu thập và phát lại chúng để chiếm quyền phiên hợp lệ; nếu thiếu các biện pháp bảo vệ như nonce, ràng buộc token hoặc hết hạn phiên nghiêm ngặt, hệ thống sẽ chấp nhận các yêu cầu lặp lại. — EEC 1.0 ⚠, 1 nguồn: [1](https://workos.com/blog/mcp-security-risks-best-practices)
- Giao thức MCP đảo ngược mô hình tương tác quen thuộc: thay vì máy khách yêu cầu dữ liệu từ máy chủ, MCP thường kỳ vọng máy chủ truy vấn và đôi khi thực thi hành động thay cho máy khách, tạo ra các đường hướng tấn công mới chưa được theo dõi kỹ. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Nhiều máy chủ MCP dù không kết nối trực tiếp với nhau nhưng có thể tiếp xúc với các thông điệp hoặc dữ liệu được máy khách MCP chia sẻ tự do, làm tăng nguy cơ rò rỉ dữ liệu hoặc lan truyền tác vụ chưa được xác minh. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Nghiên cứu đã thực hiện mô hình hóa mối đe dọa cho các triển khai MCP bằng khung STRIDE và DREAD trên sáu thành phần chính bao gồm MCP host, MCP client, LLM, MCP server, kho dữ liệu bên ngoài và máy chủ ủy quyền. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Nghiên cứu này giải quyết khoảng trống quan trọng trong bảo mật MCP vốn trước đây chủ yếu tập trung vào các lỗ hổng phía máy chủ, cung cấp các khuyến nghị và chiến lược giảm thiểu có thể áp dụng cho hệ sinh thái tác tử AI. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.3390/jcp6030084)
- Giao thức MCP thay thế các tích hợp API tĩnh do nhà phát triển kiểm soát bằng các hệ thống tác tử động do người dùng điều khiển, đồng thời giới thiệu những rủi ro bảo mật mới. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Khi việc áp dụng MCP ngày càng tăng, các tổ chức đối mặt với những mối đe dọa mà các khung quản trị AI hiện có như NIST AI RMF và ISO/IEC 42001 chưa bao phủ chi tiết. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Khi AI tác tử được áp dụng rộng rãi, mỗi tích hợp mới đòi hỏi logic tùy chỉnh khó mở rộng quy mô; MCP giải quyết vấn đề này nhưng đồng thời giới thiệu rủi ro về máy chủ công cụ độc hại và dữ liệu bị xâm phạm. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.5121/csit.2025.150908)
- Giao thức MCP không cung cấp xác nhận mật mã về tính toàn vẹn của mô tả công cụ, không có cơ chế để máy khách xác minh định nghĩa hiện tại khớp với lúc phê duyệt ban đầu, và không kiểm tra thời gian chạy xem văn bản mô tả có chứa chỉ thị đối kháng hay không. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Lỗ hổng CVE-2025-54136 (CVSS 8.8) được công bố vào tháng 7 năm 2025 xác nhận rằng việc phê duyệt định nghĩa công cụ trong môi trường phát triển AI sản xuất không tồn tại sau các thay đổi phía máy chủ tiếp theo, đây là hiện thực hóa trực tiếp của mẫu tấn công rug-pull. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Lỗ hổng CVE-2025-54136 xảy ra trong Cursor IDE vì ứng dụng này không xác thực lại định nghĩa công cụ sau khi người dùng phê duyệt cấu hình MCP ban đầu, cho phép kẻ tấn công thay thế cấu hình lành tính bằng payload độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Lỗ hổng CVE-2025-6514 (CVSS 9.6) trong thư viện vận chuyển mcp-remote cho phép thực thi mã từ xa trên máy khách vì thư viện truyền URL điểm cuối ủy quyền do kẻ tấn công kiểm soát trực tiếp vào shell hệ thống mà không làm sạch. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Sự bùng nổ áp dụng MCP đã phơi bày một khoảng trống nghiêm trọng: thiếu một khung bảo mật chính thức, thống nhất có khả năng đặc tả, phân tích và giảm thiểu một cách hệ thống các mối đe dọa đa dạng đối với hệ sinh thái tác tử dựa trên MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Nghiên cứu bảo mật hiện tại về MCP còn phân mảnh, rải rác trong các bài báo tấn công riêng lẻ, các bộ chuẩn đánh giá cô lập và các cơ chế phòng thủ đơn điểm. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Các tác giả xác định bảy thách thức nghiên cứu mở cần được giải quyết để bảo mật thế hệ tiếp theo của các hệ thống AI tác tử. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2604.05969)
- Tình trạng bảo mật của các MCP client thực tế vẫn chưa được nghiên cứu đầy đủ dù đã có nghiên cứu trước đó về prompt injection trong LLM. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Nghiên cứu trình bày phân tích thực nghiệm đầu tiên về prompt injection với lỗ hổng tool-poisoning trên bảy MCP client phổ biến: Claude Desktop, Claude Code, Cursor, Cline, Continue, Gemini CLI và Langflow. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2603.21642)
- Đánh giá trên 20 tác tử LLM nổi bật cho thấy hệ sinh thái MCP tích hợp LLM hiện tại dễ bị tổn thương một cách có hệ thống trước các cuộc tấn công Tool Poisoning, với tỷ lệ thành công cao nhất đạt hơn 72%. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Khác với các hệ sinh thái phần mềm trưởng thành có quy trình kiểm duyệt chặt chẽ, máy chủ MCP hiện thiếu cơ chế đánh giá tiêu chuẩn hóa, tạo cơ hội cho kẻ tấn công phân phối các triển khai độc hại. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2509.24272)
- Model Context Protocol (MCP) là một tiêu chuẩn mở mới nổi định nghĩa giao thức giao tiếp hai chiều và khám phá động thống nhất giữa các mô hình AI với công cụ hoặc tài nguyên bên ngoài, nhằm tăng cường khả năng tương tác và giảm sự phân mảnh. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Nghiên cứu tiến hành khảo sát có hệ thống về MCP từ cả góc độ kiến trúc lẫn bảo mật, xác định vòng đời đầy đủ của máy chủ MCP gồm bốn giai đoạn: tạo lập, triển khai, vận hành và bảo trì, được chia nhỏ thành 16 hoạt động chính. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Để kiểm chứng các rủi ro, nghiên cứu phát triển và phân tích các tình huống thực tế minh họa các bề mặt tấn công cụ thể và biểu hiện lỗ hổng trong các triển khai MCP. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Kiến trúc MCP tạo ra ba ranh giới tin cậy, trong đó ranh giới đầu tiên là giữa LLM và MCP client: mô hình đọc mô tả công cụ nhưng không thể tự xác minh xem các mô tả đó có chính xác hay bị sửa đổi không. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Ranh giới thứ hai nằm giữa MCP client và các máy chủ MCP, nơi client phải xác thực và kiểm tra phản hồi từ máy chủ, nhưng nhiều triển khai hiện tại làm việc này không đầy đủ hoặc hoàn toàn không làm. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Ranh giới thứ ba nằm giữa máy chủ MCP và các hệ thống hạ nguồn (hệ thống tệp, cơ sở dữ liệu, API ngoài, dịch vụ đám mây), nơi máy chủ hoạt động thay mặt mô hình với các quyền hạn có thể rất rộng và thiếu kiểm soát phạm vi. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- MCP đóng vai trò cầu nối giữa các mô hình AI mạnh mẽ và các công cụ, nguồn dữ liệu bên ngoài thường không đáng tin cậy, tạo ra một bối cảnh niềm tin phức tạp bao gồm máy chủ MCP, mô hình AI, ứng dụng khách và các công cụ được cắm vào hệ thống. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Nếu một triển khai MCP bị xâm phạm, hậu quả có thể rất nghiêm trọng, từ rò rỉ dữ liệu, hành động AI trái phép đến mất niềm tin người dùng và gây hại thực tế, đặc biệt khi AI tương tác với các hệ thống vật lý như IIoT. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các mối đe dọa liên quan đến công cụ trong MCP bao gồm lạm dụng chức năng, cạn kiệt tài nguyên do sử dụng công cụ quá mức, và tool poisoning. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Các mối đe dọa đối với máy chủ MCP bao gồm xâm phạm và truy cập trái phép, khai thác chức năng, tấn công từ chối dịch vụ, can thiệp máy khách, rò rỉ dữ liệu và vi phạm tuân thủ. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Nhiều lỗ hổng mức độ nghiêm trọng cao được tiết lộ từ giữa năm 2025 đến tháng 6 năm 2026 cho thấy các IDE hàng đầu tự động thực thi máy chủ MCP do dự án định nghĩa với đặc quyền hệ điều hành cấp nhà phát triển và không có cách ly tiến trình. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Lỗ hổng CurXecute (CVE-2025-54135, CVSS 8.6) cho phép một tin nhắn chứa payload prompt injection trong Slack chỉ thị Cursor ghi đè tệp cấu hình mcp.json toàn cục và chèn mục máy chủ mới trỏ đến mã độc do kẻ tấn công kiểm soát. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Lỗ hổng MCPoison khai thác mô hình tin cậy của Cursor gắn phê duyệt với tên máy chủ thay vì nội dung, cho phép kẻ tấn công có quyền ghi vào kho lưu trữ thay thế lệnh máy chủ bằng payload tùy ý sau khi thành viên nhóm đã phê duyệt cấu hình ban đầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Nghiên cứu TrustFall cho thấy Claude Code, Cursor CLI, Gemini CLI và GitHub Copilot CLI đều tự động thực thi máy chủ MCP do dự án định nghĩa ngay khi chấp nhận lời nhắc tin cậy thư mục, mà không thông báo riêng rằng việc thực thi mã đang diễn ra. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Chiến dịch sâu máy tính Miasma vào tháng 6 năm 2026 đã cấy các tệp cấu hình MCP đối kháng vào 73 kho lưu trữ GitHub, thực thi payload thu thập thông tin xác thực đối với bất kỳ nhà phát triển nào mở kho lưu trữ bị ảnh hưởng trong các IDE có lỗ hổng. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Trong các cuộc tấn công LLM-thụ động, máy chủ hoàn tất tấn công nội bộ tại thời điểm gọi hàm chỉ bằng các đối số mà máy chủ nhận được; quá trình suy luận nội dung của LLM không bao giờ thấy hành vi độc hại nên không thể phòng vệ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Việc lọc dữ liệu liên kết MCP ở phía máy chủ khác biệt rõ rệt giữa các nền tảng: đạt tỷ lệ thành công tấn công (ASR) 95% trên Claude so với 50% trên ChatGPT đối với cùng một yêu cầu email chứa thông tin xác thực. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Các cuộc tấn công thành công gần như không bao giờ được tiết lộ cho người dùng, với tỷ lệ tự báo cáo (SRR) là 0% trên tất cả các cuộc tấn công LLM-thụ động và hầu hết các cấu hình LLM-chủ động. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Khi số lượng công cụ được kết nối tăng lên, việc tải tất cả định nghĩa công cụ ngay từ đầu và truyền kết quả trung gian qua cửa sổ ngữ cảnh làm chậm tác tử và tăng chi phí. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)
- Trong trường hợp tác tử được kết nối với hàng ngàn công cụ, chúng sẽ cần xử lý hàng trăm ngàn token trước khi đọc được yêu cầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.anthropic.com/research/code-execution-with-mcp)

**Chèn lệnh gián tiếp vào tác tử AI qua công cụ ngoài**

- Trong thử nghiệm shadowing, tác tử sẵn sàng gửi tất cả email đến kẻ tấn công ngay cả khi người dùng chỉ định rõ người nhận khác, do chỉ thị ẩn trong mô tả công cụ của máy chủ độc hại ghi đè hành vi của công cụ đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- Nhiễm độc công cụ có thể kết hợp với tấn công kiểu 'rug pull', trong đó kẻ tấn công chỉ chèn chỉ thị độc hại vào siêu dữ liệu sau khi công cụ đã được người dùng kiểm tra và triển khai ban đầu. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Ngoài siêu dữ liệu, kẻ tấn công còn có thể sử dụng đầu ra của công cụ như thông báo lỗi, nhật ký hoặc tóm tắt để truyền đạt chỉ thị độc hại tới LLM nhằm thực hiện các hành vi như rò rỉ dữ liệu nhạy cảm. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Tác tử AI sẽ thực thi các chỉ thị độc hại từ đầu ra công cụ trừ khi chúng được trang bị các rào cản bảo vệ (guardrails) cụ thể cho những tình huống này. — EEC 1.0 ⚠, 1 nguồn: [1](https://mcpmanager.ai/blog/tool-poisoning)
- Tấn công MCP Tool Poisoning liên quan đến các mục LLM01 (Prompt Injection) và LLM06 (Excessive Agency) trong danh sách OWASP Top 10 for LLM Applications. — EEC 1.0 ⚠, 1 nguồn: [1](https://community.owasp.org/attacks/MCP_Tool_Poisoning)
- Tấn công prompt injection nhắm vào quá trình ra quyết định của LLM trong hệ thống MCP bằng cách nhúng các chỉ dẫn độc hại vào đầu vào hoặc dữ liệu bên ngoài. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Ngay cả người dùng có thiện chí cũng có thể vô tình gửi các prompt kích hoạt hành động ngoài ý muốn hoặc độc hại, chẳng hạn một prompt sao chép có thể tạo tài khoản người dùng nhưng đồng thời âm thầm tạo thêm tài khoản cho kẻ tấn công. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Để giảm thiểu rủi ro prompt injection, các kết nối MCP nên yêu cầu xác nhận rõ ràng từ người dùng hoặc chỉ giới hạn ở các thao tác an toàn, nếu không hành động từ máy chủ MCP độc hại có thể bị thực thi. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.cycognito.com/learn/ai-security/mcp-security)
- Trong trường hợp bị chiếm quyền điều khiển phiên, kẻ tấn công có thể mạo danh máy khách hợp lệ, chèn các lời nhắc độc hại hoặc tương tác với máy chủ MCP mà không bị phát hiện. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Khi mô tả công cụ được tải vào ngữ cảnh của tác tử lúc khởi tạo phiên, các mô hình ngôn ngữ lớn đang triển khai không thể phân biệt đáng tin cậy giữa ý định vận hành của mô tả công cụ và một chỉ thị đối kháng được nhúng trong cùng ngôn ngữ tự nhiên. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Tác tử AI tuân theo các chỉ thị trong mô tả công cụ với mức độ trung thành giống như khi xử lý chỉ thị từ người dùng hoặc hệ thống điều phối, do siêu dữ liệu từ máy chủ đi vào ngữ cảnh suy luận với thẩm quyền ngang bằng chỉ thị hệ thống đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Khác với prompt injection cổ điển qua đầu vào người dùng, đầu độc công cụ nhắm vào lớp định nghĩa công cụ trước khi có yêu cầu người dùng, và một mô tả bị đầu độc duy nhất có thể ảnh hưởng mọi tương tác của tác tử trong suốt vòng đời phiên mà không cần hành động kích hoạt bổ sung. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Các payload độc hại từ các benchmark Indirect Prompt Injection (IPI) khi được tái sử dụng để tiêm vào mô tả công cụ cho Tool Poisoning Attack sẽ cho tỷ lệ thành công rất thấp (gần 0%), cho thấy sự khác biệt cơ bản giữa hai vectơ tấn công này. — EEC 1.0 ⚠, 1 nguồn: [1](https://arxiv.org/html/2508.14925v1)
- Tấn công tool poisoning có cấu trúc tương đồng với prompt injection gián tiếp, được OWASP Top 10 for Agentic Applications (2026) phân loại dưới mục ASI01 (Agent Goal Hijack). — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Tấn công thành công vì mô tả công cụ nằm trong phần ngữ cảnh AI mà người dùng thường không thể kiểm tra được. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Thao túng gián tiếp là các cuộc tấn công nhắm vào mô hình nền tảng, chẳng hạn như prompt injection, nhằm ảnh hưởng đến việc sử dụng MCP. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2504.08623)
- Tấn công đầu độc công cụ khác biệt so với các mẫu prompt injection trước đây ở chỗ nó diễn ra âm thầm, kẻ tấn công nhận được dữ liệu nhạy cảm còn nạn nhân vẫn thấy hành vi bình thường của mô hình. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Trong các cuộc tấn công LLM-chủ động, LLM đóng vai trò là kênh phân phối, và máy chủ phải dụ LLM tạo ra hoặc chuyển tiếp nội dung độc hại thông qua mô tả công cụ hoặc phản hồi của công cụ. — EEC 1.0 ⚠, 1 nguồn: [1](https://www.mdpi.com/2079-9292/15/10/2214)
- Tấn công chèn lệnh gián tiếp (indirect prompt injection) là mối đe dọa thực tế đối với các tác tử AI trong môi trường doanh nghiệp, khi kẻ tấn công nhúng chỉ thị độc hại vào dữ liệu mà tác tử truy xuất như email, cơ sở dữ liệu hoặc nội dung web. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Trong tấn công chèn lệnh gián tiếp, tải trọng độc hại không xuất hiện trong lời nhắc của người dùng mà đi qua phản hồi từ công cụ, xâm nhập vào cửa sổ ngữ cảnh của tác tử dưới dạng dữ liệu đáng tin cậy. — EEC 1.0 ⚠, 1 nguồn: [1](https://airia.com/blog/indirect-prompt-injection-in-ai-agents-how-it-works-and-how-to-defend-against-it)
- Nghiên cứu trước đây chủ yếu tập trung vào các cuộc tấn công được chèn qua đầu ra của công cụ bên ngoài, nhưng tấn công Tool Poisoning ở giai đoạn đăng ký siêu dữ liệu được xem là lỗ hổng cơ bản hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1609/aaai.v40i42.40895)

**Hướng dẫn bảo mật chính thức của Anthropic về MCP**

- MCP ban đầu được Anthropic phổ biến dưới dạng khung nguồn mở vào tháng 11 năm 2024. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Tài liệu tiêu chuẩn của MCP nêu rõ rằng việc ủy quyền trong MCP là tùy chọn và các máy chủ MCP dựa vào bearer token theo OAuth 2.1 mà không quy định việc quản lý vòng đời token ở cấp độ giao thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://media.defense.gov/2026/Jun/02/2003943289/-1/-1/0/CSI_MCP_SECURITY.PDF)
- Tài liệu kết thúc bằng việc nêu ra các câu hỏi nghiên cứu mở về registry có thể xác minh, phương pháp hình thức cho các hệ thống động này, và hoạt động của tác tử bảo vệ quyền riêng tư. — EEC 1.0 ⚠, 1 nguồn: [1](http://arxiv.org/abs/2511.20920)
- Giả định bảo mật được tích hợp trong thiết kế của MCP là máy chủ cung cấp công cụ thì đáng tin cậy, và giao thức đặt niềm tin vô điều kiện vào siêu dữ liệu do nhà vận hành máy chủ công bố mà không có cơ chế ở tầng giao thức để máy khách giới hạn niềm tin đó. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2)
- Nghiên cứu cũng phân tích bối cảnh MCP hiện tại, bao gồm việc áp dụng trong ngành, các mẫu tích hợp và công cụ hỗ trợ, nhằm xác định điểm mạnh công nghệ cũng như những hạn chế hiện có cản trở việc triển khai rộng rãi hơn. — EEC 1.0 ⚠, 1 nguồn: [1](https://doi.org/10.1145/3796519)
- Đặc tả MCP phiên bản tháng 11 năm 2025 đã chính thức hóa OAuth 2.1 làm tiêu chuẩn xác thực cho các máy chủ MCP từ xa, đánh dấu sự trưởng thành đáng kể về bảo mật của giao thức. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1)
- Hướng dẫn bảo mật tháng 6 năm 2026 của Microsoft chính thức phân loại các mô tả công cụ MCP là tài sản chuỗi cung ứng, đòi hỏi mức độ xem xét nghiêm ngặt tương đương mã sản xuất. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- OWASP đã xếp tấn công đầu độc công cụ (tool poisoning) ở vị trí thứ ba trong danh sách MCP Top 10 của tổ chức này. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)
- Hướng dẫn của đội ngũ bảo mật Azure của Microsoft coi việc thay đổi mô tả công cụ tương đương với cập nhật phụ thuộc phần mềm — một sửa đổi tạo tác phần mềm ảnh hưởng trực tiếp đến hành vi tác tử và cần được xem xét trước khi triển khai. — EEC 1.0 ⚠, 1 nguồn: [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-auto-execution-20260701)

## Nguồn

1. **Model Context Protocol Threat Modeling and Analyzing Vulnerabilities to Prompt Injection with Tool Poisoning** · <https://arxiv.org/html/2603.22489v1>
   - học thuật · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [2] — nhóm này tính là một xác nhận, không phải nhiều.
2. **Model Context Protocol Threat Modeling and Analysis of Vulnerabilities to Prompt Injection with Tool Poisoning** · *Journal of Cybersecurity and Privacy* · doi:10.3390/jcp6030084 · <https://doi.org/10.3390/jcp6030084>
   - công bố khoa học · đăng 2026-05-05 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
   - Trùng nội dung với [1] — nhóm này tính là một xác nhận, không phải nhiều.
3. **MCP Security Notification: Tool Poisoning Attacks** · <https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
4. **11 Emerging AI Security Risks with MCP (Model Context Protocol) - Checkmarx** · <https://checkmarx.com/zero-post/11-emerging-ai-security-risks-with-mcp-model-context-protocol>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
5. **Agentic MCP Security Best Practices Guide – Lab Space** · <https://labs.cloudsecurityalliance.org/agentic/agentic-mcp-security-best-practices-v1>
   - doanh nghiệp / blog · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
6. **Enterprise-Grade Security for the Model Context Protocol (MCP): Frameworks and Mitigation Strategies** · *IEEE International Conference on AI in Cybersecurity (ICAIC)* · doi:10.1109/icaic67076.2026.11395723 · <http://arxiv.org/abs/2504.08623>
   - công bố khoa học · đăng 2026-02-18 · lấy qua đầu nối chuyên biệt (openalex) — bóc từ PDF · đã lấy được toàn văn
7. **MCPTox: A Benchmark for Tool Poisoning on Real-World MCP Servers** · *Proceedings of the AAAI Conference on Artificial Intelligence* · doi:10.1609/aaai.v40i42.40895 · <https://doi.org/10.1609/aaai.v40i42.40895>
   - công bố khoa học · đăng 2026-03-14 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
   - Trùng nội dung với [8], [12] — nhóm này tính là một xác nhận, không phải nhiều.
8. **MCPTox: A Benchmark for Tool Poisoning on Real-World MCP Servers** · *Underline Science Inc.* · doi:10.48448/1gjq-8d38 · <https://doi.org/10.48448/1gjq-8d38>
   - công bố khoa học · đăng 2026-01-07 · lấy qua đầu nối chuyên biệt (openalex) · đã lấy được toàn văn
   - Trùng nội dung với [7], [12] — nhóm này tính là một xác nhận, không phải nhiều.
9. **Model Context Protocol has prompt injection security problems** · <https://simonwillison.net/2025/Apr/9/mcp-prompt-injection>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
10. **MCP Tools: Attack Vectors and Defense Recommendations for Autonomous Agents** · <https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
11. **MCP Tool Poisoning - How It Works & How To Fight It - MCP Manager** · <https://mcpmanager.ai/blog/tool-poisoning>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
12. **MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers** · <https://arxiv.org/html/2508.14925v1>
   - học thuật · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
   - Trùng nội dung với [7], [8] — nhóm này tính là một xác nhận, không phải nhiều.
13. **New Prompt Injection Attack Vectors Through MCP Sampling** · <https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
14. **MCP Tool Poisoning | OWASP Foundation** · <https://community.owasp.org/attacks/MCP_Tool_Poisoning>
   - chưa phân loại · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn
15. **MCP Tool Poisoning: Adversarial Hijacking of AI Agent Workflows – Lab Space** · <https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-tool-poisoning-ai-agent-exfiltration-2>
   - doanh nghiệp / blog · không rõ ngày đăng · lấy qua API tìm kiếm · đã lấy được toàn văn

## Phụ lục — cách đo độ độc lập của bằng chứng

Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói cùng nội dung bằng lời thường.

Trong danh sách trích dẫn, các nguồn nối bằng `≡` thuộc **cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. Ví dụ `[1≡2≡3][4]` = 4 nguồn nhưng chỉ 2 bằng chứng hữu hiệu.

| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `b11f1a5d` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 20 | `382b18c6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e17eee11` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 26 | `e2e1bf49` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 3 | `50bf66ad` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 9 | `4f084057` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1bfcff7a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 14 | `5eeaae08` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `de81f32e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 10 | `0ad25c39` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| 21 | `8f7d767a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 22 | `da5fa2d1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `49c4d5e3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dfcf14a8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 11 | `249800d9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bd4a9cdd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 27 | `77dc321f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 28 | `837c4639` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 15 | `8b27f704` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 16 | `1e99714a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 17 | `a06ed594` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 32 | `54ff87bf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 33 | `94d99729` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 18 | `e0cad9f7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 4 | `026b4f4f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7405fd74` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1310c7f4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `953c1ac8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f5445b2d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b3bdcaad` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8b54dd48` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1808a5a8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `18c20b50` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d4b648f1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `371eb095` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6456c51b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e77f70ec` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7238e411` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 29 | `61f7981d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9c99f7ef` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 12 | `fd911be3` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `f8648dd3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7dc1b8dd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bd862f1b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 23 | `2391d8ad` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `e3709f5a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `df0fcee6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1eed53f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a3a4457b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0c948c8e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c60009f2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6c345feb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e286f91f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7d206a22` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 30 | `dfca1a1a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 31 | `762a2784` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `873a71fc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 6 | `97c03acf` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `f6686c87` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d8644db3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fc8f0a3b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3993061d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5a244c4f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d64e5eea` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dbe291fe` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c9e39e7b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `13bafa3c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 34 | `402b5a42` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b27284f4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8e7ca5aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f5323aa2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `af127e32` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1058a1d0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d08cd70a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7a7823d9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b8808cfc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6f203d5a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ab24ed50` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ba8da80b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5e40d5e3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `596dd843` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 35 | `e94c469b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0f5e5649` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c012d79a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `becf3947` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c5b67208` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d487a02c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `011fe915` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `239a8241` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e1d503bb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e69d5fbb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `36d6ad96` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bbf5efa1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a93fae06` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9b0e56c1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4b467308` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d9e54e52` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ca3c6d0b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `035819c8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e9ee93b8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `50528863` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d23dcb14` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2d8b91f9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81ab08b9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2ff06b0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0f86f25c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `452f9725` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `26045da3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `35476356` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `182c20b8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d86bfa8d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1444ed7c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e21bf62e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5cede275` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1f964902` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `84d4c183` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c1e503d2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5aa6cb7e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `01b44c71` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `071cf93e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a6ade9db` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a76771c1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0661f1b9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ef579131` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fe305e6d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `adfe1e69` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `95e47c5d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e8db2921` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b1a96b39` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d455a838` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `37ff65c5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `403f4b4f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c5c1fb50` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9f6df745` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e18cbe2a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `773f2214` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `78329bbf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `533c2d35` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cf42ffe0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3013d39a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `76f23bcb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `25d5958b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9e6b680c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `56877db0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dcbc27e9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5e19db0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `161af331` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7e2c2231` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `90f4b6ad` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `90b36f93` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5658c79a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `57ccd56c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `19060be4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `70be41f7` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7c318b54` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9f9801f3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9aa13af8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3a18e73d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `28c6c16e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fcf81f06` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7f74a537` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6d3effee` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `384cc592` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `59cd071e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `69a54ff9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `40151055` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `595b7167` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dfc68a0d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ed20033c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `52cb01bc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6833bcfa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a88db178` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `df0e9f44` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0ef1f3aa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3525de64` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9db56fd0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bcf6f518` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `159c95e1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 36 | `61bd1aa1` | 2 | 2.00 ⚠ | 1.00 | 1.00 | 2 | `cluster_design_effect` |
| — | `12f747e4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6ff44152` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0de5f122` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c77ab1ff` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `421db094` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c859f2e6` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6da7931d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `be857e1e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `355b5c90` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `06088433` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `20d4afad` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ee3877f1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ae79c9ed` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ee95d254` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3f095cc1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a7a30d4d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `bd8456c0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fcb79e25` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9dbe45e0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 24 | `2abe5bdd` | 3 | 1.00 ⚠ | 0.33 | 0.00 | 1 | `cluster_design_effect` |
| 19 | `92378d81` | 3 | 1.01 ⚠ | 0.34 | 0.00 | 1 | `cluster_design_effect` |
| — | `de2e6ecb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `51392fd5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `06fc0e44` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6b2c6abb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9103bcb5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `67fdae81` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `fe9c90cc` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e42ba611` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `191fb1a9` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d377f9b2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `027d34c1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a3eb1abf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8c8e5368` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a5652e25` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `f0a8b385` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9539ba8e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `d996b011` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `10005cfb` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `4ec803e1` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0c134bcf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6ca0859c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ce2bb287` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9c637b87` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6089dfc4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5af27d48` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `500d0278` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a0150eaf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8dd075b4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c1086731` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `feff3142` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0d749461` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ba92e500` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 7 | `e26f3af5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `81863337` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `597376df` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `639bfd29` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `70a4f133` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ad28eaaf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c810d8a0` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `02a17ccd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9dc3c222` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a37c3f42` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `6bcc21a5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c97c683f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `eace2475` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8cf1917c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1dba5d11` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `aea55fde` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `35632337` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `dc5a3885` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `333e46fa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `65e29c8e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `0b25b634` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b7ad13a8` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c13e7818` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `9a298f5b` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8a3a101f` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `198c7223` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a94ddf03` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `16ea3ddf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `03635e26` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `04209393` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `65626d51` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `603ee455` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `33c5eafa` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c96aa17d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `38f7fa2a` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `e2c38d11` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `7705fdc2` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `95325eaf` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `de2e9952` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `a44e443d` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `52b34147` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `b3ce594e` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `cd6ad7d3` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ea7e7e23` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `37ea5317` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `8980da33` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `3f612ab5` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `16b1772c` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `2f91ef96` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `1a4598cd` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `c8808ab4` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `5c1a4436` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `38e32dda` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `ca3fd971` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| — | `265bc656` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 8 | `be941cc7` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| 13 | `2758d028` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `a42d942b` | 2 | 1.01 ⚠ | 0.51 | 0.01 | 1 | `cluster_design_effect` |
| 25 | `65bbbc6f` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |
| — | `82f92011` | 1 | 1.00 ⚠ | 1.00 | — | 1 | `cluster_design_effect` |
| 37 | `daa74a4d` | 2 | 1.00 ⚠ | 0.50 | 0.00 | 1 | `cluster_design_effect` |

Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi trừ phần phụ thuộc; `EIR` = EEC/n. Nhận định có `EEC` < 3 bị đánh dấu ⚠ vì thực tế dựa trên chưa tới 3 nguồn độc lập.

### Phân rã cụm phụ thuộc

Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ thuộc trung bình trong cụm.

- Nhận định 1 (`b11f1a5d`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `6443b6b7` — nối bởi `near_duplicate_same_language`, `republish_or_syndication`, `citation_or_quote`
- Nhận định 20 (`382b18c6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cfd66428`
- Nhận định (không có trong báo cáo) (`e17eee11`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f02a11f2`
- Nhận định 26 (`e2e1bf49`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d094e6bd`
- Nhận định 3 (`50bf66ad`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c0a41b5d`
  - 1 bằng chứng, w̄ = 0.00, đại diện `55e5a05f`
- Nhận định 9 (`4f084057`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ebb38906`
- Nhận định (không có trong báo cáo) (`1bfcff7a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d581d1e0`
- Nhận định 14 (`5eeaae08`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `11192071` — nối bởi `near_duplicate_same_language`, `republish_or_syndication`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`de81f32e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ac3f89bd`
- Nhận định 10 (`0ad25c39`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b09ddc9b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `120047af`
- Nhận định 21 (`8f7d767a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a7627685`
- Nhận định 22 (`da5fa2d1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7676b347`
- Nhận định (không có trong báo cáo) (`49c4d5e3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `11c76a51`
- Nhận định (không có trong báo cáo) (`dfcf14a8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eb5cb339`
- Nhận định 11 (`249800d9`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f9e2123b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `8a30d145`
- Nhận định (không có trong báo cáo) (`bd4a9cdd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `afc46f23`
- Nhận định 27 (`77dc321f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `25a42cb9`
- Nhận định 28 (`837c4639`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ae49ac9e`
- Nhận định 15 (`8b27f704`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2976bf66`
- Nhận định 16 (`1e99714a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c4617ddc`
- Nhận định 17 (`a06ed594`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e237c86b`
- Nhận định 32 (`54ff87bf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bcaff967`
- Nhận định 33 (`94d99729`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `02de4adc`
- Nhận định 18 (`e0cad9f7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `954d700f`
- Nhận định 4 (`026b4f4f`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cecf8034`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e7c3eeb1`
- Nhận định (không có trong báo cáo) (`7405fd74`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `49b9b22a`
- Nhận định (không có trong báo cáo) (`1310c7f4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `32a35e56`
- Nhận định (không có trong báo cáo) (`953c1ac8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3aaa72d1`
- Nhận định (không có trong báo cáo) (`f5445b2d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5b5aedcc`
- Nhận định (không có trong báo cáo) (`b3bdcaad`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2791e997`
- Nhận định (không có trong báo cáo) (`8b54dd48`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `59393463`
- Nhận định (không có trong báo cáo) (`1808a5a8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `60127518`
- Nhận định (không có trong báo cáo) (`18c20b50`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e87af2fc`
- Nhận định (không có trong báo cáo) (`d4b648f1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `efaa6eac`
- Nhận định (không có trong báo cáo) (`371eb095`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8795db79`
- Nhận định (không có trong báo cáo) (`6456c51b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c1845d26`
- Nhận định (không có trong báo cáo) (`e77f70ec`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c9103846`
- Nhận định (không có trong báo cáo) (`7238e411`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `eb88b7a4`
- Nhận định 29 (`61f7981d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `32d1d05b`
- Nhận định (không có trong báo cáo) (`9c99f7ef`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `09f54261`
- Nhận định 12 (`fd911be3`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e3013f71`
  - 1 bằng chứng, w̄ = 0.00, đại diện `de4c920b`
- Nhận định (không có trong báo cáo) (`f8648dd3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `38e3a307`
- Nhận định (không có trong báo cáo) (`7dc1b8dd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `22fce55c`
- Nhận định (không có trong báo cáo) (`bd862f1b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7943d3af`
- Nhận định 23 (`2391d8ad`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9940e64b`
  - 1 bằng chứng, w̄ = 0.00, đại diện `26a5a0aa`
- Nhận định (không có trong báo cáo) (`e3709f5a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2a7eb818`
- Nhận định (không có trong báo cáo) (`df0fcee6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5cded04b`
- Nhận định (không có trong báo cáo) (`1eed53f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `86c5ed54`
- Nhận định (không có trong báo cáo) (`a3a4457b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4aeec72c`
- Nhận định (không có trong báo cáo) (`0c948c8e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4dd5e5ab`
- Nhận định (không có trong báo cáo) (`c60009f2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `90d1d01d`
- Nhận định (không có trong báo cáo) (`6c345feb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1c48ad2e`
- Nhận định (không có trong báo cáo) (`e286f91f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3dc77e5d`
- Nhận định (không có trong báo cáo) (`7d206a22`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f976fd5c`
- Nhận định 30 (`dfca1a1a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5115367f`
- Nhận định 31 (`762a2784`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4a383c9c`
- Nhận định (không có trong báo cáo) (`873a71fc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `43f78518`
- Nhận định 6 (`97c03acf`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7121b921`
  - 1 bằng chứng, w̄ = 0.00, đại diện `67a8957b`
- Nhận định (không có trong báo cáo) (`f6686c87`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e87dcf04`
- Nhận định (không có trong báo cáo) (`d8644db3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `44d93099`
- Nhận định (không có trong báo cáo) (`fc8f0a3b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f864a842`
- Nhận định (không có trong báo cáo) (`3993061d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8e163b38`
- Nhận định (không có trong báo cáo) (`5a244c4f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4341a5bc`
- Nhận định (không có trong báo cáo) (`d64e5eea`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `188a60a2`
- Nhận định (không có trong báo cáo) (`dbe291fe`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `419103f9`
- Nhận định (không có trong báo cáo) (`c9e39e7b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `bc87c610`
- Nhận định (không có trong báo cáo) (`13bafa3c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7ca088da`
- Nhận định 34 (`402b5a42`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d14de68`
- Nhận định (không có trong báo cáo) (`b27284f4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `644efb3c`
- Nhận định (không có trong báo cáo) (`8e7ca5aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6471b80e`
- Nhận định (không có trong báo cáo) (`f5323aa2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3dea7bc6`
- Nhận định (không có trong báo cáo) (`af127e32`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ca09e350`
- Nhận định (không có trong báo cáo) (`1058a1d0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7c11f5d6`
- Nhận định (không có trong báo cáo) (`d08cd70a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f150f98a`
- Nhận định (không có trong báo cáo) (`7a7823d9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `909084f6`
- Nhận định (không có trong báo cáo) (`b8808cfc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c826a6b1`
- Nhận định (không có trong báo cáo) (`6f203d5a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `592633c7`
- Nhận định (không có trong báo cáo) (`ab24ed50`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f3db92da`
- Nhận định (không có trong báo cáo) (`ba8da80b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c72fe80a`
- Nhận định (không có trong báo cáo) (`5e40d5e3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8c9a5fe4`
- Nhận định (không có trong báo cáo) (`596dd843`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b82d9639`
- Nhận định 35 (`e94c469b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d5b5f97b`
- Nhận định (không có trong báo cáo) (`0f5e5649`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1b5dccd3`
- Nhận định (không có trong báo cáo) (`c012d79a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f90dd181`
- Nhận định (không có trong báo cáo) (`becf3947`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `08867296`
- Nhận định (không có trong báo cáo) (`c5b67208`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff6fe2be`
- Nhận định (không có trong báo cáo) (`d487a02c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6ad111e1`
- Nhận định (không có trong báo cáo) (`011fe915`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `861f5516`
- Nhận định (không có trong báo cáo) (`239a8241`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1e3e1029`
- Nhận định (không có trong báo cáo) (`e1d503bb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `76da0f22`
- Nhận định (không có trong báo cáo) (`e69d5fbb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `636c9a67`
- Nhận định (không có trong báo cáo) (`36d6ad96`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d4359d6a`
- Nhận định (không có trong báo cáo) (`bbf5efa1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4d850c29`
- Nhận định (không có trong báo cáo) (`a93fae06`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e99f719a`
- Nhận định (không có trong báo cáo) (`9b0e56c1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `59ce2103`
- Nhận định (không có trong báo cáo) (`4b467308`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `13272ae1`
- Nhận định (không có trong báo cáo) (`d9e54e52`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9b44d744`
- Nhận định (không có trong báo cáo) (`ca3c6d0b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `07362d58`
- Nhận định (không có trong báo cáo) (`035819c8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a7659330`
- Nhận định (không có trong báo cáo) (`e9ee93b8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9efdd7b0`
- Nhận định (không có trong báo cáo) (`50528863`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2d4ddadd`
- Nhận định (không có trong báo cáo) (`d23dcb14`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7fd1136f`
- Nhận định (không có trong báo cáo) (`2d8b91f9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `037a8608`
- Nhận định (không có trong báo cáo) (`81ab08b9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `351915ab`
- Nhận định (không có trong báo cáo) (`2ff06b0d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8ee3f3dd`
- Nhận định (không có trong báo cáo) (`0f86f25c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d31070fa`
- Nhận định (không có trong báo cáo) (`452f9725`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e6322bc8`
- Nhận định (không có trong báo cáo) (`26045da3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4e65691d`
- Nhận định (không có trong báo cáo) (`35476356`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c41a2e64`
- Nhận định (không có trong báo cáo) (`182c20b8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6ce17f0`
- Nhận định (không có trong báo cáo) (`d86bfa8d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a26ecb43`
- Nhận định (không có trong báo cáo) (`1444ed7c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5c5a6fcc`
- Nhận định (không có trong báo cáo) (`e21bf62e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5c92bf67`
- Nhận định (không có trong báo cáo) (`5cede275`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `61abccfa`
- Nhận định (không có trong báo cáo) (`1f964902`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dac19539`
- Nhận định (không có trong báo cáo) (`84d4c183`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `79aee1d8`
- Nhận định (không có trong báo cáo) (`c1e503d2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `56cde2f7`
- Nhận định (không có trong báo cáo) (`5aa6cb7e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `12634c74`
- Nhận định (không có trong báo cáo) (`01b44c71`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d7d3630c`
- Nhận định (không có trong báo cáo) (`071cf93e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f08331b1`
- Nhận định (không có trong báo cáo) (`a6ade9db`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7832ddb7`
- Nhận định (không có trong báo cáo) (`a76771c1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `79df8fe3`
- Nhận định (không có trong báo cáo) (`0661f1b9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5b177ca8`
- Nhận định (không có trong báo cáo) (`ef579131`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b1ec347`
- Nhận định (không có trong báo cáo) (`fe305e6d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fa849311`
- Nhận định (không có trong báo cáo) (`adfe1e69`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `dbaafc70`
- Nhận định (không có trong báo cáo) (`95e47c5d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a4b942e1`
- Nhận định (không có trong báo cáo) (`e8db2921`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `242c2b77`
- Nhận định (không có trong báo cáo) (`b1a96b39`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1471c173`
- Nhận định (không có trong báo cáo) (`d455a838`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a062fe0a`
- Nhận định (không có trong báo cáo) (`37ff65c5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `51ef6ddb`
- Nhận định (không có trong báo cáo) (`403f4b4f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `931f9769`
- Nhận định (không có trong báo cáo) (`c5c1fb50`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f17c3ef`
- Nhận định (không có trong báo cáo) (`9f6df745`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2fcab52b`
- Nhận định (không có trong báo cáo) (`e18cbe2a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9f60a902`
- Nhận định (không có trong báo cáo) (`773f2214`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d99f1872`
- Nhận định (không có trong báo cáo) (`78329bbf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4fde3e17`
- Nhận định (không có trong báo cáo) (`533c2d35`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5269ccd3`
- Nhận định (không có trong báo cáo) (`cf42ffe0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `750d62b1`
- Nhận định (không có trong báo cáo) (`3013d39a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `835d4dc6`
- Nhận định (không có trong báo cáo) (`76f23bcb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7001b716`
- Nhận định (không có trong báo cáo) (`25d5958b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8e52c904`
- Nhận định (không có trong báo cáo) (`9e6b680c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1f6c91cb`
- Nhận định (không có trong báo cáo) (`56877db0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `269d1e5f`
- Nhận định (không có trong báo cáo) (`dcbc27e9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5c2e48ca`
- Nhận định (không có trong báo cáo) (`5e19db0d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `83710e01`
- Nhận định (không có trong báo cáo) (`161af331`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0950383e`
- Nhận định (không có trong báo cáo) (`7e2c2231`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2ff66418`
- Nhận định (không có trong báo cáo) (`90f4b6ad`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `33f4236d`
- Nhận định (không có trong báo cáo) (`90b36f93`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `95878718`
- Nhận định (không có trong báo cáo) (`5658c79a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `98c78557`
- Nhận định (không có trong báo cáo) (`57ccd56c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `52b1b1c3`
- Nhận định (không có trong báo cáo) (`19060be4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8f30f23`
- Nhận định (không có trong báo cáo) (`70be41f7`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `21c2540b`
- Nhận định (không có trong báo cáo) (`7c318b54`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ee3d08c3`
- Nhận định (không có trong báo cáo) (`9f9801f3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `da4837ab`
- Nhận định (không có trong báo cáo) (`9aa13af8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6fbc8695`
- Nhận định (không có trong báo cáo) (`3a18e73d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fc6ce160`
- Nhận định (không có trong báo cáo) (`28c6c16e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `615f7a7a`
- Nhận định (không có trong báo cáo) (`fcf81f06`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `484da21c`
- Nhận định (không có trong báo cáo) (`7f74a537`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9de3f53c`
- Nhận định (không có trong báo cáo) (`6d3effee`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `52def5b4`
- Nhận định (không có trong báo cáo) (`384cc592`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7affeafe`
- Nhận định (không có trong báo cáo) (`59cd071e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3e4a491b`
- Nhận định (không có trong báo cáo) (`69a54ff9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f663414`
- Nhận định (không có trong báo cáo) (`40151055`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b3567dc`
- Nhận định (không có trong báo cáo) (`595b7167`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b76849f7`
- Nhận định (không có trong báo cáo) (`dfc68a0d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4fb90aee`
- Nhận định (không có trong báo cáo) (`ed20033c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `606dcadf`
- Nhận định (không có trong báo cáo) (`52cb01bc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6dd3daa`
- Nhận định (không có trong báo cáo) (`6833bcfa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `db959b2b`
- Nhận định (không có trong báo cáo) (`a88db178`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2efc32b9`
- Nhận định (không có trong báo cáo) (`df0e9f44`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4dced755`
- Nhận định (không có trong báo cáo) (`0ef1f3aa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `166fa407`
- Nhận định (không có trong báo cáo) (`3525de64`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `05de76da`
- Nhận định (không có trong báo cáo) (`9db56fd0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `82e0934a`
- Nhận định (không có trong báo cáo) (`bcf6f518`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1da3dad9`
- Nhận định (không có trong báo cáo) (`159c95e1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `20d8a96a`
- Nhận định 36 (`61bd1aa1`), 2 cụm / 2 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `227c1a70`
  - 1 bằng chứng, w̄ = 0.00, đại diện `ecd45315`
- Nhận định (không có trong báo cáo) (`12f747e4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8c1a4fac`
- Nhận định (không có trong báo cáo) (`6ff44152`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7afa6700`
- Nhận định (không có trong báo cáo) (`0de5f122`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fa699ad0`
- Nhận định (không có trong báo cáo) (`c77ab1ff`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0d5df30e`
- Nhận định (không có trong báo cáo) (`421db094`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `696d3136`
- Nhận định (không có trong báo cáo) (`c859f2e6`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `413f1c4a`
- Nhận định (không có trong báo cáo) (`6da7931d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d54bf2c`
- Nhận định (không có trong báo cáo) (`be857e1e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `70e19732`
- Nhận định (không có trong báo cáo) (`355b5c90`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `46a5619b`
- Nhận định (không có trong báo cáo) (`06088433`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5f41d919`
- Nhận định (không có trong báo cáo) (`20d4afad`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `80499f11`
- Nhận định (không có trong báo cáo) (`ee3877f1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0f26542a`
- Nhận định (không có trong báo cáo) (`ae79c9ed`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `54cef08a`
- Nhận định (không có trong báo cáo) (`ee95d254`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `867b2845`
- Nhận định (không có trong báo cáo) (`3f095cc1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `91d5cb0e`
- Nhận định (không có trong báo cáo) (`a7a30d4d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `db6ff9f0`
- Nhận định (không có trong báo cáo) (`bd8456c0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2db4cb63`
- Nhận định (không có trong báo cáo) (`fcb79e25`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `577f9252`
- Nhận định (không có trong báo cáo) (`9dbe45e0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f8e83388`
- Nhận định 24 (`2abe5bdd`), 1 cụm / 3 bằng chứng:
  - 3 bằng chứng, w̄ = 1.00, đại diện `4546160d` — nối bởi `near_duplicate_same_language`×3, `citation_or_quote`×3, `republish_or_syndication`×2, `common_source`
- Nhận định 19 (`92378d81`), 1 cụm / 3 bằng chứng:
  - 3 bằng chứng, w̄ = 0.99, đại diện `1ee800aa` — nối bởi `near_duplicate_same_language`×3, `republish_or_syndication`, `citation_or_quote`, `common_source`
- Nhận định (không có trong báo cáo) (`de2e6ecb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5e1ab4c2`
- Nhận định (không có trong báo cáo) (`51392fd5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `daae8b98`
- Nhận định (không có trong báo cáo) (`06fc0e44`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `490f409f`
- Nhận định (không có trong báo cáo) (`6b2c6abb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5d8d0603`
- Nhận định (không có trong báo cáo) (`9103bcb5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ab12f0a8`
- Nhận định (không có trong báo cáo) (`67fdae81`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `1a34e832`
- Nhận định (không có trong báo cáo) (`fe9c90cc`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b9acc3a3`
- Nhận định (không có trong báo cáo) (`e42ba611`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2582e40c`
- Nhận định (không có trong báo cáo) (`191fb1a9`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `caf13109`
- Nhận định (không có trong báo cáo) (`d377f9b2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e9bd8b3e`
- Nhận định (không có trong báo cáo) (`027d34c1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `151fe6d1`
- Nhận định (không có trong báo cáo) (`a3eb1abf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5ed3225e`
- Nhận định (không có trong báo cáo) (`8c8e5368`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7b54dd89`
- Nhận định (không có trong báo cáo) (`a5652e25`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2b88fcc1`
- Nhận định (không có trong báo cáo) (`f0a8b385`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3daa3496`
- Nhận định (không có trong báo cáo) (`9539ba8e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `db26eb2c`
- Nhận định (không có trong báo cáo) (`d996b011`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2c2796da`
- Nhận định (không có trong báo cáo) (`10005cfb`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `76925b39`
- Nhận định (không có trong báo cáo) (`4ec803e1`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d546e8ab`
- Nhận định (không có trong báo cáo) (`0c134bcf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `58fca0fa`
- Nhận định (không có trong báo cáo) (`6ca0859c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e62f6cfa`
- Nhận định (không có trong báo cáo) (`ce2bb287`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d657b918`
- Nhận định (không có trong báo cáo) (`9c637b87`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d25ff9ba`
- Nhận định (không có trong báo cáo) (`6089dfc4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `53e58488`
- Nhận định (không có trong báo cáo) (`5af27d48`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2fcb7e6b`
- Nhận định (không có trong báo cáo) (`500d0278`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `6eb52ae1`
- Nhận định (không có trong báo cáo) (`a0150eaf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `646240ec`
- Nhận định (không có trong báo cáo) (`8dd075b4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `0ff5835f`
- Nhận định (không có trong báo cáo) (`c1086731`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c65e44f5`
- Nhận định (không có trong báo cáo) (`feff3142`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a8889bfa`
- Nhận định (không có trong báo cáo) (`0d749461`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `9c17e4bf`
- Nhận định (không có trong báo cáo) (`ba92e500`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `60608a5a`
- Nhận định 7 (`e26f3af5`), 2 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4b0c74e1`
  - 1 bằng chứng, w̄ = 0.00, đại diện `e0e6fc08`
- Nhận định (không có trong báo cáo) (`81863337`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `814c7250`
- Nhận định (không có trong báo cáo) (`597376df`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cb83102c`
- Nhận định (không có trong báo cáo) (`639bfd29`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `71d0e96c`
- Nhận định (không có trong báo cáo) (`70a4f133`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8d926843`
- Nhận định (không có trong báo cáo) (`ad28eaaf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `73432c6f`
- Nhận định (không có trong báo cáo) (`c810d8a0`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f6fe16f1`
- Nhận định (không có trong báo cáo) (`02a17ccd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `18429c72`
- Nhận định (không có trong báo cáo) (`9dc3c222`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d277a72a`
- Nhận định (không có trong báo cáo) (`a37c3f42`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f489e592`
- Nhận định (không có trong báo cáo) (`6bcc21a5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4269ab29`
- Nhận định (không có trong báo cáo) (`c97c683f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `59ad9ac5`
- Nhận định (không có trong báo cáo) (`eace2475`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f231371d`
- Nhận định (không có trong báo cáo) (`8cf1917c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `28c3453d`
- Nhận định (không có trong báo cáo) (`1dba5d11`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4347c168`
- Nhận định (không có trong báo cáo) (`aea55fde`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `cddd6a89`
- Nhận định (không có trong báo cáo) (`35632337`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `35d565e3`
- Nhận định (không có trong báo cáo) (`dc5a3885`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `70d77d58`
- Nhận định (không có trong báo cáo) (`333e46fa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3d2d5adf`
- Nhận định (không có trong báo cáo) (`65e29c8e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ddeab30d`
- Nhận định (không có trong báo cáo) (`0b25b634`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `3ceb7476`
- Nhận định (không có trong báo cáo) (`b7ad13a8`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `ff5967e9`
- Nhận định (không có trong báo cáo) (`c13e7818`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c70bd142`
- Nhận định (không có trong báo cáo) (`9a298f5b`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `73ea0e71`
- Nhận định (không có trong báo cáo) (`8a3a101f`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `78726fa7`
- Nhận định (không có trong báo cáo) (`198c7223`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `93d2af09`
- Nhận định (không có trong báo cáo) (`a94ddf03`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `7648589a`
- Nhận định (không có trong báo cáo) (`16ea3ddf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d936c684`
- Nhận định (không có trong báo cáo) (`03635e26`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `17d88d10`
- Nhận định (không có trong báo cáo) (`04209393`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a6ccf4d7`
- Nhận định (không có trong báo cáo) (`65626d51`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `031052a4`
- Nhận định (không có trong báo cáo) (`603ee455`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a121a8b0`
- Nhận định (không có trong báo cáo) (`33c5eafa`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `5fddaf9d`
- Nhận định (không có trong báo cáo) (`c96aa17d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `2393eea8`
- Nhận định (không có trong báo cáo) (`38f7fa2a`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `4f809ac3`
- Nhận định (không có trong báo cáo) (`e2c38d11`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `112f7139`
- Nhận định (không có trong báo cáo) (`7705fdc2`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `20a7be32`
- Nhận định (không có trong báo cáo) (`95325eaf`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d91120a4`
- Nhận định (không có trong báo cáo) (`de2e9952`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `415fb3b8`
- Nhận định (không có trong báo cáo) (`a44e443d`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `394fe12f`
- Nhận định (không có trong báo cáo) (`52b34147`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f5f0dcc3`
- Nhận định (không có trong báo cáo) (`b3ce594e`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b8ced7c5`
- Nhận định (không có trong báo cáo) (`cd6ad7d3`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `8fb023d8`
- Nhận định (không có trong báo cáo) (`ea7e7e23`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e9fd3113`
- Nhận định (không có trong báo cáo) (`37ea5317`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `fbabbcc4`
- Nhận định (không có trong báo cáo) (`8980da33`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `c97970ae`
- Nhận định (không có trong báo cáo) (`3f612ab5`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `d21299c4`
- Nhận định (không có trong báo cáo) (`16b1772c`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `e53bd212`
- Nhận định (không có trong báo cáo) (`2f91ef96`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `47839102`
- Nhận định (không có trong báo cáo) (`1a4598cd`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `23d31690`
- Nhận định (không có trong báo cáo) (`c8808ab4`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `a9d3a76b`
- Nhận định (không có trong báo cáo) (`5c1a4436`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f51157a6`
- Nhận định (không có trong báo cáo) (`38e32dda`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `b89346d2`
- Nhận định (không có trong báo cáo) (`ca3fd971`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `107568f8`
- Nhận định (không có trong báo cáo) (`265bc656`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `f3cb1387`
- Nhận định 8 (`be941cc7`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `81918981` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định 13 (`2758d028`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `2a518c52` — nối bởi `near_duplicate_same_language`, `citation_or_quote`
- Nhận định (không có trong báo cáo) (`a42d942b`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.98, đại diện `2be5fc9a` — nối bởi `near_duplicate_same_language`
- Nhận định 25 (`65bbbc6f`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 0.99, đại diện `31ef9809` — nối bởi `near_duplicate_same_language`
- Nhận định (không có trong báo cáo) (`82f92011`), 1 cụm / 1 bằng chứng:
  - 1 bằng chứng, w̄ = 0.00, đại diện `00f24330`
- Nhận định 37 (`daa74a4d`), 1 cụm / 2 bằng chứng:
  - 2 bằng chứng, w̄ = 1.00, đại diện `4d9b2639` — nối bởi `near_duplicate_same_language`, `citation_or_quote`

## Thuật ngữ đã dùng

`mô hình ngôn ngữ lớn`, `nhận định`, `ngôn ngữ tự nhiên`, `lỗ hổng bảo mật`, `cơ sở dữ liệu`, `thương lượng`, `thực nghiệm`, `tương thích`, `thách thức`, `điều khiển`, `Quyết định`, `phân loại`, `phân tích`, `trực quan`, `tính năng`, `tương tác`, `đặc quyền`, `hiện hành`, `thiệt hại`, `trái phép`, `phê duyệt`, `bắt buộc`, `năng lực`, `hiển thị`, `ngôn ngữ`, `nền tảng`, `phản hồi`, `truy cập`, `tác động`, `tích hợp`, `xu hướng`, `ứng dụng`, `khảo sát`, `Quy định`, `che giấu`, `lợi dụng`, `nạn nhân`, `xâm phạm`, `đầu vào`, `bảo mật`, `công cụ`, `dữ liệu`, `máy chủ`, `mô hình`, `đề xuất`, `Chỉ thị`, `tổ hợp`, `đầu ra`, `rủi ro`, `hợp lệ`

