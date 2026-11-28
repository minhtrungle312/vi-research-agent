import type { ChiTietRun, DongLichSu, SuKienBuoc } from "./types";

async function getJSON<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
  return (await res.json()) as T;
}

export const layLichSu = () =>
  getJSON<{ runs: DongLichSu[] }>("/api/runs").then((d) => d.runs);

export const layChiTiet = (runId: string) =>
  getJSON<ChiTietRun>(`/api/runs/${runId}`);

export async function taoRun(query: string): Promise<string> {
  const res = await fetch("/api/runs", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query }),
  });
  if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
  return (await res.json()).run_id as string;
}

/** Theo dõi tiến độ một lần chạy. Trả về hàm dọn dẹp.
 *
 *  Backend PHÁT LẠI các sự kiện đã có khi mới kết nối, nên hàm này an toàn để
 *  gọi muộn (mở lại tab, F5 giữa đường): không mất các bước đã xong.
 */
export function theoDoi(
  runId: string,
  onEvent: (e: SuKienBuoc) => void,
  onEnd: (e: SuKienBuoc) => void
): () => void {
  const es = new EventSource(`/api/runs/${runId}/events`);
  es.onmessage = (msg) => {
    const data = JSON.parse(msg.data) as SuKienBuoc;
    if (data.type === "end") {
      onEnd(data);
      es.close();
    } else {
      onEvent(data);
    }
  };
  // Lỗi mạng: đóng thay vì để EventSource tự kết nối lại vô hạn — trạng thái
  // thật vẫn lấy được bằng GET /api/runs/{id}.
  es.onerror = () => es.close();
  return () => es.close();
}

export const urlXuatMarkdown = (runId: string) => `/api/runs/${runId}/export.md`;
