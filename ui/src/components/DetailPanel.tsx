import { mapHoSoTheoUrl, mapNguonTheoUrl, tenNguon, xayChiSoNguon } from "../citations";
import { urlXuatMarkdown } from "../api";
import type { ChiTietRun, HoSoNguon } from "../types";

/** Chú thích tin cậy dưới mỗi nguồn.
 *
 * Chỉ hiển thị thứ backend đã thu được. Không có điểm số: một con số "độ tin
 * cậy" phải tự đặt quy tắc, mà quy tắc đó không kiểm chứng được — trong khi
 * "chưa lấy được toàn văn" hay "trùng nội dung với [2]" thì kiểm được.
 */
function ChuThichTinCay({
  hoSo,
  soTheoSourceId,
}: {
  hoSo?: HoSoNguon;
  soTheoSourceId: Map<string, number>;
}) {
  if (!hoSo) return null;
  // ⚠ cho mạng xã hội — cùng quy ước với export/markdown.py.
  const y: string[] = [(hoSo.phan_loai === "mang_xa_hoi" ? "⚠ " : "") + hoSo.nhan_phan_loai];
  y.push(hoSo.ngay_cong_bo ? `đăng ${hoSo.ngay_cong_bo}` : "không rõ ngày đăng");
  y.push(`lấy qua ${hoSo.lay_qua}`);
  // Nói cả mặt tích cực: báo cáo Markdown in "đã lấy được toàn văn" ở đây, hai
  // mặt xuất ra mà nói khác nhau về cùng một nguồn thì không mặt nào tin được.
  if (hoSo.co_toan_van) y.push("đã lấy được toàn văn");
  if (hoSo.doi) y.push(`DOI ${hoSo.doi}`);

  const soTrung = [...new Set(
    hoSo.trung_voi_source_ids
      .map((id) => soTheoSourceId.get(id))
      .filter((n): n is number => n !== undefined),
  )].sort((a, b) => a - b);

  return (
    <div className="tin-cay">
      <div className="tin-cay-dong">{y.join(" · ")}</div>
      {!hoSo.co_toan_van && (
        <div className="tin-cay-canh">
          ⚠ chỉ có đoạn trích, chưa đối chiếu được toàn văn
        </div>
      )}
      {soTrung.length > 0 && (
        <div className="tin-cay-canh">
          Trùng nội dung với {soTrung.map((n) => `[${n}]`).join(", ")} — nhóm này
          tính là một xác nhận, không phải nhiều.
        </div>
      )}
    </div>
  );
}

export default function DetailPanel({ chiTiet }: { chiTiet: ChiTietRun | null }) {
  if (!chiTiet) return <p className="trong">Chọn một lần chạy để xem nguồn tham khảo.</p>;
  const state = chiTiet.state;
  if (!state) {
    return (
      <p className="trong">
        {chiTiet.status === "running"
          ? "Lần chạy đang diễn ra — nguồn tham khảo hiện khi xong."
          : (chiTiet.error ?? "Không có dữ liệu.")}
      </p>
    );
  }

  const { danhSachUrl } = xayChiSoNguon(state.report);
  const nguonTheoUrl = mapNguonTheoUrl(state.sources);
  const hoSoTheoUrl = mapHoSoTheoUrl(state.source_profiles);
  // Số trích dẫn của một nguồn khác, tra theo source_id — dùng để nói "trùng
  // nội dung với [3]" thay vì in id nội bộ mà người đọc không tra được.
  const soTheoSourceId = new Map<string, number>();
  danhSachUrl.forEach((u, i) => {
    const s = nguonTheoUrl.get(u);
    if (s) soTheoSourceId.set(s.id, i + 1);
  });
  const bangChungTheoNguon = new Map(state.evidence.map((e) => [e.source_id, e]));

  return (
    <>
      <p>
        <a href={urlXuatMarkdown(chiTiet.run_id)} download={`${chiTiet.run_id}.md`}>
          ⬇ Tải báo cáo Markdown
        </a>
      </p>

      {danhSachUrl.length === 0 && (
        <p className="trong">Nguồn tham khảo sẽ hiện ở đây khi có câu trả lời.</p>
      )}

      {danhSachUrl.map((url, i) => {
        const nguon = nguonTheoUrl.get(url);
        const hoSo = hoSoTheoUrl.get(url);
        const ten = tenNguon(nguon, url, hoSo);
        const bc = nguon ? bangChungTheoNguon.get(nguon.id) : undefined;
        return (
          <div className="nguon-item" id={`nguon-${i + 1}`} key={url}>
            <span className="so">[{i + 1}]</span>
            <div className="nguon-noi-dung">
              <a href={url} target="_blank" rel="noreferrer">
                {ten}
              </a>
              {nguon?.title && nguon.title !== ten && (
                <div className="phu">{nguon.title}</div>
              )}
              {bc && <div className="canh">“{bc.quote.slice(0, 140)}”</div>}
              <ChuThichTinCay hoSo={hoSo} soTheoSourceId={soTheoSourceId} />
              <div className="url-nho">{url}</div>
            </div>
          </div>
        );
      })}
    </>
  );
}
