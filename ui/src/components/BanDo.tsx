import { useMemo, useState } from "react";
import { tenNguon } from "../citations";
import {
  TEN_TIN_HIEU_NGAN,
  bocCucLuc,
  canhGiuaNguon,
  mauNhom,
  nguonCuaNhanDinh,
  nguonDuocDan,
  nhomPhuThuoc,
  type CanhNguon,
} from "../bando";
import type { BangChung, CanhPhuThuoc, CauCoTrichDan, ChiSo, Nguon } from "../types";

/** Mở trang gốc ở tab mới. Dùng <g onClick> thay vì <a> trong SVG: kiểu JSX
 *  của React coi <a> là thẻ HTML nên không nhận thuộc tính SVG (opacity). */
function moNguon(url: string) {
  window.open(url, "_blank", "noopener,noreferrer");
}

function moTaCanh(c: CanhNguon): string {
  return `${c.signals.map((s) => TEN_TIN_HIEU_NGAN[s] ?? s).join(", ")} (w=${c.weight.toFixed(2)})`;
}

function ChuGiai({ coNhanDinh }: { coNhanDinh?: boolean }) {
  return (
    <div className="ban-do-chu-giai">
      <span>
        <i className="cham" style={{ background: "#2f6f4f" }} />
        <i className="cham" style={{ background: "#b3541e" }} /> cùng màu = phụ thuộc nhau, chỉ tính
        như một nguồn
      </span>
      <span>
        <i className="cham" style={{ background: "#9aa0a8" }} /> nguồn độc lập
      </span>
      <span>
        <i className="vach" /> cạnh phụ thuộc (đậm = mạnh)
      </span>
      {coNhanDinh && (
        <span>
          <i className="o-nhan-dinh" /> nhận định — bấm để tới câu trong báo cáo
        </span>
      )}
    </div>
  );
}

/** MỨC 1 — bản đồ nhỏ của MỘT nhận định: các nguồn đứng sau nó, nối bằng cạnh
 *  phụ thuộc, tô màu theo cụm. Cho thấy trực tiếp vì sao "8 nguồn ≈ 5,1 nguồn
 *  độc lập". Ẩn khi nhận định chỉ có một nguồn (một chấm không nói gì). */
export function BanDoNhanDinh(props: {
  m: ChiSo;
  bangChungTheoId: Map<string, BangChung>;
  nguonTheoId: Map<string, Nguon>;
  canh: CanhPhuThuoc[];
  soTheoUrl: Map<string, number>;
}) {
  const { m, bangChungTheoId, nguonTheoId, canh, soTheoUrl } = props;
  const duLieu = useMemo(() => {
    const nguon = nguonCuaNhanDinh(m, bangChungTheoId, nguonTheoId);
    if (nguon.length < 2) return null;
    const ids = new Set(nguon.map((s) => s.id));
    const canhN = canhGiuaNguon(canh, bangChungTheoId, ids);
    // Màu theo CỤM của chính nhận định này (đúng thứ EEC đếm).
    const nhom = new Map<string, number>();
    let so = 0;
    for (const cum of m.clusters) {
      const sids = [...new Set(cum.evidence_ids.map((id) => bangChungTheoId.get(id)?.source_id))].filter(
        (x): x is string => !!x && ids.has(x)
      );
      const g = sids.length > 1 ? so++ : -1;
      for (const sid of sids) if (!nhom.has(sid)) nhom.set(sid, g);
    }
    const viTri = new Map(nguon.map((s, i) => [s.id, i]));
    const W = 320;
    const H = Math.min(200, 110 + nguon.length * 8);
    const p = bocCucLuc(
      nguon.length,
      canhN.map((c) => [viTri.get(c.a)!, viTri.get(c.b)!, c.weight]),
      W,
      H,
      250,
      nguon.map(() => 13)
    );
    return { nguon, canhN, nhom, viTri, p, W, H };
  }, [m, bangChungTheoId, nguonTheoId, canh]);

  if (!duLieu) return null;
  const { nguon, canhN, nhom, viTri, p, W, H } = duLieu;
  return (
    <div className="ban-do-nho">
      <svg viewBox={`0 0 ${W} ${H}`} width="100%" style={{ maxWidth: W }} role="img" aria-label="Bản đồ nguồn của nhận định">
        {canhN.map((c, i) => {
          const a = p[viTri.get(c.a)!];
          const b = p[viTri.get(c.b)!];
          return (
            <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} className="canh-phu-thuoc" strokeWidth={1 + 2.5 * c.weight}>
              <title>{moTaCanh(c)}</title>
            </line>
          );
        })}
        {nguon.map((s) => {
          const q = p[viTri.get(s.id)!];
          const so = soTheoUrl.get(s.url);
          return (
            <g key={s.id} className="nut-mo" onClick={() => moNguon(s.url)}>
              <title>{`${tenNguon(s, s.url)}${s.title ? " — " + s.title : ""}`}</title>
              <circle cx={q.x} cy={q.y} r={11} fill={mauNhom(nhom.get(s.id))} className="nut-nguon" />
              <text x={q.x} y={q.y + 3.5} textAnchor="middle" className="nhan-nut">
                {so ?? "·"}
              </text>
              <text x={q.x} y={q.y + 24} textAnchor="middle" className="ten-nut">
                {tenNguon(s, s.url).slice(0, 22)}
              </text>
            </g>
          );
        })}
      </svg>
      <ChuGiai />
    </div>
  );
}

