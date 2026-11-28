import { useCallback, useEffect, useRef, useState } from "react";
import ChatPane from "./components/ChatPane";
import DetailPanel from "./components/DetailPanel";
import HistoryList from "./components/HistoryList";
import { layChiTiet, layLichSu, taoRun, theoDoi } from "./api";
import type { ChiTietRun, DongLichSu, SuKienBuoc } from "./types";

/** Đánh dấu "đang tạo run mới, chưa có run_id" trong `dangXem`. */
const DANG_TAO = "__dang_tao__";

function khoaSuKien(e: SuKienBuoc): string {
  return `${e.at ?? ""}|${e.step ?? ""}|${e.state ?? ""}|${e.label ?? ""}`;
}

export default function App() {
  const [runs, setRuns] = useState<DongLichSu[]>([]);
  const [runId, setRunId] = useState<string | null>(null);
  const [chiTiet, setChiTiet] = useState<ChiTietRun | null>(null);
  const [events, setEvents] = useState<SuKienBuoc[]>([]);
  const [dangChay, setDangChay] = useState(false);
  const [dangTai, setDangTai] = useState(false);
  const [cauHoiMoi, setCauHoiMoi] = useState("");
  const [loi, setLoi] = useState<string | null>(null);

  // Run ĐANG HIỂN THỊ và hàm đóng luồng SSE của nó. Mọi callback bất đồng bộ
  // (SSE, fetch) kiểm `dangXem.current === id` trước khi ghi state: trước đây
  // mở run khác trong lúc một run đang chạy thì sự kiện và báo cáo của run cũ
  // vẫn đổ vào màn hình đang xem.
  const dangXem = useRef<string | null>(null);
  const dongLuong = useRef<(() => void) | null>(null);

  const napLichSu = useCallback(() => {
    layLichSu().then(setRuns).catch((e) => setLoi(String(e)));
  }, []);

  useEffect(napLichSu, [napLichSu]);
  useEffect(() => () => dongLuong.current?.(), []);

  const chuyenSang = useCallback((id: string | null) => {
    dongLuong.current?.();
    dongLuong.current = null;
    dangXem.current = id;
    setRunId(id === DANG_TAO ? null : id);
    setEvents([]);
    setChiTiet(null);
    setDangChay(false);
    setDangTai(false);
    setLoi(null);
  }, []);

  /** Theo dõi SSE của `id`. Server phát lại các sự kiện đã có khi kết nối, nên
   *  bỏ trùng theo khoá sự kiện với phần đã nạp từ GET /api/runs/{id}. */
  const theoDoiRun = useCallback(
    (id: string) => {
      dongLuong.current?.();
      dongLuong.current = theoDoi(
        id,
        (e) => {
          if (dangXem.current !== id) return;
          setEvents((truoc) =>
            truoc.some((x) => khoaSuKien(x) === khoaSuKien(e)) ? truoc : [...truoc, e]
          );
        },
        () => {
          napLichSu();
          if (dangXem.current !== id) return;
          dongLuong.current = null;
          layChiTiet(id)
            .then((d) => {
              if (dangXem.current !== id) return;
              setChiTiet(d);
              setDangChay(false);
            })
            .catch(() => {
              if (dangXem.current === id) setDangChay(false);
            });
        }
      );
    },
    [napLichSu]
  );

  const mo = useCallback(
    (id: string) => {
      chuyenSang(id);
      setDangTai(true);
      layChiTiet(id)
        .then((d) => {
          if (dangXem.current !== id) return; // đã bấm sang run khác
          setChiTiet(d);
          setEvents(d.events ?? []);
          const chay = d.status === "running";
          setDangChay(chay);
          if (chay) theoDoiRun(id);
        })
        .catch((e) => {
          if (dangXem.current === id) setLoi(String(e));
        })
        .finally(() => {
          if (dangXem.current === id) setDangTai(false);
        });
    },
    [chuyenSang, theoDoiRun]
  );

  /** Cuộc trò chuyện mới: chỉ đổi màn hình. Run đang chạy (nếu có) vẫn chạy
   *  tiếp trên server và vẫn bấm lại được từ lịch sử. */
  const moi = useCallback(() => {
    chuyenSang(null);
    setCauHoiMoi("");
  }, [chuyenSang]);

  const gui = useCallback(
    (query: string) => {
      chuyenSang(DANG_TAO);
      setCauHoiMoi(query);
      setDangChay(true);
      taoRun(query)
        .then((id) => {
          napLichSu();
          if (dangXem.current !== DANG_TAO) return; // người dùng đã chuyển đi
          dangXem.current = id;
          setRunId(id);
          theoDoiRun(id);
        })
        .catch((e) => {
          if (dangXem.current !== DANG_TAO) return;
          setDangChay(false);
          setLoi(String(e));
        });
    },
    [chuyenSang, napLichSu, theoDoiRun]
  );

  const queryHienTai =
    chiTiet?.state?.plan?.original_query ??
    chiTiet?.query ??
    runs.find((r) => r.run_id === runId)?.query ??
    cauHoiMoi;

  const dangOCuocMoi = runId === null && !dangChay && !cauHoiMoi;

  return (
    <div className="layout">
      <div className="topbar">🔎 Trợ lý nghiên cứu tiếng Việt</div>

      <div className="cot">
        <header className="header-co-nut">
          <span>Lịch sử</span>
          <button className="nut-moi" onClick={moi} disabled={dangOCuocMoi} title="Cuộc trò chuyện mới">
            + Cuộc trò chuyện mới
          </button>
        </header>
        <div className="cuon">
          <HistoryList runs={runs} dangChon={runId} onChon={mo} />
        </div>
      </div>

      <div className="cot">
        <header>Hội thoại{loi && <span style={{ color: "var(--warn)" }}> — {loi}</span>}</header>
        <ChatPane
          query={queryHienTai}
          events={events}
          chiTiet={chiTiet}
          dangChay={dangChay}
          dangTai={dangTai}
          onGui={gui}
        />
      </div>

      <div className="cot">
        <header>Nguồn tham khảo</header>
        <div className="cuon">
          {dangTai ? <p className="trong">Đang tải…</p> : <DetailPanel chiTiet={chiTiet} />}
        </div>
      </div>
    </div>
  );
}
