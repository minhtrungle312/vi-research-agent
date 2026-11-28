import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Proxy /api sang backend để trong lúc phát triển trình duyệt coi frontend và
// API là cùng origin — EventSource (SSE) không gửi được header tuỳ ý nên tránh
// được cả phần CORS preflight. Backend vẫn bật CORS cho trường hợp deploy tách.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/api": {
        target: "http://127.0.0.1:8002",
        changeOrigin: true,
      },
    },
  },
});
