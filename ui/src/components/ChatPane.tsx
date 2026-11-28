import { useEffect, useRef, useState } from "react";
import { tenNguon, xayChiSoNguon } from "../citations";
import { BanDoBaoCao, BanDoNhanDinh } from "./BanDo";
import type {
  BaoCao,
  BangChung,
  BatDong,
  CanhPhuThuoc,
  CauCoTrichDan,
  ChiSo,
  ChiTietRun,
  Cum,
  Nguon,
  SuKienBuoc,
  TrangThaiPipeline,
} from "../types";

const TEN_SO_DO: Record<string, string> = {
  so_truy_van_con: "truy vấn con",
  so_nguon: "nguồn",
  so_truy_van_da_goi: "truy vấn đã gọi",
  so_nguon_thieu_toan_van: "nguồn không có toàn văn",
  so_nhan_dinh: "nhận định",
  so_bang_chung: "bằng chứng",
  so_canh_phu_thuoc: "cạnh phụ thuộc",
  so_nhan_dinh_co_chi_so: "nhận định có chỉ số",
  so_cau_co_trich_dan: "câu có trích dẫn",
};

const TEN_LOAI_BAT_DONG: Record<string, string> = {
  so_lieu: "số liệu lệch nhau",
  ket_luan: "kết luận ngược nhau",
  thoi_diem: "mốc thời gian khác nhau",
  cap_nhat: "thông tin đã cập nhật",
};

const TEN_TIN_HIEU: Record<string, string> = {
  common_source: "cùng nguồn gốc",
  near_duplicate_same_language: "trùng lặp cùng ngôn ngữ",
  republish_or_syndication: "đăng lại / syndication",
  citation_or_quote: "dẫn lại / trích",
  cross_lingual_duplicate: "trùng lặp xuyên ngữ",
  translation: "bản dịch",
};

/** Sáu bước của pipeline, theo thứ tự. Nhãn mặc định dùng khi bước chưa chạy;
 *  khi đã có sự kiện thì dùng nhãn server gửi (có thể kèm "(vòng 2)"). */
const CAC_BUOC: { step: number; label: string }[] = [
  { step: 1, label: "Lập kế hoạch nghiên cứu" },
  { step: 2, label: "Tìm kiếm và truy hồi nguồn" },
  { step: 3, label: "Bóc tách nhận định và bằng chứng" },
  { step: 4, label: "Phát hiện phụ thuộc giữa các bằng chứng" },
  { step: 5, label: "Tính EEC/IR" },
  { step: 6, label: "Viết báo cáo song ngữ" },
];

function DongBuoc({ e }: { e: SuKienBuoc }) {
  const dau =
    e.state === "done" ? "✓" : e.state === "failed" ? "✕" : e.state === "started" ? null : "○";
  const soDo = Object.entries(e.stats ?? {})
    .filter(([, v]) => typeof v === "number")
    .map(([k, v]) => `${v} ${TEN_SO_DO[k] ?? k}`)
    .join(", ");
  return (
    <div className={"buoc " + (e.state ?? "cho")}>
      <span className="dau">{dau ?? <span className="spinner" aria-label="đang chạy" />}</span>
      <span className="ma">{e.step}/6</span>
      <span>{e.label}</span>
      {e.state === "done" && soDo && <span className="so-do">— {soDo}</span>}
      {e.error && <span className="so-do">— {e.error}</span>}
    </div>
  );
}

/** Trạng thái hiện tại của CẢ sáu bước.
 *
 *  Bước 2 trở đi chạy lại ở mỗi vòng nghiên cứu: khi một bước bắt đầu lại thì
 *  các bước sau nó quay về "chờ" — không thì màn hình hiện bước 3 đã ✓ trong khi
 *  bước 2 của vòng mới còn đang chạy. */
function trangThaiCacBuoc(events: SuKienBuoc[]): SuKienBuoc[] {
  const theoBuoc = new Map<number, SuKienBuoc>();
  for (const e of events) {
    if (e.step == null) continue;
    if (e.state === "started") {
      for (const k of [...theoBuoc.keys()]) if (k > e.step) theoBuoc.delete(k);
    }
    theoBuoc.set(e.step, { ...(theoBuoc.get(e.step) ?? {}), ...e });
  }
  return CAC_BUOC.map((b) => theoBuoc.get(b.step) ?? { step: b.step, label: b.label });
}

