/** Dữ liệu + bố cục cho bản đồ bằng chứng (components/BanDo.tsx).
 *
 *  Không thêm thư viện đồ thị: bố cục lực Fruchterman–Reingold viết tay, XÁC
 *  ĐỊNH (vị trí khởi đầu theo xoắn ốc, không random) — mở lại cùng một run thì
 *  bản đồ y hệt, chụp hình cho luận văn không bị đổi giữa hai lần.
 *
 *  Quy ước đọc bản đồ: hai nguồn nối với nhau bằng cạnh phụ thuộc (đăng lại,
 *  dẫn lại, trùng lặp xuyên ngữ, cùng gốc) KHÔNG được tính là hai xác nhận độc
 *  lập — đó chính là đồ thị mà EEC được tính trên.
 */
import type { BangChung, CanhPhuThuoc, CauCoTrichDan, ChiSo, Nguon } from "./types";

export interface Diem {
  x: number;
  y: number;
}

/** Bố cục lực. `canh`: [i, j, trọng số 0..1]. `banKinh[i]`: bán kính chiếm
 *  chỗ của nút i (mặc định 12). Trả về toạ độ trong [lề, w-lề] × [lề, h-lề].
 *
 *  Ba pha:
 *  1. Mô phỏng lực KHÔNG ghim vào khung. Bản trước ghim mỗi vòng lặp, nên
 *     các nút bị đẩy ra ngoài dồn thành một hàng sát mép và đè lên nhau
 *     (#31 trùng #25 trên run CBAM 17/10/2026).
 *  2. Co giãn cả bố cục cho vừa khung.
 *  3. Tách va chạm: cặp nút nào gần hơn tổng bán kính + khe hở thì đẩy ra,
 *     lặp tới khi không còn cặp nào chồng nhau.
 */
export function bocCucLuc(
  n: number,
  canh: [number, number, number][],
  w: number,
  h: number,
  lap = 300,
  banKinh?: number[]
): Diem[] {
  if (n === 0) return [];
  const r = (i: number) => banKinh?.[i] ?? 12;
  const le = 4 + Math.max(...Array.from({ length: n }, (_, i) => r(i)));
  const k = Math.sqrt(((w - 2 * le) * (h - 2 * le)) / n) * 0.8;
  const p: Diem[] = Array.from({ length: n }, (_, i) => {
    const goc = i * 2.399963; // góc vàng: xoắn ốc đều, không trùng điểm
    const rr = k * 0.6 * Math.sqrt(i + 0.5);
    return { x: w / 2 + rr * Math.cos(goc), y: h / 2 + rr * Math.sin(goc) };
  });

  // Pha 1
  let nhiet = w / 6;
  for (let vong = 0; vong < lap; vong++) {
    const d: Diem[] = p.map(() => ({ x: 0, y: 0 }));
    for (let i = 0; i < n; i++) {
      for (let j = i + 1; j < n; j++) {
        let dx = p[i].x - p[j].x;
        let dy = p[i].y - p[j].y;
        const kc = Math.hypot(dx, dy) || 0.01;
        const f = (k * k) / kc;
        dx /= kc;
        dy /= kc;
        d[i].x += dx * f;
        d[i].y += dy * f;
        d[j].x -= dx * f;
        d[j].y -= dy * f;
      }
    }
    for (const [a, b, ts] of canh) {
      let dx = p[a].x - p[b].x;
      let dy = p[a].y - p[b].y;
      const kc = Math.hypot(dx, dy) || 0.01;
      const f = ((kc * kc) / k) * (0.4 + ts);
      dx /= kc;
      dy /= kc;
      d[a].x -= dx * f;
      d[a].y -= dy * f;
      d[b].x += dx * f;
      d[b].y += dy * f;
    }
    for (let i = 0; i < n; i++) {
      // Kéo về tâm: thành phần rời (nhận định một nguồn) không trôi ra xa.
      d[i].x += (w / 2 - p[i].x) * 0.12;
      d[i].y += (h / 2 - p[i].y) * 0.12;
      const dai = Math.hypot(d[i].x, d[i].y) || 0.01;
      const buoc = Math.min(dai, nhiet);
      p[i].x += (d[i].x / dai) * buoc;
      p[i].y += (d[i].y / dai) * buoc;
    }
    nhiet = Math.max(0.5, nhiet * 0.97);
  }

  // Pha 2
  const xs = p.map((q) => q.x);
  const ys = p.map((q) => q.y);
  const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  const sx = (w - 2 * le) / Math.max(1, x1 - x0);
  const sy = (h - 2 * le) / Math.max(1, y1 - y0);
  for (const q of p) {
    q.x = n === 1 ? w / 2 : le + (q.x - x0) * sx;
    q.y = n === 1 ? h / 2 : le + (q.y - y0) * sy;
  }

  // Pha 3
  const khe = 4;
  for (let vong = 0; vong < 200; vong++) {
    let conChong = false;
    for (let i = 0; i < n; i++) {
      for (let j = i + 1; j < n; j++) {
        let dx = p[j].x - p[i].x;
        let dy = p[j].y - p[i].y;
        let kc = Math.hypot(dx, dy);
        const can = r(i) + r(j) + khe;
        if (kc >= can) continue;
        conChong = true;
        if (kc < 0.01) {
          // Trùng hẳn: tách theo hướng cố định theo chỉ số (giữ tính xác định).
          dx = Math.cos(i + j);
          dy = Math.sin(i + j);
          kc = 1;
        }
        const day = (can - kc) / 2 + 0.1;
        const ux = dx / kc;
        const uy = dy / kc;
        p[i].x -= ux * day;
        p[i].y -= uy * day;
        p[j].x += ux * day;
        p[j].y += uy * day;
      }
    }
    for (let i = 0; i < n; i++) {
      p[i].x = Math.min(w - r(i) - 2, Math.max(r(i) + 2, p[i].x));
      p[i].y = Math.min(h - r(i) - 2, Math.max(r(i) + 2, p[i].y));
    }
    if (!conChong) break;
  }
  return p;
}

