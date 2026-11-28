// Các kiểu này ánh xạ 1-1 sang JSON của API (src/vi_research_agent/api/app.py),
// vốn chính là PipelineState đã model_dump(mode="json") trong runs/*.json.

export type TrangThai = "running" | "done" | "failed";

export interface DongLichSu {
  run_id: string;
  query: string;
  saved_at: string | null;
  status: TrangThai;
  error?: string | null;
  so_nguon?: number;
  so_nhan_dinh?: number;
  so_canh_phu_thuoc?: number;
  eec_trung_binh?: number | null;
  buoc_da_xong?: number;
  buoc_hien_tai?: string | null;
}

export interface SuKienBuoc {
  type?: "step" | "end";
  step?: number;
  code?: string;
  label?: string;
  state?: "started" | "done" | "failed";
  stats?: Record<string, number>;
  error?: string | null;
  status?: TrangThai;
  run_id?: string;
  /** Mốc thời gian server gắn khi phát (ISO). Run cũ không có. */
  at?: string;
}

export interface Nguon {
  id: string;
  url: string;
  title?: string | null;
  // Lược đồ backend (models/schemas.py) không có trường `publisher` — kiểu cũ
  // khai nó nên tenNguon() luôn rơi xuống hostname mà TypeScript không báo
  // được gì. Các trường dưới đây là tên thật trong Source.
  domain?: string | null;
  venue?: string | null;
  source_type?: "web" | "scholarly" | null;
  published_at?: string | null;
  doi?: string | null;
  language?: string | null;
  raw_text?: string | null;
}

// Chú thích tin cậy tính sẵn ở backend (evidence/source_trust.py). Giao diện
// chỉ hiển thị, không tự suy diễn — nếu tính lại ở đây thì báo cáo Markdown và
// màn hình sẽ trôi khỏi nhau.
export interface HoSoNguon {
  source_id: string;
  url: string;
  ten_hien_thi: string;
  phan_loai: string;
  nhan_phan_loai: string;
  loai_nguon: string;
  ngay_cong_bo?: string | null;
  lay_qua: string;
  co_toan_van: boolean;
  doi?: string | null;
  trung_voi_source_ids: string[];
}

export interface BangChung {
  id: string;
  source_id: string;
  claim_id: string;
  quote: string;
}

export interface CanhPhuThuoc {
  source_a: string;
  source_b: string;
  signal: string;
  weight: number;
  detail: string;
}

export interface Cum {
  claim_id: string;
  evidence_ids: string[];
  representative_evidence_id?: string | null;
  average_pairwise_weight: number;
}

export interface ChiSo {
  claim_id: string;
  raw_source_count: number;
  effective_evidence_count: number;
  independence_ratio: number;
  // Thêm 26/09/2026 — optional vì run cũ không có.
  /** Số cụm nguồn gốc sau ngưỡng θ (EEC_cc). */
  so_nguon_goc?: number | null;
  /** EIR* = (EEC−1)/(N−1); null khi N < 2. */
  eir_chuan_hoa?: number | null;
  /** Mọi nguồn dẫn về một gốc. */
  don_nguon_goc?: boolean | null;
  clusters: Cum[];
  formula: string;
}

export interface CauCoTrichDan {
  claim_id?: string | null;
  // Run cũ không có trường này -> giao diện in phẳng như trước (xem ChatPane).
  sub_query_id?: string | null;
  text_vi: string;
  text_en: string;
  source_urls: string[];
  evidence_ids: string[];
}

export interface KhoangTrong {
  sub_query_id: string;
  text: string;
  // Optional: run cũ không có. Thiếu thì coi là "khong_co_bang_chung".
  ly_do?: "khong_co_bang_chung" | "loi_soan" | "cau_bi_loai";
  so_nhan_dinh?: number;
}

// Không có trường "bên nào đúng" — cùng lý do với lược đồ backend: phán xử
// đó cần kiến thức ngoài bằng chứng đã thu, và chọn hộ thì người đọc mất cơ
// hội thấy là các nguồn đang không thống nhất.
export interface BatDong {
  evidence_id_a: string;
  evidence_id_b: string;
  source_url_a: string;
  source_url_b: string;
  sub_query_id?: string | null;
  loai: string;
  mo_ta: string;
  // "a" | "b" khi loai === "cap_nhat" (từ 10/11/2026; run cũ không có).
  ben_moi_hon?: "a" | "b" | null;
  // Nhóm chủ đề (11/11/2026; run cũ không có).
  nhom?: string | null;
}

export interface BaoCao {
  // 15/11/2026: false = gộp "thông tin đã cập nhật" vào mục không thống nhất.
  tach_muc_cap_nhat?: boolean | null;
  query: string;
  statements: CauCoTrichDan[];
  summary_vi: string;
  summary_en: string;
  evidence_metrics: ChiSo[];
  // Optional vì run cũ trong runs/ không có hai trường này.
  unanswered_sub_queries?: KhoangTrong[];
  conflicts?: BatDong[];
  // sub_query_id → tiêu đề mục tiếng Việt (11/11/2026; run cũ không có).
  tieu_de_muc?: Record<string, string>;
  // Bước phát hiện bất đồng bị lỗi → CHƯA kiểm (khác với "không có bất đồng").
  loi_kiem_bat_dong?: string | null;
  generated_at: string;
}

export interface ThongKeVong {
  vong: number;
  so_nhanh_thieu: number;
  truy_van_moi: string[];
  truy_van_do_llm: boolean;
  so_nguon_moi: number;
  so_bang_chung_moi: number;
  so_nhan_dinh_duoi_k?: number | null;
  ly_do_dung: string | null;
}

export interface TrangThaiPipeline {
  plan: {
    original_query: string;
    sub_queries: { id: string; text: string; priority: number }[];
  } | null;
  sources: Nguon[];
  evidence: BangChung[];
  dependency_edges: CanhPhuThuoc[];
  metrics: ChiSo[];
  // Run cũ trong runs/ không có trường này — để optional để mở lại vẫn chạy.
  source_profiles?: HoSoNguon[];
  report: BaoCao | null;
  queries_issued: number;
  steps_taken: number;
  /** Số vòng nghiên cứu đã chạy (1 = luồng tĩnh). */
  so_vong?: number;
  vong_log?: ThongKeVong[];
}

export interface ChiTietRun {
  run_id: string;
  status: TrangThai;
  query?: string;
  error?: string | null;
  /** Server dừng khi run đang chạy (status vẫn là "failed"). */
  gian_doan?: boolean;
  events?: SuKienBuoc[];
  state: TrangThaiPipeline | null;
  saved_at?: string;
  model_versions?: Record<string, string>;
  config_snapshot?: Record<string, unknown>;
}
