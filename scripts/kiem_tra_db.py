"""Kiểm khói trên CSDL THẬT: ghi một lần chạy giả rồi đọc lại, so từng byte.

    python scripts/kiem_tra_db.py            # chạy rồi tự xoá dữ liệu giả
    python scripts/kiem_tra_db.py --giu      # giữ lại để tự soi bằng SQL

Vì sao cần script này dù bộ test đã xanh: test chạy trên SQLite, phần riêng
của MySQL chỉ được kiểm bằng cách so **chuỗi DDL sinh ra** — chưa lần nào
chạm máy chủ thật. Bốn thứ chỉ hỏng trên máy chủ thật và hỏng trong im lặng:

* dấu tiếng Việt + emoji: nếu cột không phải utf8mb4 thì chữ biến thành ``?``
  mà không ai báo lỗi;
* bài dài quá 64 KB: ``TEXT`` cắt cụt, ``MEDIUMTEXT`` thì không — và với
  ``sql_mode`` không có ``STRICT_TRANS_TABLES`` thì MySQL cắt trong im lặng;
* ``DATETIME(6)``: mất phần micro giây thì hai lần chạy trong cùng một giây
  không còn phân biệt được thứ tự;
* blob embedding: sai endian/định dạng thì vector đọc ra vẫn là số, chỉ là
  số khác — kiểu sai không bao giờ ném exception.

Đi qua đúng đường thật: ``save_run`` ghi JSON → ``nap_tep`` nạp vào DB, chứ
không tự dựng hàng ORM (làm thế thì bỏ qua đúng đoạn dễ sai nhất).
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sqlalchemy import select  # noqa: E402
from sqlalchemy.engine import make_url  # noqa: E402

from vi_research_agent.config import load_config  # noqa: E402
from vi_research_agent.db import (  # noqa: E402
    database_url,
    doc_env,
    make_engine,
    nap_llm_jsonl,
    nap_tep,
    session_scope,
    tao_bang,
    xoa_run,
)
from vi_research_agent.db import models as m  # noqa: E402
from vi_research_agent.db.importer import mo_goi_embedding  # noqa: E402
from vi_research_agent.llm.nhat_ky import NhatKyLLM  # noqa: E402
from vi_research_agent.models.schemas import (  # noqa: E402
    BilingualReport,
    CitedStatement,
    Claim,
    EvidenceMetrics,
    ExtractedEvidence,
    PipelineState,
    ResearchPlan,
    Source,
    SubQuery,
)
from vi_research_agent.pipeline.run_logger import save_run  # noqa: E402

# Chuỗi thử: dấu tiếng Việt đủ loại + emoji (4 byte, chỉ utf8mb4 chứa được).
CHU_THU = "Tỉ lệ bao phủ đạt 92% — nghiên cứu ở Huế, Đắk Lắk, Quảng Ngãi 🇻🇳📊"
VEC_THU = [0.5, -0.25, 1.0 / 3.0]
BAI_DAI = "Điều 1. Quy định chung về bảo hiểm y tế toàn dân. " * 2000  # > 64 KB


def _state() -> PipelineState:
    sq = SubQuery(id="sq1", text=CHU_THU, priority=1)
    src = Source(
        id="s1",
        url="https://vnexpress.net/kiem-tra-khoi?id=1",
        title=CHU_THU,
        raw_text=BAI_DAI,
        language="vi",
    )
    claim = Claim(id="c1", text=CHU_THU, sub_query_id="sq1")
    ev = ExtractedEvidence(
        id="e1", source_id="s1", claim_id="c1", quote=CHU_THU, embedding=VEC_THU
    )
    return PipelineState(
        plan=ResearchPlan(original_query=CHU_THU, sub_queries=[sq]),
        sources=[src],
        claims=[claim],
        evidence=[ev],
        metrics=[
            EvidenceMetrics(
                claim_id="c1",
                raw_source_count=1,
                effective_evidence_count=1.0,
                independence_ratio=1.0,
            )
        ],
        report=BilingualReport(
            query=CHU_THU,
            summary_vi=CHU_THU,
            summary_en="Coverage reached 92%.",
            statements=[
                CitedStatement(
                    text_vi=CHU_THU,
                    text_en="Coverage reached 92%.",
                    evidence_ids=["e1"],
                    source_urls=["https://vnexpress.net/kiem-tra-khoi?id=1"],
                    sub_query_id="sq1",
                )
            ],
            evidence_metrics=[
                EvidenceMetrics(
                    claim_id="c1",
                    raw_source_count=1,
                    effective_evidence_count=1.0,
                    independence_ratio=1.0,
                )
            ],
        ),
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--giu", action="store_true", help="không xoá dữ liệu giả")
    parser.add_argument("--env", default=str(ROOT / ".env"))
    args = parser.parse_args()

    for c in doc_env(Path(args.env)):
        print(f"CẢNH BÁO: {c}")
    url_str = database_url()
    url = make_url(url_str)
    print(f"Máy chủ: {url.drivername} {url.host or ''}:{url.port or ''} db={url.database}")

    run_id = "kiemtrakhoi-" + datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    engine = make_engine(url_str)
    tao_bang(engine)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        json_path = save_run(_state(), load_config(), tmp_dir, run_id=run_id)
        nk = NhatKyLLM.cho_run(tmp_dir, run_id)
        nk.ghi(
            {
                "id": f"{run_id}-l00001",
                "buoc": 6,
                "vai_tro": "report_llm",
                "provider": "kiem-tra",
                "model": "mo-hinh-gia",
                "system_prompt": CHU_THU,
                "messages": [{"role": "user", "content": CHU_THU}],
                "response_raw": CHU_THU,
                "parsed_ok": True,
                "at": datetime.now(timezone.utc).isoformat(timespec="microseconds"),
            }
        )
        with session_scope(engine) as s:
            nap_tep(s, json_path)
            so_llm = nap_llm_jsonl(s, run_id, tmp_dir / f"{run_id}.llm.jsonl")

    loi: list[str] = []
    with session_scope(engine) as s:
        src = s.execute(
            select(m.SourceRow).where(m.SourceRow.run_id == run_id)
        ).scalar_one()
        ev = s.execute(
            select(m.EvidenceRow).where(m.EvidenceRow.run_id == run_id)
        ).scalar_one()
        run = s.execute(select(m.Run).where(m.Run.run_id == run_id)).scalar_one()
        call = s.execute(
            select(m.LlmCall).where(m.LlmCall.run_id == run_id)
        ).scalar_one()

        if src.title != CHU_THU:
            loi.append(f"utf8mb4: tiêu đề đọc ra khác chuỗi đã ghi -> {src.title!r}")
        if src.raw_text is None or len(src.raw_text) != len(BAI_DAI):
            do_dai = None if src.raw_text is None else len(src.raw_text)
            loi.append(
                f"MEDIUMTEXT: ghi {len(BAI_DAI)} ký tự, đọc ra {do_dai} — bị cắt cụt"
            )
        vec = mo_goi_embedding(ev.embedding)
        if vec is None or len(vec) != len(VEC_THU):
            loi.append(f"embedding: đọc ra {vec!r}")
        elif max(abs(a - b) for a, b in zip(vec, VEC_THU)) > 1e-6:
            loi.append(f"embedding: sai giá trị -> {vec!r}")
        if run.saved_at is None or run.saved_at.microsecond == 0:
            loi.append(
                f"DATETIME(6): mất phần micro giây (saved_at={run.saved_at!r}) — hai "
                "lần chạy trong cùng một giây sẽ không phân biệt được thứ tự"
            )
        if so_llm != 1 or call.response_raw != CHU_THU:
            loi.append(f"llm_call: nạp {so_llm} dòng, response_raw={call.response_raw!r}")

    if not args.giu:
        with session_scope(engine) as s:
            xoa_run(s, run_id)
        print(f"Đã xoá dữ liệu kiểm khói ({run_id}).")
    else:
        print(f"Giữ lại run_id = {run_id}")

    for l in loi:
        print(f"HỎNG: {l}")
    if loi:
        print(
            "\nBốn lỗi này đều làm mất dữ liệu trong im lặng — sửa cấu hình máy chủ "
            "rồi nạp lại, đừng chạy thực nghiệm trên lược đồ đang cắt chữ."
        )
        return 1
    print("Tất cả kiểm tra ĐẠT: utf8mb4, MEDIUMTEXT, DATETIME(6), embedding, llm_call.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