function BanDich({ text }: { text?: string }) {
  return text?.trim() ? (
    <span className="ban-dich" lang="en">
      {text}
    </span>
  ) : null;
}

/** Số nguồn độc lập hiệu quả nói theo ngôn ngữ thường, không phải ký hiệu toán —
 *  chi tiết đầy đủ (công thức, từng cụm) nằm trong phần gấp lại bên dưới. */
function tomTatDoTinCay(m: ChiSo, soNguonCau?: number): string {
  // 13/11/2026 — cùng quy ước với export/markdown.py::_cau_do_tin_cay_ro_rang:
  // chỉ số là của NHẬN ĐỊNH, câu có thể chỉ trích một phần nguồn; chỉ nói
  // "cùng một nguồn gốc" khi EEC ≈ 1.
  const n = m.raw_source_count;
  const eec = m.effective_evidence_count;
  let cau = `Độ tin cậy của nhận định: ${n} nguồn`;
  if (soNguonCau != null && soNguonCau > 0 && soNguonCau < n) cau += ` (câu này trích ${soNguonCau})`;
  if (n >= 2 && m.don_nguon_goc && eec < 1.5) {
    return `${cau} — ⚠ cả ${n} nguồn cùng dẫn về một nguồn gốc, chỉ tương đương 1 nguồn độc lập`;
  }
  cau += `, tương đương ${eec.toFixed(1)} nguồn độc lập`;
  if (n >= 2 && m.don_nguon_goc) cau += " — ⚠ các nguồn có liên hệ với nhau (đăng lại hoặc dẫn cùng một gốc)";
  return cau;
}

/** Một bằng chứng trong cụm: tên nguồn bấm được (mở trang gốc), số [n] nhảy
 *  tới danh sách nguồn, trích dẫn hiện khi rê chuột. Đưa link vào ngay đây để
 *  không phải dò bên cột "Nguồn tham khảo" xem cụm gồm những bài nào. */
function NguonTrongCum({
  ev,
  nguon,
  so,
}: {
  ev: BangChung | undefined;
  nguon: Nguon | undefined;
  so: number | undefined;
}) {
  if (!ev || !nguon) return null;
  return (
    <li className="nguon-trong-cum">
      {so != null && (
        <a className="so-nguon" href={`#nguon-${so}`} title="Xem trong danh sách nguồn">
          {so}
        </a>
      )}
      <a href={nguon.url} target="_blank" rel="noreferrer" title={ev.quote}>
        {tenNguon(nguon, nguon.url)}
      </a>
      {nguon.title && nguon.title !== tenNguon(nguon, nguon.url) && (
        <span className="tieu-de-nguon"> — {nguon.title}</span>
      )}
    </li>
  );
}

function PhanRaCum({
  cum,
  canhTrongCum,
  bangChungTheoId,
  nguonTheoId,
  soTheoUrl,
}: {
  cum: Cum;
  canhTrongCum: (c: Cum) => CanhPhuThuoc[];
  bangChungTheoId: Map<string, BangChung>;
  nguonTheoId: Map<string, Nguon>;
  soTheoUrl: Map<string, number>;
}) {
  // Một nguồn có thể đóng góp nhiều bằng chứng vào cùng cụm: liệt kê mỗi nguồn một lần.
  const daCo = new Set<string>();
  const cacBc = cum.evidence_ids
    .map((id) => bangChungTheoId.get(id))
    .filter((ev): ev is BangChung => {
      if (!ev || daCo.has(ev.source_id)) return false;
      daCo.add(ev.source_id);
      return true;
    });
  return (
    <div className="cum">
      <div className="cum-tieu-de">
        Cụm {cacBc.length} nguồn — trọng số phụ thuộc trung bình{" "}
        {cum.average_pairwise_weight.toFixed(2)}
      </div>
      <ul className="ds-nguon-cum">
        {cacBc.map((ev) => {
          const ng = nguonTheoId.get(ev.source_id);
          return (
            <NguonTrongCum
              key={ev.id}
              ev={ev}
              nguon={ng}
              so={ng ? soTheoUrl.get(ng.url) : undefined}
            />
          );
        })}
      </ul>
      {canhTrongCum(cum).map((c, k) => (
        <div className="canh" key={k}>
          ↳ {TEN_TIN_HIEU[c.signal] ?? c.signal} (w={c.weight.toFixed(2)})
          {c.detail && ` — ${c.detail}`}
        </div>
      ))}
    </div>
  );
}

