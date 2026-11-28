import type { DongLichSu } from "../types";

function nhanTrangThai(d: DongLichSu): string {
  if (d.status === "running") {
    return `đang chạy · ${d.buoc_da_xong ?? 0}/6`;
  }
  if (d.status === "failed") return "thất bại";
  const eec = d.eec_trung_binh;
  // Hiện EEC trung bình ngay ở danh sách: đó là con số phân biệt một lần chạy
  // "10 nguồn nhưng cùng một bài" với một lần chạy thật sự có 10 nguồn độc lập.
  return `${d.so_nhan_dinh ?? 0} nhận định · EEC ${eec != null ? eec.toFixed(2) : "—"}`;
}

export default function HistoryList(props: {
  runs: DongLichSu[];
  dangChon: string | null;
  onChon: (runId: string) => void;
}) {
  if (props.runs.length === 0) {
    return <p className="trong">Chưa có lần chạy nào.</p>;
  }
  return (
    <>
      {props.runs.map((d) => (
        <button
          key={d.run_id}
          className={"lich-su-item" + (d.run_id === props.dangChon ? " chon" : "")}
          onClick={() => props.onChon(d.run_id)}
        >
          <div className="tieu-de">{d.query || "(không có câu hỏi)"}</div>
          <div className="phu">
            {(d.saved_at ?? "").slice(0, 16).replace("T", " ")} · {nhanTrangThai(d)}
          </div>
        </button>
      ))}
    </>
  );
}
