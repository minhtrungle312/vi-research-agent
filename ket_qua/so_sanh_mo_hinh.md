# So sánh mô hình viết báo cáo (cùng snapshot)

| Chỉ số | f6ab053d | c020a436 | ab2094f0 | 67314588 |
|---|---|---|---|---|
| Mô hình viết | anthropic:claude-sonnet-5 | anthropic:claude-sonnet-5 | anthropic:claude-sonnet-5 | anthropic:claude-sonnet-5 |
| Mô hình bóc tách | qwen:qwen3.8-max | anthropic:claude-sonnet-5 | qwen:qwen3.8-max | anthropic:claude-sonnet-5 |
| Prompt / so khớp | chat2/noi_long | chat2/noi_long | chat2/noi_long | chat2/noi_long |
| Chạy xong | True | True | True | True |
| Nguồn | 125 | 125 | 124 | 124 |
| Nhận định | 92 | 93 | 59 | 53 |
| Bằng chứng | 105 | 98 | 73 | 62 |
| Trích dẫn sai nguyên văn | 20 | 24 | 4 | 5 |
| Giữ nhờ so khớp nới lỏng | 11 | 8 | 6 | 7 |
| Nhận định meta bị lọc | 0 | 0 | 0 | 0 |
| Nguồn JSON hỏng | 0 | 0 | 0 | 0 |
| Lượt parse hỏng | 0 | 0 | 0 | 0 |
| Lượt lỗi API | 0 | 0 | 0 | 0 |
| Câu báo cáo | 41 | 34 | 27 | 18 |
| Mục lỗi | 0 | 0 | 0 | 0 |
| ID bằng chứng sai | 0 | 0 | 0 | 0 |
| Câu lệch số liệu | 6 | 2 | 6 | 3 |
| Nhận định lược | 54 | 58 | 30 | 25 |
| Thuật ngữ dùng | 63 | 54 | 76 | 51 |
| Lượt gọi | 41 | 38 | 39 | 37 |
| Token vào | 98673 | 138969 | 94202 | 134451 |
| Token ra | 29488 | 37966 | 21119 | 22587 |
| Chi phí (USD) | 0.429 | 0.658 | 0.357 | 0.495 |
| Chi phí theo mô hình | claude-sonnet-5 $0.211, qwen3.8-max $0.218 | claude-sonnet-5 $0.658 | claude-sonnet-5 $0.163, qwen3.8-max $0.194 | claude-sonnet-5 $0.495 |
| Thời gian gọi mô hình (phút) | 12.7 | 7.9 | 9.9 | 6.7 |
| Model API trả về | qwen3.8-max | — | qwen3.8-max | — |
