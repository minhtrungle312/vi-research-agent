# Giao diện web

React + TypeScript + Vite. Ba vùng: lịch sử (trái), hội thoại (giữa), chi tiết bằng
chứng (phải).

```bash
npm install
npm run dev     # http://localhost:5173, proxy /api sang http://127.0.0.1:8000
```

Backend phải chạy trước: `PYTHONPATH=src python -m vi_research_agent.api.server`.

## Chưa được build/chạy thử

Toàn bộ mã trong thư mục này **chưa từng được `npm install && npm run dev` lần nào**
(máy dựng nó không có Node), nên hãy coi đây là bản nháp đầu: kiểu dữ liệu trong
`src/types.ts` khớp với JSON của API và đã đối chiếu với `models/schemas.py`, nhưng lỗi
biên dịch TypeScript hoặc lỗi runtime của React thì chưa loại trừ được. Phần API Python
thì đã có test (`tests/test_api.py`, 9 ca).

## Ghi chú thiết kế

* **`src/types.ts` ánh xạ 1-1 sang JSON của API.** Nếu sửa `models/schemas.py` thì sửa
  cả file này — không có bước sinh mã tự động.
* **Tiến độ đi qua SSE, không polling.** `api.ts:theoDoi()` gọi đúng một lần cho mỗi
  lần chạy; backend phát lại các bước đã xong nên mở tab muộn hoặc F5 giữa đường vẫn
  thấy đủ.
* **Ngưỡng cảnh báo EEC < 2 được lặp lại ở `DetailPanel.tsx`.** Cùng giá trị với
  `export/markdown.py:EEC_CANH_BAO`; nếu đổi ngưỡng thì phải đổi cả hai chỗ.
* **Không có state management library.** Ba vùng chia nhau state trong `App.tsx`; thêm
  Redux/Zustand ở quy mô này chỉ thêm tầng trung gian.