/** MỨC 2 — bản đồ CẢ báo cáo: nhận định ↔ nguồn được dẫn, và cạnh phụ thuộc
 *  giữa các nguồn. Chỉ gồm nguồn được dẫn trong báo cáo (~30), không phải mọi
 *  nguồn đã thu (~110) — vẽ hết thì thành một đám rối không đọc được. */
export function BanDoBaoCao(props: {
  statements: CauCoTrichDan[];
  sources: Nguon[];
  evidence: BangChung[];
  canh: CanhPhuThuoc[];
  soTheoUrl: Map<string, number>;
  soThuTu: Map<string, number>;
  onChonNhanDinh: (claimId: string) => void;
}) {
  const { statements, sources, evidence, canh, soTheoUrl, soThuTu, onChonNhanDinh } = props;
  const [dangTro, setDangTro] = useState<string | null>(null);

  const duLieu = useMemo(() => {
    const bangChungTheoId = new Map(evidence.map((e) => [e.id, e]));
    const nguon = nguonDuocDan(statements, sources);
    const idNguon = new Set(nguon.map((s) => s.id));
    const theoUrl = new Map(nguon.map((s) => [s.url, s]));
    const canhN = canhGiuaNguon(canh, bangChungTheoId, idNguon);
    const nhom = nhomPhuThuoc(
      nguon.map((s) => s.id),
      canhN
    );

    const nhanDinh: { id: string; so: number; text: string; nguon: string[] }[] = [];
    const daCo = new Map<string, number>();
    for (const st of statements) {
      if (!st.claim_id) continue;
      const sids = st.source_urls.map((u) => theoUrl.get(u)?.id).filter((x): x is string => !!x);
      const i = daCo.get(st.claim_id);
      if (i != null) {
        nhanDinh[i].nguon = [...new Set([...nhanDinh[i].nguon, ...sids])];
        continue;
      }
      daCo.set(st.claim_id, nhanDinh.length);
      nhanDinh.push({ id: st.claim_id, so: soThuTu.get(st.claim_id) ?? nhanDinh.length + 1, text: st.text_vi, nguon: [...new Set(sids)] });
    }

    // Nút: nhận định trước, nguồn sau. Khoá chung "c:" / "s:" để tra hàng xóm.
    const khoa = [...nhanDinh.map((c) => `c:${c.id}`), ...nguon.map((s) => `s:${s.id}`)];
    const viTri = new Map(khoa.map((k, i) => [k, i]));
    const canhVe: { a: string; b: string; loai: "dan" | "phu_thuoc"; c?: CanhNguon }[] = [];
    for (const c of nhanDinh) for (const sid of c.nguon) canhVe.push({ a: `c:${c.id}`, b: `s:${sid}`, loai: "dan" });
    for (const c of canhN) canhVe.push({ a: `s:${c.a}`, b: `s:${c.b}`, loai: "phu_thuoc", c });

    const W = 680;
    const H = Math.max(420, Math.min(720, 260 + khoa.length * 5));
    const p = bocCucLuc(
      khoa.length,
      // Cạnh "dẫn" kéo đủ mạnh để nhận định một nguồn nằm cạnh nguồn của nó,
      // không bị lực đẩy chung hất ra mép khung.
      canhVe.map((e) => [viTri.get(e.a)!, viTri.get(e.b)!, e.loai === "dan" ? 0.35 : 0.6 + e.c!.weight]),
      W,
      H,
      350,
      // Ô nhận định 26×16 ≈ bán kính 15; chấm nguồn r=9 + chữ số ≈ 11.
      khoa.map((k) => (k.startsWith("c:") ? 15 : 11))
    );
    const hangXom = new Map<string, Set<string>>();
    for (const e of canhVe) {
      hangXom.set(e.a, new Set([...(hangXom.get(e.a) ?? []), e.b]));
      hangXom.set(e.b, new Set([...(hangXom.get(e.b) ?? []), e.a]));
    }
    const soNhom = new Set([...nhom.values()].filter((g) => g >= 0)).size;
    return { nguon, nhanDinh, nhom, canhVe, viTri, p, W, H, hangXom, soNhom };
  }, [statements, sources, evidence, canh, soThuTu]);

  const { nguon, nhanDinh, nhom, canhVe, viTri, p, W, H, hangXom, soNhom } = duLieu;
  const sang = (k: string) => !dangTro || k === dangTro || hangXom.get(dangTro)?.has(k);

  if (nguon.length === 0) return <p className="trong">Báo cáo chưa dẫn nguồn nào để vẽ bản đồ.</p>;
  return (
    <div className="ban-do-lon">
      <div className="ban-do-tom-tat">
        {nhanDinh.length} nhận định · {nguon.length} nguồn được dẫn ·{" "}
        {soNhom > 0 ? `${soNhom} nhóm nguồn phụ thuộc nhau` : "không có nguồn nào phụ thuộc nhau"}
        <span className="giai-thich"> — rê chuột vào một nút để làm nổi các liên kết của nó</span>
      </div>
      <svg viewBox={`0 0 ${W} ${H}`} width="100%" role="img" aria-label="Bản đồ bằng chứng của báo cáo">
        {canhVe.map((e, i) => {
          const a = p[viTri.get(e.a)!];
          const b = p[viTri.get(e.b)!];
          const on = !dangTro || e.a === dangTro || e.b === dangTro;
          return (
            <line
              key={i}
              x1={a.x}
              y1={a.y}
              x2={b.x}
              y2={b.y}
              className={e.loai === "dan" ? "canh-dan" : "canh-phu-thuoc"}
              strokeWidth={e.loai === "dan" ? 1 : 1 + 2.5 * (e.c?.weight ?? 0)}
              opacity={on ? 1 : 0.08}
            >
              {e.c && <title>{moTaCanh(e.c)}</title>}
            </line>
          );
        })}
        {nguon.map((s) => {
          const k = `s:${s.id}`;
          const q = p[viTri.get(k)!];
          const so = soTheoUrl.get(s.url);
          return (
            <g
              key={k}
              className="nut-mo"
              onClick={() => moNguon(s.url)}
              onMouseEnter={() => setDangTro(k)}
              onMouseLeave={() => setDangTro(null)}
              opacity={sang(k) ? 1 : 0.2}
            >
              <title>{`[${so ?? "?"}] ${tenNguon(s, s.url)}${s.title ? " — " + s.title : ""}`}</title>
              <circle cx={q.x} cy={q.y} r={9} fill={mauNhom(nhom.get(s.id))} className="nut-nguon" />
              <text x={q.x} y={q.y + 3} textAnchor="middle" className="nhan-nut nho">
                {so ?? "·"}
              </text>
              {dangTro === k && (
                <text x={q.x} y={q.y - 13} textAnchor="middle" className="ten-nut dam">
                  {tenNguon(s, s.url).slice(0, 30)}
                </text>
              )}
            </g>
          );
        })}
        {nhanDinh.map((c) => {
          const k = `c:${c.id}`;
          const q = p[viTri.get(k)!];
          return (
            <g
              key={k}
              className="nut-nhan-dinh"
              onClick={() => onChonNhanDinh(c.id)}
              onMouseEnter={() => setDangTro(k)}
              onMouseLeave={() => setDangTro(null)}
              opacity={sang(k) ? 1 : 0.2}
            >
              <title>{`#${c.so} ${c.text}`}</title>
              <rect x={q.x - 13} y={q.y - 8} width={26} height={16} rx={4} />
              <text x={q.x} y={q.y + 4} textAnchor="middle">
                #{c.so}
              </text>
            </g>
          );
        })}
      </svg>
      <ChuGiai coNhanDinh />
    </div>
  );
}