/** Gom câu theo nhánh kế hoạch, giữ thứ tự ưu tiên của bước 1.
 *  Tiêu đề `null` = in phẳng: run cũ trong `runs/` không có `sub_query_id`,
 *  ép chúng vào một mục đặt tên tuỳ tiện là nói với người đọc một cấu trúc
 *  mà dữ liệu không có. Quy tắc này khớp với export Markdown
 *  (`export/markdown.py::_nhom_theo_nhanh`) — hai mặt hiển thị lệch nhau thì
 *  người dùng không biết tin bên nào. */
function nhomTheoNhanh(
  baoCao: BaoCao,
  plan: TrangThaiPipeline["plan"]
): { tieuDe: string | null; cau: CauCoTrichDan[] }[] {
  const coNhanh = baoCao.statements.some((st) => st.sub_query_id);
  if (!coNhanh || !plan) return [{ tieuDe: null, cau: baoCao.statements }];

  const theoNhanh = new Map<string, CauCoTrichDan[]>();
  for (const st of baoCao.statements) {
    const k = st.sub_query_id ?? "";
    theoNhanh.set(k, [...(theoNhanh.get(k) ?? []), st]);
  }
  const ra: { tieuDe: string | null; cau: CauCoTrichDan[] }[] = [];
  for (const sq of [...plan.sub_queries].sort((a, b) => a.priority - b.priority)) {
    const cau = theoNhanh.get(sq.id);
    if (cau?.length) {
      ra.push({ tieuDe: baoCao.tieu_de_muc?.[sq.id] ?? sq.text, cau });
      theoNhanh.delete(sq.id);
    }
  }
  const conLai = [...theoNhanh.values()].flat();
  if (conLai.length) ra.push({ tieuDe: "Thông tin liên quan khác", cau: conLai });
  return ra;
}

function KhoiBatDong({
  cac,
  quoteTheoId,
  soTheoUrl,
  tachCapNhat = true,
}: {
  cac: BatDong[];
  quoteTheoId: Map<string, string>;
  soTheoUrl: Map<string, number>;
  tachCapNhat?: boolean;
}) {
  // Từ 10/11/2026 "cap_nhat" (thông tin đã thay đổi theo thời gian) hiện ở
  // khối riêng — cùng quy ước với export/markdown.py::_khoi_bat_dong.
  // 15/11/2026: report.tach_muc_cap_nhat = false → gộp một khối.
  const mauThuan = tachCapNhat ? cac.filter((x) => x.loai !== "cap_nhat") : cac;
  const capNhat = tachCapNhat ? cac.filter((x) => x.loai === "cap_nhat") : [];
  // Cặp cùng `nhom` (gan_nhom_chu_de, 11/11/2026) hiện thành MỘT mục; mỗi trích
  // dẫn chỉ hiện một lần.
  const theoNhom = (ds: BatDong[]) => {
    const m = new Map<string, BatDong[]>();
    ds.forEach((x, i) => {
      const k = x.nhom ?? `${x.evidence_id_a}|${x.evidence_id_b}|${i}`;
      m.set(k, [...(m.get(k) ?? []), x]);
    });
    return [...m.values()];
  };
  const muc = (g: BatDong[], i: number, coLoai: boolean) => {
    const x = g[0];
    const daIn = new Set<string>();
    const dong: { key: string; url: string; evId: string; nhan: string }[] = [];
    for (const y of g) {
      for (const [ben, evId, url] of [
        ["a", y.evidence_id_a, y.source_url_a],
        ["b", y.evidence_id_b, y.source_url_b],
      ] as const) {
        const q = (quoteTheoId.get(evId) ?? "").trim().toLowerCase();
        const khoa = q ? `${url}|${q}` : evId;
        if (daIn.has(evId) || daIn.has(khoa)) continue;
        daIn.add(evId);
        daIn.add(khoa);
        const nhan =
          y.loai === "cap_nhat" && y.ben_moi_hon
            ? y.ben_moi_hon === ben
              ? " (mới hơn)"
              : " (cũ hơn)"
            : "";
        dong.push({ key: `${evId}-${dong.length}`, url, evId, nhan });
      }
    }
    return (
      <div className="bat-dong-muc" key={i}>
        <div className="bat-dong-loai">
          {coLoai ? `${TEN_LOAI_BAT_DONG[x.loai] ?? x.loai} — ` : ""}
          {x.mo_ta}
          {g.length > 1 ? ` (${g.length} cặp nguồn)` : ""}
        </div>
        {dong.map((d) => (
          <div className="bat-dong-phia" key={d.key}>
            {soTheoUrl.get(d.url) != null && (
              <a href={`#nguon-${soTheoUrl.get(d.url)}`}>{soTheoUrl.get(d.url)}</a>
            )}
            {d.nhan} {quoteTheoId.get(d.evId) ?? d.url}
          </div>
        ))}
      </div>
    );
  };
  return (
    <>
      {mauThuan.length > 0 && (
        <div className="bat-dong">
          <div className="bat-dong-tieu-de">Các điểm nguồn không thống nhất</div>
          {theoNhom(mauThuan).map((g, i) => muc(g, i, true))}
        </div>
      )}
      {capNhat.length > 0 && (
        <div className="bat-dong">
          <div className="bat-dong-tieu-de">Thông tin đã thay đổi theo thời gian</div>
          <p className="giai-thich">
            Các nguồn khác nhau vì một bên là thông tin cũ hơn (dự kiến, dự thảo, dự báo trước
            đó). Nên dùng thông tin mới hơn và kiểm lại ngày.
          </p>
          {theoNhom(capNhat).map((g, i) => muc(g, i, false))}
        </div>
      )}
    </>
  );
}

