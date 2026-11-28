// Đánh số trích dẫn kiểu bài báo học thuật: mỗi URL nguồn được gán một số duy
// nhất theo thứ tự xuất hiện đầu tiên trong báo cáo, dùng chung giữa ô hội
// thoại (đánh dấu [n] sau câu) và panel nguồn tham khảo (danh sách [n] -> link).
import type { BaoCao, HoSoNguon, Nguon } from "./types";

export interface ChiSoNguon {
  soTheoUrl: Map<string, number>;
  danhSachUrl: string[];
}

export function xayChiSoNguon(baoCao: BaoCao | null | undefined): ChiSoNguon {
  const soTheoUrl = new Map<string, number>();
  const danhSachUrl: string[] = [];
  for (const st of baoCao?.statements ?? []) {
    for (const url of st.source_urls) {
      if (!soTheoUrl.has(url)) {
        soTheoUrl.set(url, danhSachUrl.length + 1);
        danhSachUrl.push(url);
      }
    }
  }
  return { soTheoUrl, danhSachUrl };
}

export function mapNguonTheoUrl(sources: Nguon[]): Map<string, Nguon> {
  return new Map(sources.map((s) => [s.url, s]));
}

export function mapHoSoTheoUrl(hoSo: HoSoNguon[] | undefined): Map<string, HoSoNguon> {
  return new Map((hoSo ?? []).map((h) => [h.url, h]));
}

/** Tên gọn hiển thị cạnh số trích dẫn.
 *
 * Thứ tự: hồ sơ tin cậy do backend tính (đã chọn tạp chí hay domain tuỳ loại
 * nguồn) → tạp chí → domain → tiêu đề → hostname. Bản cũ đọc `publisher`, một
 * trường không tồn tại trong lược đồ, nên mọi nguồn đều hiện hostname.
 */
export function tenNguon(
  nguon: Nguon | undefined,
  url: string,
  hoSo?: HoSoNguon,
): string {
  if (hoSo?.ten_hien_thi) return hoSo.ten_hien_thi;
  if (nguon?.source_type === "scholarly" && nguon.venue) return nguon.venue;
  if (nguon?.domain) return nguon.domain;
  if (nguon?.title) return nguon.title;
  try {
    return new URL(url).hostname.replace(/^www\./, "");
  } catch {
    return url;
  }
}
