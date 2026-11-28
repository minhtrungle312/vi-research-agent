"""Nối 6 bước thành một pipeline end-to-end (mục 5.2-5.3 proposal).

``DeepResearchAgent.run(query)`` nhận một câu hỏi nghiên cứu tiếng Việt và
trả về ``PipelineState`` (chứa ``BilingualReport`` ở ``state.report``), đi
qua đúng thứ tự: lập kế hoạch → tìm kiếm và truy hồi → bóc tách thông tin →
gộp bằng chứng → đánh giá bằng chứng → tổng hợp và viết báo cáo.

``StepBudget`` (Bảng 1: "chặn vòng lặp làm tăng chi phí") được chia sẻ giữa
bước 2 và bước 3 — đây là 2 bước duy nhất phát sinh lệnh gọi API tốn chi phí
lặp lại theo số nguồn/truy vấn; khi hết ngân sách, pipeline KHÔNG crash mà đi
tiếp với dữ liệu đã thu thập được đến bước 4-6.
"""
from __future__ import annotations

from pathlib import Path

import logging

from contextlib import contextmanager
from typing import Any, Iterator, Optional

from ..search.ngay_dang import gan_ngay_dang
from ..search.loai_nguon import KHOA_MXH, la_mang_xa_hoi, tach_nguon_mxh
from ..config import AppConfig, load_config
from ..llm.base import LLMClient
from ..llm.factory import get_extraction_llm, get_report_llm, get_scoring_llm
from ..llm.nhat_ky import boi_canh as boi_canh_llm
from ..evidence.conflict import gan_nhom_chu_de, kiem_pham_vi, phat_hien_bat_dong
from ..evidence.source_trust import KHONG_PHAN_LOAI, lap_ho_so_nguon
from ..terminology.glossary import thuat_ngu_da_dung
from ..models.schemas import (
    SubQueryGap,
    EvidenceConflict,
    PipelineState,
    ResearchPlan,
    SourceType,
    ThongKeVong,
    cong_don_thong_ke,
)
from ..preprocessing.embeddings import EmbeddingModel, get_default_embedding_model
from ..search.base import SearchProvider
from ..search.snapshot_ke_hoach import SoKeHoach
from ..search.factory import (
    get_browser_fallback_provider,
    get_scholarly_provider,
    get_search_provider,
)
from ..terminology.glossary import Glossary, load_glossary
from .step1_planning import plan_research
from .step2_search_retrieval import search_and_retrieve
from .step3_extraction import extract_evidence
from .step4_evidence_merging import merge_evidence
from .step5_evidence_evaluation import evaluate_evidence
from ..report.bundle import tu_state
from ..report.sections import sang_bao_cao_song_ngu, soan_theo_muc
from ..llm.han_muc import la_loi_het_han_muc
from ..report.verify import kiem_tra
from .step6_report_synthesis import synthesize_report
from .progress import ProgressCallback, StepProgress
from .step_budget import StepBudget
from ..search.sua_mat_ky_tu import tai_lai_nguon_mat_ky_tu
from .xep_nguon import diem_lien_quan, chon_nguon_de_doc
from .vong_nghien_cuu import (
    sinh_truy_van_tiep,
    tim_nhanh_thieu,
    do_phu_eec,
    tim_nhanh_thieu_theo_eec,
)


_FROM_CONFIG: object = object()
"""Sentinel cho tham số ``scholarly_provider`` — xem ``__init__``."""


logger = logging.getLogger(__name__)