export default function ChatPane(props: {
  query: string;
  events: SuKienBuoc[];
  chiTiet: ChiTietRun | null;
  dangChay: boolean;
  dangTai: boolean;
  onGui: (query: string) => void;
}) {
  const [nhap, setNhap] = useState("");
  const [songNgu, setSongNgu] = useState(true);
  const [cheDo, setCheDo] = useState<"bao_cao" | "ban_do">("bao_cao");
  // Nhận định cần cuộn tới sau khi bấm vào nó trên bản đồ.
  const [canCuon, setCanCuon] = useState<string | null>(null);

  useEffect(() => {
    if (cheDo !== "bao_cao" || !canCuon) return;
    const el = document.getElementById(`nd-${canCuon}`);
    if (el) {
      el.scrollIntoView({ behavior: "smooth", block: "center" });
      el.classList.add("nhay");
      window.setTimeout(() => el.classList.remove("nhay"), 1600);
    }
    setCanCuon(null);
  }, [cheDo, canCuon]);

  // Đổi cuộc trò chuyện thì quay về báo cáo.
  useEffect(() => setCheDo("bao_cao"), [props.chiTiet?.run_id]);
  const cuoi = useRef<HTMLDivElement>(null);

  useEffect(() => {
    cuoi.current?.scrollIntoView({ behavior: "smooth" });
  }, [props.events.length, props.chiTiet?.run_id]);

  const state = props.chiTiet?.state;
  const baoCao = state?.report ?? null;
  const cacBuoc = trangThaiCacBuoc(props.events);
  // Hiện đủ sáu bước khi đang chạy, và khi run đã vỡ (để thấy vỡ ở bước nào).
  const hienBuoc = props.dangChay || props.chiTiet?.status === "failed";
  const { soTheoUrl } = xayChiSoNguon(baoCao);
  const chiSoTheoClaim = new Map((state?.metrics ?? []).map((m) => [m.claim_id, m]));
  const quoteTheoId = new Map((state?.evidence ?? []).map((e) => [e.id, e.quote]));
  const bangChungTheoId = new Map((state?.evidence ?? []).map((e) => [e.id, e]));
  const nguonTheoId = new Map((state?.sources ?? []).map((s) => [s.id, s]));
  const nhomBaoCao = baoCao ? nhomTheoNhanh(baoCao, state?.plan ?? null) : [];
  // Số thứ tự "#n" của từng nhận định, đúng thứ tự in — bản đồ dùng cùng số này.
  const soThuTu = new Map<string, number>();
  for (const nhom of nhomBaoCao)
    for (const st of nhom.cau) if (st.claim_id && !soThuTu.has(st.claim_id)) soThuTu.set(st.claim_id, soThuTu.size + 1);

  function canhTrongCum(cum: Cum): CanhPhuThuoc[] {
    if (!state) return [];
    const trong = new Set(cum.evidence_ids);
    return state.dependency_edges.filter(
      (c) => trong.has(c.source_a) && trong.has(c.source_b)
    );
  }

  function gui() {
    const q = nhap.trim();
    if (!q || props.dangChay) return;
    props.onGui(q);
    setNhap("");
  }

  return (
    <>
      <div className="cuon">
        {props.dangTai && (
          <div className="dang-tai">
            <span className="spinner" /> Đang tải cuộc trò chuyện…
          </div>
        )}

        {!props.dangTai && !props.query && (
          <p className="trong">Nhập câu hỏi nghiên cứu để bắt đầu.</p>
        )}

        {!props.dangTai && props.query && (
          <div className="tin-nhan nguoi-dung">
            <div className="bong">{props.query}</div>
          </div>
        )}

        {!props.dangTai && (hienBuoc || baoCao || props.chiTiet?.error) && (
          <div className="tin-nhan tac-tu">
            <div className="bong">
              {hienBuoc && (
                <div className="tien-do">
                  {cacBuoc.map((e) => (
                    <DongBuoc key={e.step} e={e} />
                  ))}
                </div>
              )}

              {props.chiTiet?.error && (
                <p style={{ color: "var(--warn)" }}>Lần chạy thất bại: {props.chiTiet.error}</p>
              )}

              {baoCao && (
                <>
                  <div className="thanh-che-do">
                    <div className="chon-ngon-ngu">
                      <button className={cheDo === "bao_cao" ? "chon" : ""} onClick={() => setCheDo("bao_cao")}>
                        Báo cáo
                      </button>
                      <button className={cheDo === "ban_do" ? "chon" : ""} onClick={() => setCheDo("ban_do")}>
                        Bản đồ bằng chứng
                      </button>
                    </div>
                    {cheDo === "bao_cao" && (
                      <div className="chon-ngon-ngu">
                        <button className={songNgu ? "chon" : ""} onClick={() => setSongNgu(true)}>
                          Song ngữ
                        </button>
                        <button className={!songNgu ? "chon" : ""} onClick={() => setSongNgu(false)}>
                          Tiếng Việt
                        </button>
                      </div>
                    )}
                  </div>

                  {cheDo === "ban_do" && state && (
                    <BanDoBaoCao
                      statements={baoCao.statements}
                      sources={state.sources}
                      evidence={state.evidence}
                      canh={state.dependency_edges}
                      soTheoUrl={soTheoUrl}
                      soThuTu={soThuTu}
                      onChonNhanDinh={(id) => {
                        setCheDo("bao_cao");
                        setCanCuon(id);
                      }}
                    />
                  )}

                  {cheDo === "bao_cao" && (
                  <>
                  <p className="tra-loi-tom-tat">{baoCao.summary_vi}</p>
                  {songNgu && baoCao.summary_en?.trim() && (
                    <p className="tra-loi-tom-tat ban-dich" lang="en">
                      {baoCao.summary_en}
                    </p>
                  )}

                  {baoCao.statements.length === 0 && (
                    <p className="trong">
                      Không có nhận định nào có bằng chứng đạt ngưỡng grounding — xem số nguồn
                      không có toàn văn ở bước 2.
                    </p>
                  )}

                  {nhomBaoCao.map((nhom, gi) => (
                    <section className="nhom-nhanh" key={gi}>
                      {nhom.tieuDe && <h3 className="nhanh-tieu-de">{nhom.tieuDe}</h3>}
                      {nhom.cau.map((st, i) => {
                    const m = st.claim_id ? chiSoTheoClaim.get(st.claim_id) : undefined;
                    const soHienThi = st.source_urls
                      .map((u) => soTheoUrl.get(u))
                      .filter((n): n is number => n != null);
                    return (
                      <div
                        className="nhan-dinh"
                        key={i}
                        id={st.claim_id ? `nd-${st.claim_id}` : undefined}
                      >
                        {st.claim_id && soThuTu.has(st.claim_id) && (
                          <span className="so-nhan-dinh">#{soThuTu.get(st.claim_id)}</span>
                        )}
                        <span>{st.text_vi}</span>{" "}
                        {soHienThi.length > 0 && (
                          <span className="trich-dan">
                            {soHienThi.map((n) => (
                              <a href={`#nguon-${n}`} key={n}>
                                {n}
                              </a>
                            ))}
                          </span>
                        )}
                        {songNgu && <BanDich text={st.text_en} />}
                        {m && (
                          <details className="do-tin-cay">
                            <summary>{tomTatDoTinCay(m, new Set(soHienThi).size)}</summary>
                            {/* Thụt vào + gạch dọc: thấy rõ phần chi tiết thuộc
                                nhận định nào, không lẫn với đoạn văn kế tiếp. */}
                            <div className="chi-tiet-tin-cay">
                              <p className="giai-thich">
                                {m.clusters.length} cụm bằng chứng độc lập tính được từ{" "}
                                {m.raw_source_count} nguồn thô (công thức {m.formula}).
                              </p>
                              {state && (
                                <BanDoNhanDinh
                                  m={m}
                                  bangChungTheoId={bangChungTheoId}
                                  nguonTheoId={nguonTheoId}
                                  canh={state.dependency_edges}
                                  soTheoUrl={soTheoUrl}
                                />
                              )}
                              {m.clusters.map((cum, j) => (
                                <PhanRaCum
                                  cum={cum}
                                  canhTrongCum={canhTrongCum}
                                  bangChungTheoId={bangChungTheoId}
                                  nguonTheoId={nguonTheoId}
                                  soTheoUrl={soTheoUrl}
                                  key={j}
                                />
                              ))}
                            </div>
                          </details>
                        )}
                      </div>
                    );
                      })}
                    </section>
                  ))}

                  {baoCao.loi_kiem_bat_dong && (baoCao.conflicts?.length ?? 0) === 0 && (
                    // Chưa kiểm ≠ không có bất đồng (lần chạy 07/11/2026: Gemini 429).
                    <p className="giai-thich">
                      Chưa kiểm được bất đồng giữa các nguồn trong lần chạy này — không thấy mục
                      bất đồng không có nghĩa là các nguồn thống nhất.
                    </p>
                  )}

                  {(baoCao.conflicts?.length ?? 0) > 0 && (
                    <KhoiBatDong
                      cac={baoCao.conflicts ?? []}
                      quoteTheoId={quoteTheoId}
                      soTheoUrl={soTheoUrl}
                      tachCapNhat={baoCao.tach_muc_cap_nhat !== false}
                    />
                  )}

                  {(baoCao.unanswered_sub_queries?.length ?? 0) > 0 && (
                    <div className="khoang-trong">
                      <div className="khoang-trong-tieu-de">Chưa trả lời được</div>
                      <p className="giai-thich">
                        Các nhánh sau đã được lập kế hoạch và tìm kiếm nhưng không thu được bằng
                        chứng nào đủ để đưa ra nhận định.
                      </p>
                      <ul>
                        {(baoCao.unanswered_sub_queries ?? []).map((g) => (
                          <li key={g.sub_query_id}>
                            {baoCao.tieu_de_muc?.[g.sub_query_id] ?? g.text}
                            {g.ly_do && g.ly_do !== "khong_co_bang_chung" && (
                              // Nhánh CÓ bằng chứng nhưng lỗi ở bước soạn — không
                              // được lẫn với "không tìm thấy" (lần chạy 17/10/2026).
                              <span className="giai-thich">
                                {" "}— lỗi khi soạn mục, {g.so_nhan_dinh ?? 0} nhận định chưa được viết
                              </span>
                            )}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                  </>
                  )}
                </>
              )}
            </div>
          </div>
        )}
        <div ref={cuoi} />
      </div>

      <div className="soan">
        <textarea
          value={nhap}
          placeholder="Ví dụ: Tác động của CBAM đến xuất khẩu thép Việt Nam"
          onChange={(ev) => setNhap(ev.target.value)}
          onKeyDown={(ev) => {
            if (ev.key === "Enter" && !ev.shiftKey) {
              ev.preventDefault();
              gui();
            }
          }}
        />
        <button onClick={gui} disabled={props.dangChay || !nhap.trim()}>
          {props.dangChay ? "Đang chạy…" : "Gửi"}
        </button>
      </div>
    </>
  );
}