/** Số cặp nút còn chồng nhau (cho kiểm tra). */
export function soCapChong(p: Diem[], banKinh: number[]): number {
  let so = 0;
  for (let i = 0; i < p.length; i++)
    for (let j = i + 1; j < p.length; j++)
      if (Math.hypot(p[i].x - p[j].x, p[i].y - p[j].y) < banKinh[i] + banKinh[j]) so++;
  return so;
}

/** Bảng màu cho nhóm nguồn phụ thuộc nhau. Nguồn đứng riêng: màu xám. */
export const MAU_NHOM = ["#2f6f4f", "#b3541e", "#3c5a99", "#8a4f9e", "#a07a12", "#1f7f8c", "#9b3b4b", "#5b6b2f"];
export const MAU_RIENG = "#9aa0a8";

export const TEN_TIN_HIEU_NGAN: Record<string, string> = {
  common_source: "cùng nguồn gốc",
  near_duplicate_same_language: "trùng lặp",
  republish_or_syndication: "đăng lại",
  citation_or_quote: "dẫn lại",
  cross_lingual_duplicate: "trùng lặp xuyên ngữ",
  cross_lingual_equivalence: "tương đương xuyên ngữ",
  translation: "bản dịch",
  citation_metadata: "trích dẫn (metadata)",
};

export interface CanhNguon {
  a: string; // source id
  b: string;
  weight: number;
  signals: string[];
}

/** Gộp cạnh phụ thuộc giữa BẰNG CHỨNG thành cạnh giữa NGUỒN (giữ trọng số lớn
 *  nhất, gom tên tín hiệu). Chỉ giữ cạnh có cả hai đầu trong `giu`. */
export function canhGiuaNguon(
  canh: CanhPhuThuoc[],
  bangChungTheoId: Map<string, BangChung>,
  giu: Set<string>
): CanhNguon[] {
  const theoCap = new Map<string, CanhNguon>();
  for (const c of canh) {
    const a = bangChungTheoId.get(c.source_a)?.source_id;
    const b = bangChungTheoId.get(c.source_b)?.source_id;
    if (!a || !b || a === b || !giu.has(a) || !giu.has(b)) continue;
    const [x, y] = a < b ? [a, b] : [b, a];
    const khoa = `${x}|${y}`;
    const cu = theoCap.get(khoa);
    if (cu) {
      cu.weight = Math.max(cu.weight, c.weight);
      if (!cu.signals.includes(c.signal)) cu.signals.push(c.signal);
    } else {
      theoCap.set(khoa, { a: x, b: y, weight: c.weight, signals: [c.signal] });
    }
  }
  return [...theoCap.values()];
}

/** Gán nhóm (thành phần liên thông) cho nguồn theo cạnh phụ thuộc. Trả về
 *  source id → chỉ số nhóm; nguồn không có cạnh nào → -1 (đứng riêng). */
export function nhomPhuThuoc(ids: string[], canh: CanhNguon[]): Map<string, number> {
  const cha = new Map(ids.map((id) => [id, id]));
  const goc = (x: string): string => {
    while (cha.get(x) !== x) x = cha.get(x)!;
    return x;
  };
  for (const c of canh) cha.set(goc(c.a), goc(c.b));
  const thanhVien = new Map<string, string[]>();
  for (const id of ids) thanhVien.set(goc(id), [...(thanhVien.get(goc(id)) ?? []), id]);
  const ra = new Map<string, number>();
  let so = 0;
  for (const tv of thanhVien.values()) {
    const nhom = tv.length > 1 ? so++ : -1;
    for (const id of tv) ra.set(id, nhom);
  }
  return ra;
}

export function mauNhom(nhom: number | undefined): string {
  return nhom == null || nhom < 0 ? MAU_RIENG : MAU_NHOM[nhom % MAU_NHOM.length];
}

/** Nguồn (theo thứ tự, không trùng) đứng sau các bằng chứng của một nhận định. */
export function nguonCuaNhanDinh(
  m: ChiSo,
  bangChungTheoId: Map<string, BangChung>,
  nguonTheoId: Map<string, Nguon>
): Nguon[] {
  const ra: Nguon[] = [];
  const daCo = new Set<string>();
  for (const cum of m.clusters) {
    for (const id of cum.evidence_ids) {
      const sid = bangChungTheoId.get(id)?.source_id;
      const ng = sid ? nguonTheoId.get(sid) : undefined;
      if (ng && !daCo.has(ng.id)) {
        daCo.add(ng.id);
        ra.push(ng);
      }
    }
  }
  return ra;
}

/** Nguồn được DẪN trong báo cáo (qua source_urls của các câu). */
export function nguonDuocDan(statements: CauCoTrichDan[], sources: Nguon[]): Nguon[] {
  const theoUrl = new Map(sources.map((s) => [s.url, s]));
  const ra: Nguon[] = [];
  const daCo = new Set<string>();
  for (const st of statements) {
    for (const u of st.source_urls) {
      const s = theoUrl.get(u);
      if (s && !daCo.has(s.id)) {
        daCo.add(s.id);
        ra.push(s);
      }
    }
  }
  return ra;
}