class DeepResearchAgent:
    """Tác tử đơn, module hoá (Bảng 1, trục 'Cấu trúc tác tử').

    Mỗi phụ thuộc (LLM, search, browser fallback, embedding, glossary) được
    tiêm qua constructor để dễ thay thế bằng fake/mimic trong test tích hợp
    mà không cần API key thật — xem ``tests/test_orchestrator_integration.py``.
    """

    def __init__(
        self,
        *,
        config: Optional[AppConfig] = None,
        report_llm: Optional[LLMClient] = None,
        scoring_llm: Optional[LLMClient] = None,
        extraction_llm: Optional[LLMClient] = None,
        search_provider: Optional[SearchProvider] = None,
        browser_fallback_provider: Optional[SearchProvider] = None,
        scholarly_provider: Optional[SearchProvider] | object = _FROM_CONFIG,
        embedding_model: Optional[EmbeddingModel] = None,
        glossary: Optional[Glossary] = None,
        on_step: Optional[ProgressCallback] = None,
    ) -> None:
        self.on_step = on_step
        self.config = config or load_config()
        self.report_llm = report_llm or get_report_llm()
        # Bước 3 có thể dùng mô hình riêng (llm.extraction_chon). Khi tiêm
        # report_llm (test) mà không tiêm extraction_llm thì dùng chung —
        # không dựng client thật từ config sau lưng test.
        if extraction_llm is not None:
            self.extraction_llm = extraction_llm
        elif report_llm is not None:
            self.extraction_llm = report_llm
        else:
            self.extraction_llm = get_extraction_llm() or self.report_llm
        # Model chấm điểm dựng LƯỜI (khi cần) chứ không dựng ở constructor:
        # test tích hợp chỉ tiêm report_llm, dựng sẵn ở đây là bắt mọi test
        # phải có cấu hình provider chấm điểm hợp lệ dù không chạy tới đó.
        self._scoring_llm = scoring_llm
        self.search_provider = search_provider or get_search_provider()
        self.browser_fallback_provider = browser_fallback_provider or (
            get_browser_fallback_provider() if self.config.search.browser_fallback_enabled else None
        )
        # KHÁC quy ước `x or factory()` của các phụ thuộc trên, có chủ đích:
        # với nhánh học thuật thì ``None`` phải mang nghĩa "tắt hẳn", nếu
        # không thì một test tiêm search provider fake vẫn sẽ gọi thật ra
        # api.openalex.org ở bước 2 — mất tính chất "test chạy không cần mạng
        # và không cần khoá API". Sentinel ``_FROM_CONFIG`` phân biệt "không
        # truyền" với "truyền None để tắt".
        if scholarly_provider is _FROM_CONFIG:
            self.scholarly_provider = get_scholarly_provider(self.config.search.scholarly)
        else:
            self.scholarly_provider = scholarly_provider  # type: ignore[assignment]
        self.embedding_model = embedding_model or get_default_embedding_model()
        self.glossary = (
            glossary
            if glossary is not None
            else load_glossary(
                self._resolve_glossary_path(),
                linh_vuc_path=str(Path(self._resolve_glossary_path()).parent / self.config.report.glossary_linh_vuc),
                khop=self.config.report.glossary_khop,
            )
        )

    def _llm_kiem_pham_vi(self) -> LLMClient:
        vai = self.config.conflict_detection.kiem_pham_vi_llm
        return {"report": self.report_llm, "extraction": self.extraction_llm}.get(vai) or self.scoring_llm

    def bat_nhat_ky_llm(self, nhat_ky: Any, run_id: str = "") -> None:
        """Bật ghi prompt/phản hồi thô cho mọi client của tác tử.

        Là lựa chọn của nơi gọi (``cli.py``, API job), không phải hành vi
        ngầm định — cùng nguyên tắc với ``run_logger.save_run``: tác tử thuần
        logic, việc ghi đĩa do nơi gọi quyết định. Client chấm điểm dựng lười
        nên nhật ký được ghi nhớ ở đây và gắn vào lúc nó được dựng.
        """
        self._nhat_ky_llm = (nhat_ky, run_id)
        self._gan_nhat_ky(self.report_llm, "report_llm", self.config.llm.report.provider)
        if self.extraction_llm is not self.report_llm:
            self._gan_nhat_ky(self.extraction_llm, "extraction_llm", self.config.llm.buoc3.provider)
        if self._scoring_llm is not None:
            self._gan_nhat_ky(
                self._scoring_llm, "scoring_llm", self.config.llm.scoring.provider
            )

    def _gan_nhat_ky(self, client: Any, vai_tro: str, provider: str) -> None:
        nhat_ky = getattr(self, "_nhat_ky_llm", None)
        # Fake/mimic trong test không kế thừa LLMClient nên không có phương
        # thức này — bỏ qua thay vì bắt mọi fake phải cài thêm.
        if nhat_ky is None or not hasattr(client, "gan_nhat_ky"):
            return
        client.gan_nhat_ky(
            nhat_ky[0], vai_tro=vai_tro, run_id=nhat_ky[1], provider=provider
        )

    def _resolve_glossary_path(self) -> str:
        from pathlib import Path

        repo_root = Path(__file__).resolve().parents[3]
        return str((repo_root / "config" / self.config.report.glossary_path).resolve())

    def _emit(self, event: StepProgress) -> None:
        """Gọi ``on_step``, nuốt mọi lỗi của nó.

        Có chủ đích: một lần chạy thật tiêu tốn token và vài phút chờ; để nó
        sập chỉ vì hàng đợi SSE của UI bị đầy hay client đã ngắt kết nối là
        đánh đổi sai. Kênh tiến độ là phần phụ trợ, không phải phần bắt buộc
        của pipeline.
        """
        if self.on_step is None:
            return
        try:
            self.on_step(event)
        except Exception:  # noqa: BLE001 — xem docstring
            pass

    @contextmanager
    def _step(self, step: int, code: str, label: str) -> Iterator[dict[str, int]]:
        """Phát ``started`` → chạy thân bước → phát ``done`` (hoặc ``failed``).

        Thân bước nhận một dict rỗng để ghi số đo vào; số đo đó đi kèm sự kiện
        ``done``. Nhờ ``failed`` mà UI chỉ đúng bước đã vỡ thay vì chỉ báo
        "chạy thất bại" — với pipeline 6 bước gọi API ngoài thì biết vỡ ở bước
        nào là phần lớn công việc chẩn đoán.
        """
        self._emit(StepProgress(step=step, code=code, label=label, state="started"))
        stats: dict[str, int] = {}
        try:
            # Gắn số bước vào mọi lượt gọi mô hình bên trong bước. Không bật
            # nhật ký thì đây gần như miễn phí (chỉ set một contextvar).
            with boi_canh_llm(buoc=step):
                yield stats
        except Exception as exc:
            self._emit(
                StepProgress(
                    step=step,
                    code=code,
                    label=label,
                    state="failed",
                    error=f"{type(exc).__name__}: {exc}"[:500],
                )
            )
            raise
        self._emit(
            StepProgress(
                step=step, code=code, label=label, state="done", stats=dict(stats)
            )
        )

    @property
    def scoring_llm(self) -> LLMClient:
        """Model phân xử bất đồng — tách khỏi model viết báo cáo (mục 5.5)."""
        if self._scoring_llm is None:
            self._scoring_llm = get_scoring_llm()
            self._gan_nhat_ky(
                self._scoring_llm, "scoring_llm", self.config.llm.scoring.provider
            )
        return self._scoring_llm

    def _bang_chung_khong_tinh(self, state) -> set[str]:
        """Bằng chứng không tính vào EEC/IR: nguồn mạng xã hội ở chế độ
        ``search.nguon_mxh: danh_dau`` (ở ``loai_bo`` chúng không bao giờ thành
        bằng chứng; ở ``giu_nguyen`` thì tính như cũ)."""
        if self.config.search.nguon_mxh != "danh_dau":
            return set()
        mxh = {
            s.id for s in state.sources
            if la_mang_xa_hoi(s.url or s.domain, self.config.search.mien_mang_xa_hoi)
        }
        return {e.id for e in state.evidence if e.source_id in mxh}

    def run(self, query: str) -> PipelineState:
        state = PipelineState()
        # Giữ tham chiếu để nơi gọi lưu được phần đã làm khi run() vỡ giữa
        # chừng — lần chạy 17/10/2026 vỡ ở bước 6 và mất trắng 30 lượt đọc
        # nguồn đã trả tiền.
        self.trang_thai_dang_chay = state
        step_budget = StepBudget(self.config.workflow_limits.max_steps)

        # Bước 1 — Lập kế hoạch
        # Quỹ đạo truy vấn (kế hoạch + truy vấn viết lại) đóng băng cùng
        # snapshot nguồn — search/snapshot_ke_hoach.py.
        so_ke_hoach = SoKeHoach(self.config.snapshot.thu_muc, self.config.snapshot.che_do)
        with self._step(1, "planning", "Lập kế hoạch nghiên cứu") as stats:
            ke_hoach_cu = so_ke_hoach.ke_hoach(query)
            if ke_hoach_cu is not None:
                state.plan = ke_hoach_cu
            else:
                state.plan = plan_research(
                    query, self.report_llm, min_sub_queries=self.config.workflow_limits.min_queries
                )
                so_ke_hoach.luu_ke_hoach(query, state.plan)
            state.steps_taken += 1
            stats["so_truy_van_con"] = len(state.plan.sub_queries)
            stats["ke_hoach_tu_snapshot"] = so_ke_hoach.da_dung_ke_hoach

        # ------------------------------------------------------------------
        # Bước 2 + 3 — VÒNG NGHIÊN CỨU
        #
        # Điều kiện chạy tiếp là số đo xác định (mặc định: EEC của các nhận
        # định trọng yếu ≥ k, đề cương §5.6), không phải phán đoán của mô hình: nhờ vậy câu "vòng 2 chạy
        # vì nhánh X chỉ có 1 nguồn" luôn kiểm chứng lại được từ dữ liệu lần
        # chạy. Riêng NỘI DUNG truy vấn vòng sau do mô hình viết lại.
        #
        # Ba điều kiện dừng, kiểm theo thứ tự này: hết trần vòng, hết ngân
        # sách bước, và vòng vừa rồi không thu được nguồn mới nào (nếu thiếu
        # điều kiện thứ ba thì một nhánh không bao giờ tìm được nguồn sẽ chạy
        # tới hết trần và tốn tiền ở mọi vòng).
        # ------------------------------------------------------------------
        ke_hoach_vong: ResearchPlan = state.plan
        truy_van_da_dung: list[str] = []
        # Nguồn đã thu nhưng chưa đọc ở vòng trước (vượt hạn mức đọc) — vẫn là
        # ứng viên, xếp hạng chung với nguồn mới của vòng sau.
        cho_doc: list = []
        # Truy vấn vòng 1 lấy từ kế hoạch (bước 1), không phải do vòng lặp viết lại.
        truy_van_vong_nay_do_llm = False
        do_phu_truoc: Optional[float] = None
        so_mxh_bo_qua = 0
        vong = 1
        while True:
            ap_dung_san = vong == 1
            nhan = "Tìm kiếm và truy hồi nguồn" + ("" if vong == 1 else f" (vòng {vong})")
            with self._step(2, "search", nhan) as stats:
                ket_qua_tim = search_and_retrieve(
                    ke_hoach_vong,
                    self.search_provider,
                    self.config.workflow_limits,
                    max_results_per_query=self.config.search.max_results_per_query,
                    browser_fallback=self.browser_fallback_provider,
                    direct_access_domains=self.config.search.direct_access_domains,
                    known_direct_urls=self.config.search.known_direct_urls if vong == 1 else [],
                    known_urls=set(state.seen_urls),
                    scholarly_provider=self.scholarly_provider,
                    scholarly_max_results=self.config.search.scholarly.max_results_per_query,
                    fetch_fulltext=self.config.search.scholarly.fetch_fulltext,
                    max_fulltext_fetches=self.config.search.scholarly.max_fulltext_fetches,
                    step_budget=step_budget,
                    vong=vong,
                    ap_dung_san=ap_dung_san,
                )
                # Cộng dồn, không gán đè: bước 2 chỉ trả về nguồn MỚI, nên một
                # vòng tìm tiếp phải nối thêm chứ không thay thế.
                nguon_moi = ket_qua_tim.sources
                state.sources.extend(nguon_moi)
                state.seen_urls.extend(s.url for s in nguon_moi if s.url)
                state.query_log.extend(ket_qua_tim.nhat_ky)
                state.queries_issued += ket_qua_tim.queries_issued
                truy_van_da_dung.extend(t.noi_dung for t in ket_qua_tim.nhat_ky)
                state.steps_taken += 1
                # Truy vấn lỗi nhưng không làm vỡ lần chạy (bước 2 tự bắt, 11/11/2026).
                stats["so_truy_van_loi"] = sum(1 for t in ket_qua_tim.nhat_ky if t.loi)
                stats["vong"] = vong
                stats["so_nguon_moi"] = len(nguon_moi)
                # Ngày đăng do nguồn tự khai (URL, tiền tố đoạn trích, nhãn
                # "Ngày đăng:") — bộ phát hiện bất đồng cần để tách "thông tin
                # đã cập nhật" khỏi "mâu thuẫn" (search/ngay_dang.py).
                stats["so_nguon_tim_duoc_ngay_dang"] = gan_ngay_dang(nguon_moi)
                stats["so_nguon_co_ngay_dang"] = sum(1 for s in state.sources if s.published_at)
                stats["so_nguon"] = len(state.sources)
                stats["so_truy_van_da_goi"] = state.queries_issued
                # Chế độ phát lại: truy vấn không có trong snapshot trả rỗng.
                # Đếm ra để "không tìm thấy nguồn" không bị nhầm với "snapshot
                # thiếu" — hai thứ này dẫn tới hai kết luận khác nhau.
                thieu = getattr(self.search_provider, "thieu", None)
                if thieu is not None:
                    stats["so_truy_van_thieu_snapshot"] = len(thieu)
                # Nguồn không lấy được toàn văn là nguyên nhân số 1 khiến báo cáo
                # ra rỗng một cách "hợp lệ": bộ lọc grounding ở bước 3 loại sạch
                # bằng chứng. Đếm ngay ở đây để UI nói được điều đó.
                stats["so_nguon_thieu_toan_van"] = sum(
                    1 for s in state.sources if not (s.raw_text or "").strip()
                )
                # Tách riêng số nguồn học thuật: nhánh này lặng lẽ trả 0 khi
                # OpenAlex lỗi mạng (provider trả list rỗng thay vì raise, đúng
                # hợp đồng interface), nên nếu không đếm ở đây thì không có cách
                # nào phân biệt "chủ đề không có paper" với "đầu nối chết".
                stats["so_nguon_hoc_thuat"] = sum(
                    1 for s in state.sources if s.source_type is SourceType.SCHOLARLY
                )

            # Bước 3 — Bóc tách thông tin. Hạn mức đọc RIÊNG mỗi vòng, không
            # dùng chung step_budget với bước 2 (xem WorkflowLimits.
            # max_nguon_doc_moi_vong). Ứng viên = nguồn mới + nguồn chờ từ vòng
            # trước; nguồn đã đọc không bao giờ đọc lại.
            gh = self.config.workflow_limits
            ung_vien = list(nguon_moi) + cho_doc
            # Nguồn mạng xã hội ở chế độ loai_bo: không đọc, không thành bằng
            # chứng (search/loai_nguon.py). Vẫn ở lại state.sources để kiểm
            # được agent đã gặp bao nhiêu và bỏ những nguồn nào.
            if self.config.search.nguon_mxh == "loai_bo":
                ung_vien, bo_mxh = tach_nguon_mxh(ung_vien, self.config.search.mien_mang_xa_hoi)
                so_mxh_bo_qua += len(bo_mxh)
            chon = chon_nguon_de_doc(
                query,
                state.plan,
                ung_vien,
                self.embedding_model,
                han_muc=gh.max_nguon_doc_moi_vong,
                nguong=gh.nguong_lien_quan_toi_thieu,
            )
            cho_doc = chon.cho
            # Trước khi đọc: tải lại nguồn bị mất chữ â/Â. Chỉ các nguồn được
            # chọn — trích dẫn nguyên văn sẽ lấy từ chính văn bản này.
            tai_lai = None
            if self.config.search.tai_lai_khi_mat_ky_tu:
                tai_lai = tai_lai_nguon_mat_ky_tu(
                    chon.doc,
                    self.browser_fallback_provider,
                    toi_da=self.config.search.max_tai_lai_moi_vong,
                )
            khoi_phuc_tk = None
            if self.config.search.khoi_phuc_mat_ky_tu:
                from ..preprocessing.khoi_phuc_a import khoi_phuc_nguon

                khoi_phuc_tk = khoi_phuc_nguon(chon.doc)
            ngan_sach_doc = StepBudget(gh.max_nguon_doc_moi_vong)
            nhan3 = "Bóc tách nhận định và bằng chứng" + (
                "" if vong == 1 else f" (vòng {vong})"
            )
            so_bang_chung_truoc = len(state.evidence)
            with self._step(3, "extraction", nhan3) as stats:
                claims, evidence_moi, thong_ke_boc_tach = extract_evidence(
                    state.plan,
                    chon.doc,
                    self.extraction_llm,
                    self.embedding_model,
                    word_segmenter=self.config.preprocessing.word_segmenter,
                    loc_phan_thua=self.config.preprocessing.loc_phan_thua,
                    claim_similarity_threshold=self.config.claim_deduplication.similarity_threshold,
                    step_budget=ngan_sach_doc,
                    claims_da_co=state.claims,
                    bien_the_prompt=self.config.llm.buoc3.prompt_boc_tach,
                    so_khop=self.config.llm.buoc3.so_khop_trich_dan,
                )
                state.claims = claims
                state.evidence.extend(evidence_moi)
                state.extraction_stats = cong_don_thong_ke(
                    state.extraction_stats, thong_ke_boc_tach
                )
                state.steps_taken += 1
                stats["vong"] = vong
                stats["so_nhan_dinh"] = len(state.claims)
                stats["so_bang_chung"] = len(state.evidence)
                # Bằng chứng bị bộ lọc grounding loại là chi phí ẩn của bước này:
                # không đếm thì "model không bịa" và "model bịa nhưng bị loại sạch"
                # nhìn giống nhau ở cả UI lẫn Chương 4.
                stats["so_trich_dan_bi_loai"] = (
                    state.extraction_stats.so_trich_dan_khong_nguyen_van
                )
                stats["so_nguon_json_hong"] = state.extraction_stats.so_nguon_json_hong
                stats["so_nguon_doc"] = len(chon.doc)
                stats["so_nguon_mxh_bo_qua"] = so_mxh_bo_qua
                if tai_lai is not None:
                    stats["so_nguon_mat_chu_a"] = len(tai_lai.phat_hien)
                    stats["so_nguon_tai_lai_duoc"] = len(tai_lai.da_sua)
                if khoi_phuc_tk:
                    stats.update(khoi_phuc_tk)
                stats["so_nguon_cho_vong_sau"] = len(chon.cho)
                stats["so_nguon_duoi_nguong_lien_quan"] = len(chon.duoi_nguong)
                if chon.diem:
                    stats["diem_lien_quan_nguon_doc_thap_nhat"] = round(
                        min(chon.diem[s.id] for s in chon.doc), 3
                    ) if chon.doc else None

            gioi_han = self.config.workflow_limits
            chi_tiet_thieu: Optional[dict[str, dict]] = None
            so_duoi_k: Optional[int] = None
            tieu_chi = gioi_han.tieu_chi_dung
            do_phu: Optional[float] = None
            if tieu_chi in ("eec", "eec_bao_hoa", "eec_nhanh_nguon", "co_dinh", "lien_quan"):
                # Bước 4–5 chạy TẠM ngay trong vòng để có EEC từng nhận định.
                # Với hai baseline, EEC chỉ để GHI (so_nhan_dinh_duoi_k so được
                # giữa các cấu hình TN4), không dùng để chọn nhánh.
                # Không gọi mô hình nên rẻ; kết quả chính thức vẫn tính lại ở
                # bước 4–5 sau vòng lặp trên toàn bộ bằng chứng cuối cùng.
                do_thi_tam, _, cum_tam = merge_evidence(
                    state.claims, state.evidence, state.sources, self.config.evidence_merging
                )
                chi_so_tam = evaluate_evidence(
                    state.claims,
                    do_thi_tam,
                    cum_tam,
                    formula=self.config.evidence_metrics.formula,
                    edge_threshold=self.config.evidence_metrics.edge_threshold,
                    bo_evidence_ids=self._bang_chung_khong_tinh(state),
                )
                khoang_trong, chi_tiet_thieu, so_duoi_k = tim_nhanh_thieu_theo_eec(
                    state.plan,
                    state.claims,
                    state.evidence,
                    state.sources,
                    chi_so_tam,
                    gioi_han.eec_muc_tieu,
                    gioi_han.so_nhan_dinh_trong_yeu_moi_nhanh,
                )
                do_phu = do_phu_eec(
                    state.plan,
                    state.claims,
                    chi_so_tam,
                    gioi_han.eec_muc_tieu,
                    gioi_han.so_nhan_dinh_trong_yeu_moi_nhanh,
                )
                if tieu_chi not in ("eec", "eec_bao_hoa", "eec_nhanh_nguon"):
                    khoang_trong = [
                        SubQueryGap(sub_query_id=sq.id, text=sq.text)
                        for sq in sorted(state.plan.sub_queries, key=lambda q: q.priority)
                    ]
                    chi_tiet_thieu = None
            else:
                khoang_trong = tim_nhanh_thieu(
                    state.plan,
                    state.claims,
                    state.evidence,
                    gioi_han.min_sources_per_sub_query,
                )
            ghi_vong = ThongKeVong(
                vong=vong,
                so_nhanh_thieu=len(khoang_trong),
                truy_van_moi=[sq.text for sq in ke_hoach_vong.sub_queries]
                if vong > 1
                else [],
                so_nguon_moi=len(nguon_moi),
                so_bang_chung_moi=len(state.evidence) - so_bang_chung_truoc,
                so_nhan_dinh_duoi_k=so_duoi_k,
                # Cờ thuộc về truy_van_moi CỦA VÒNG NÀY (sinh ở cuối vòng
                # trước). Trước 07/11/2026 cờ được gán vào bản ghi của vòng
                # trước nên lệch một vòng: vòng 1 báo True, vòng 2 báo False.
                truy_van_do_llm=truy_van_vong_nay_do_llm,
                do_phu_eec=round(do_phu, 4) if do_phu is not None else None,
            )

            if nguon_moi:
                # Dùng lại điểm bước chọn nguồn đã tính (nếu có) — tránh nhúng
                # lại bằng BGE-M3 trên CPU.
                diem_cu = (chon.diem or {}) if "chon" in locals() else {}
                thieu_diem = [s for s in nguon_moi if s.id not in diem_cu]
                diem = {s.id: diem_cu[s.id] for s in nguon_moi if s.id in diem_cu}
                diem.update(diem_lien_quan(query, state.plan, thieu_diem, self.embedding_model))
                cao = sorted(diem.values(), reverse=True)[:5]
                ghi_vong.diem_lien_quan_vong = round(sum(cao) / len(cao), 4) if cao else None

            # Lý do dừng THEO TIÊU CHÍ (khác lý do dừng cứng: trần vòng, ngân
            # sách, không còn nguồn). Ở chế độ ghi đủ vòng chúng chỉ được GHI.
            theo_tieu_chi: Optional[str] = None
            if not khoang_trong:
                theo_tieu_chi = (
                    "moi_nhan_dinh_dat_eec"
                    if tieu_chi in ("eec", "eec_bao_hoa", "eec_nhanh_nguon")
                    else "moi_nhanh_du_nguon"
                )
            elif tieu_chi == "eec_nhanh_nguon" and not tim_nhanh_thieu(
                state.plan, state.claims, state.evidence, gioi_han.min_sources_per_sub_query
            ):
                # EEC chọn nhánh (khoang_trong ở trên), còn quyết định DỪNG theo
                # số nhánh thiếu nguồn — tín hiệu duy nhất dự báo được lợi ích
                # của vòng sau trong TN4 (14/11/2026).
                theo_tieu_chi = "moi_nhanh_du_nguon"
            elif (
                tieu_chi == "eec_bao_hoa"
                and vong > 1
                and do_phu is not None
                and do_phu_truoc is not None
                and do_phu - do_phu_truoc < gioi_han.nguong_bao_hoa
            ):
                theo_tieu_chi = "bao_hoa_eec"
            elif tieu_chi == "lien_quan" and (
                ghi_vong.diem_lien_quan_vong is None
                or ghi_vong.diem_lien_quan_vong < gioi_han.nguong_dung_lien_quan
            ):
                theo_tieu_chi = "lien_quan_duoi_nguong"
            do_phu_truoc = do_phu
            if theo_tieu_chi is not None and vong < gioi_han.so_vong_toi_thieu_dung:
                # Chưa tới vòng được phép dừng theo tiêu chí: ghi lại và chạy tiếp.
                ghi_vong.dung_theo_tieu_chi = theo_tieu_chi
                if not khoang_trong:
                    khoang_trong = [
                        SubQueryGap(sub_query_id=sq.id, text=sq.text)
                        for sq in sorted(state.plan.sub_queries, key=lambda q: q.priority)
                    ]
                theo_tieu_chi = None
            ghi_du = gioi_han.ghi_du_vong and (
                self.config.snapshot.che_do == "ghi"
                or (self.config.snapshot.che_do == "phat_lai" and gioi_han.ghi_du_vong_khi_phat_lai)
            )
            if theo_tieu_chi is not None and ghi_du:
                ghi_vong.dung_theo_tieu_chi = theo_tieu_chi
                if not khoang_trong:
                    # Vẫn viết lại truy vấn cho mọi nhánh để vòng sau có cái
                    # mà ghi vào snapshot.
                    khoang_trong = [
                        SubQueryGap(sub_query_id=sq.id, text=sq.text)
                        for sq in sorted(state.plan.sub_queries, key=lambda q: q.priority)
                    ]
                theo_tieu_chi = None

            if theo_tieu_chi in ("moi_nhan_dinh_dat_eec", "moi_nhanh_du_nguon"):
                ghi_vong.ly_do_dung = theo_tieu_chi
            elif state.evidence and not any(c.sub_query_id for c in state.claims):
                # Không bằng chứng nào gắn được vào nhánh nào: độ bao phủ
                # KHÔNG ĐO ĐƯỢC, không phải bằng 0. Chạy tiếp ở trạng thái này
                # thì mọi vòng đều thấy "mọi nhánh thiếu nguồn" và tốn tiền tới
                # hết trần. Nguyên nhân thường là mô hình trả sub_query_id sai
                # hoặc rỗng — xem ThongKeBocTach.so_muc_id_sai.
                ghi_vong.ly_do_dung = "khong_do_duoc_bao_phu"
            elif vong >= self.config.workflow_limits.max_search_rounds:
                ghi_vong.ly_do_dung = "het_tran_vong"
            elif step_budget.exhausted:
                ghi_vong.ly_do_dung = "het_ngan_sach_buoc"
            elif vong > 1 and not nguon_moi:
                ghi_vong.ly_do_dung = "vong_truoc_khong_thu_duoc_nguon_moi"
            elif theo_tieu_chi is not None:
                ghi_vong.ly_do_dung = theo_tieu_chi

            if ghi_vong.ly_do_dung is not None:
                state.vong_log.append(ghi_vong)
                break

            truy_van_tiep = so_ke_hoach.truy_van_vong(query, vong + 1)
            if truy_van_tiep is not None:
                # Phát lại: dùng đúng truy vấn lần ghi đã phát ở vòng này.
                dung_llm = True
            else:
                truy_van_tiep, dung_llm = sinh_truy_van_tiep(
                    self.report_llm,
                    state.plan,
                    khoang_trong,
                    truy_van_da_dung,
                    claims=state.claims,
                    chi_tiet=chi_tiet_thieu,
                )
                if truy_van_tiep:
                    so_ke_hoach.luu_truy_van_vong(query, vong + 1, truy_van_tiep)
            truy_van_vong_nay_do_llm = dung_llm
            if not truy_van_tiep:
                ghi_vong.ly_do_dung = "khong_sinh_duoc_truy_van_moi"
                state.vong_log.append(ghi_vong)
                break
            state.vong_log.append(ghi_vong)
            # Kế hoạch của vòng sau giữ NGUYÊN id nhánh, chỉ đổi câu truy vấn:
            # cấp id mới thì bằng chứng thu được gắn vào nhánh không có trong
            # kế hoạch và độ bao phủ của nhánh cũ vĩnh viễn không đóng được.
            ke_hoach_vong = state.plan.model_copy(
                update={"sub_queries": truy_van_tiep}
            )
            vong += 1

        state.so_vong = vong

        # Bước 4 — Gộp bằng chứng
        with self._step(4, "merging", "Phát hiện phụ thuộc giữa các bằng chứng") as stats:
            graph, edges, clusters_by_claim = merge_evidence(
                state.claims, state.evidence, state.sources, self.config.evidence_merging
            )
            state.dependency_edges = edges
            state.steps_taken += 1
            stats["so_canh_phu_thuoc"] = len(state.dependency_edges)

        # Bước 5 — Đánh giá bằng chứng (EEC / IR)
        with self._step(5, "evaluation", "Tính EEC/IR") as stats:
            state.metrics = evaluate_evidence(
                state.claims,
                graph,
                clusters_by_claim,
                formula=self.config.evidence_metrics.formula,
                edge_threshold=self.config.evidence_metrics.edge_threshold,
                bo_evidence_ids=self._bang_chung_khong_tinh(state),
            )
            state.steps_taken += 1
            stats["so_nhan_dinh_co_chi_so"] = len(state.metrics)
            # Chú thích tin cậy theo nguồn: tính ở đây vì đây là điểm sớm nhất
            # có đủ ba đầu vào (nguồn, bằng chứng, cạnh phụ thuộc), và tính
            # MỘT lần để báo cáo Markdown lẫn giao diện web đọc chung — lặp
            # phép suy diễn ở hai nơi chính là lỗi đã gặp với EEC/IR.
            state.source_profiles = lap_ho_so_nguon(
                state.sources,
                state.evidence,
                state.dependency_edges,
                self.config.report.domain_categories,
                self.config.search.mien_mang_xa_hoi,
            )
            stats["so_nguon_mang_xa_hoi_co_bang_chung"] = sum(
                1 for h in state.source_profiles
                if h.phan_loai == KHOA_MXH and any(e.source_id == h.source_id for e in state.evidence)
            )
            stats["so_nguon_chua_phan_loai"] = sum(
                1 for h in state.source_profiles if h.phan_loai == KHONG_PHAN_LOAI
            )

        # Bước 6 — Tổng hợp và viết báo cáo song ngữ
        with self._step(6, "report", "Viết báo cáo song ngữ") as stats:
            # Phát hiện bất đồng TRƯỚC khi viết: báo cáo phải biết chỗ nào
            # các nguồn chưa thống nhất thì văn xuôi mới không khẳng định
            # một phía rồi mục cuối lại nói ngược lại.
            conflicts: list[EvidenceConflict] = []
            loi_bat_dong: Optional[str] = None
            if self.config.conflict_detection.enabled:
                # Bước PHỤ: lỗi ở đây (vd Gemini 429, 07/11/2026) không được kéo
                # theo cả lần chạy — phần Claude đã làm (~$0,6) sẽ mất trắng.
                # Báo cáo vẫn viết, kèm dòng "chưa kiểm được bất đồng".
                try:
                    tk_bat_dong: dict = {}
                    conflicts = phat_hien_bat_dong(
                        state.claims,
                        state.evidence,
                        state.dependency_edges,
                        state.sources,
                        self.scoring_llm,
                        max_pairs=self.config.conflict_detection.max_pairs,
                        cach_chon=self.config.conflict_detection.cach_chon,
                        so_cap_moi_luot=self.config.conflict_detection.so_cap_moi_luot,
                        cos_toi_thieu=self.config.conflict_detection.cos_toi_thieu,
                        toi_da_moi_bang_chung=self.config.conflict_detection.toi_da_moi_bang_chung,
                        prompt_phan_xu=self.config.conflict_detection.prompt_phan_xu,
                        loc_lam_tron=self.config.conflict_detection.loc_lam_tron,
                        gop_trung=self.config.conflict_detection.gop_trung,
                        thong_ke=tk_bat_dong,
                    )
                    if self.config.conflict_detection.kiem_pham_vi and conflicts:
                        tk_kpv: dict = {}
                        conflicts, state.bat_dong_bi_loai = kiem_pham_vi(
                            conflicts, state.evidence, state.sources,
                            self._llm_kiem_pham_vi(), thong_ke=tk_kpv,
                        )
                        stats.update({f"kiem_pham_vi_{k}": v for k, v in tk_kpv.items()})
                    if self.config.conflict_detection.gop_chu_de and conflicts:
                        stats["so_nhom_bat_dong"] = gan_nhom_chu_de(
                            conflicts, state.evidence,
                            chung_trich_dan=self.config.conflict_detection.gop_chu_de_chung_trich_dan,
                        )
                    stats["so_bat_dong"] = len(conflicts)
                    stats["so_thong_tin_cap_nhat"] = sum(1 for c in conflicts if c.loai == "cap_nhat")
                    stats.update({f"bat_dong_{k}": v for k, v in tk_bat_dong.items()})
                except Exception as exc:  # noqa: BLE001 — cố ý bắt rộng
                    loi_bat_dong = f"{type(exc).__name__}: {str(exc)[:300]}"
                    stats["loi_phat_hien_bat_dong"] = loi_bat_dong
                    if la_loi_het_han_muc(exc):
                        # Không vỡ lần chạy (phần đã trả tiền giữ lại), nhưng
                        # đánh dấu để chạy hàng loạt dừng cả đợt (08/11/2026:
                        # Gemini 20 request/ngày làm 18/35 câu mất bất đồng).
                        state.het_han_muc = f"phát hiện bất đồng (scoring_llm): {loi_bat_dong}"
                    logger.warning("Bỏ qua phát hiện bất đồng: %s", loi_bat_dong)
            state.conflicts = conflicts
            if self.config.report.synthesis_mode == "per_section":
                # Soạn theo mục + kiểm cơ học. Bundle dựng từ chính state:
                # lớp báo cáo không được đọc gì ngoài nó.
                goi = tu_state(state, self.config, truy_van_goc=query)
                # KHÔNG truyền step_budget: đó là ngân sách lệnh gọi TÌM KIẾM,
                # và thường đã cạn khi tới đây (lần chạy 17/10/2026 dừng vòng vì
                # het_ngan_sach_buoc) — consume() ở mục đầu sẽ ném
                # WorkflowLimitExceeded và mất cả báo cáo. Số lượt gọi ở bước
                # này đã có trần tự nhiên: số nhánh + 1. single_pass cũng không
                # nhận ngân sách.
                theo_muc = soan_theo_muc(
                    goi,
                    self.report_llm,
                    self.glossary,
                    max_nhan_dinh_moi_muc=self.config.report.max_nhan_dinh_moi_muc,
                    an_nhan_dinh_co_so_la=self.config.report.an_nhan_dinh_co_so_la,
                    dat_tieu_de=self.config.report.tieu_de_muc == "dien_dat_lai",
                    bat_dong_trich_hai_ben=self.config.report.bat_dong_trich_hai_ben,
                )
                if self.config.report.bat_dong_trich_hai_ben != "tat" and goi.conflicts:
                    from ..report.verify import bo_sung_ben_kia_bat_dong

                    stats["so_cau_bat_dong_bo_sung_ben_kia"] = bo_sung_ben_kia_bat_dong(
                        theo_muc.tat_ca_cau(), goi.conflicts, goi.bang_chung_theo_id(),
                        {s.id: s.url for s in goi.sources},
                    )
                state.bao_cao_kiem_tra = kiem_tra(
                    theo_muc, goi, cau_hoi=query, tieu_de_nguon=self.config.report.so_tieu_de_la_co_nhe
                )
                state.report = sang_bao_cao_song_ngu(theo_muc, goi)
                # Chế độ theo mục trước 07/11/2026 không điền trường này (chỉ
                # synthesize_report làm) → tỷ lệ nhất quán thuật ngữ §5.7 không
                # đo được trên chế độ mặc định.
                state.report.glossary_terms_used = thuat_ngu_da_dung(state.report, self.glossary)
                state.report.loi_kiem_bat_dong = loi_bat_dong
                stats["so_luot_goi_soan"] = theo_muc.so_luot_goi_mo_hinh
                stats["so_muc_loi"] = len(theo_muc.muc_loi)
                stats["so_nhan_dinh_khong_dua_vao_bao_cao"] = theo_muc.so_nhan_dinh_bo_qua
                stats["so_nhan_dinh_an_chu_vi_so_la"] = theo_muc.so_nhan_dinh_an_chu
                stats["loi_tom_tat"] = theo_muc.loi_tom_tat
                stats["so_cau_bi_loai"] = sum(m.so_cau_bi_loai for m in theo_muc.muc)
                # Số câu không qua được kiểm cơ học là chỉ báo chất lượng đọc
                # được ngay trên UI, không phải thứ chỉ nằm trong log.
                stats["so_cau_so_lieu_lech"] = state.bao_cao_kiem_tra.so_cau_co_so_lieu_lech
                stats["so_cau_so_tu_cau_hoi"] = state.bao_cao_kiem_tra.so_cau_co_so_tu_cau_hoi
                stats["so_cau_so_tu_tieu_de"] = state.bao_cao_kiem_tra.so_cau_co_so_tu_tieu_de
            else:
                state.report = synthesize_report(
                    state.plan,
                    state.claims,
                    state.evidence,
                    state.metrics,
                    state.sources,
                    self.report_llm,
                    self.glossary,
                    conflicts=state.conflicts,
                )
                state.report.loi_kiem_bat_dong = loi_bat_dong
            if state.report is not None:
                state.report.tach_muc_cap_nhat = self.config.report.tach_muc_cap_nhat
            state.steps_taken += 1
            stats["so_cau_co_trich_dan"] = len(state.report.statements)

        return state
