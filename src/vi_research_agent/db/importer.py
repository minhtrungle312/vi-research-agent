"""Nạp ``runs/*.json`` vào CSDL. Chạy lại bao nhiêu lần cũng ra cùng kết quả.

Chiều dữ liệu là một chiều: tệp JSON → DB. Không có đường ngược lại, và
pipeline không bao giờ mở kết nối DB lúc chạy. Xem ``docs/LUU_TRU_DB.md``.

Khử trùng lặp làm theo cách thô nhất mà đúng: xoá sạch mọi hàng thuộc
``run_id`` rồi chèn lại. Không dùng UPSERT từng hàng vì lược đồ sẽ còn đổi
trong quá trình làm luận văn, và UPSERT sai chỗ để lại hàng mồ côi của
phiên bản lược đồ cũ — thứ chỉ lộ ra khi đếm số liệu cho chương kết quả.

Nhóm nhãn người gán không nằm trong đường xoá này (xem ``models.py``).
"""
from __future__ import annotations

import hashlib
import json
import struct
from datetime import datetime, timezone
from pathlib import Path
from statistics import fmean, median
from typing import Any, Iterable, Optional
from urllib.parse import urlsplit, urlunsplit

from sqlalchemy import delete
from sqlalchemy.orm import Session

from . import models as m

PHIEN_BAN_NAP = 1


# --- tiện ích --------------------------------------------------------------


def chuan_hoa_url(url: str) -> str:
    """Chuẩn hoá nhẹ để hai lần chạy nhận ra cùng một trang.

    Chỉ hạ thấp scheme/host và bỏ dấu ``/`` cuối. Cố ý KHÔNG bỏ query string:
    với nhiều trang tin và cổng dữ liệu, tham số truy vấn là thứ phân biệt
    hai bài khác nhau; bỏ nó đi sẽ gộp nhầm hai nguồn độc lập thành một và
    làm EEC tụt xuống sai.
    """
    if not url:
        return ""
    parts = urlsplit(url.strip())
    scheme = parts.scheme.lower()
    netloc = parts.netloc.lower()
    path = parts.path.rstrip("/") or "/"
    return urlunsplit((scheme, netloc, path, parts.query, ""))


def bam(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def url_hash(url: str) -> str:
    return bam(chuan_hoa_url(url)) if url else ""


def dong_goi_embedding(vec: Optional[Iterable[float]]) -> tuple[Optional[bytes], Optional[int]]:
    """float32 little-endian. 4 KB cho vector 1024 chiều, so với ~20 KB JSON."""
    if not vec:
        return None, None
    values = [float(x) for x in vec]
    return struct.pack(f"<{len(values)}f", *values), len(values)


def mo_goi_embedding(blob: Optional[bytes]) -> Optional[list[float]]:
    if not blob:
        return None
    return list(struct.unpack(f"<{len(blob) // 4}f", blob))


def _thoi_diem(value: Any) -> Optional[datetime]:
    """ISO-8601 → datetime naive theo UTC.

    Ép về naive có chủ đích: MySQL ``DATETIME`` không lưu offset, nên nếu để
    lẫn cả aware lẫn naive thì so sánh thời gian giữa các lần chạy sẽ lệch
    đúng bằng múi giờ máy — một lỗi rất khó thấy trong bảng kết quả.
    """
    if value in (None, ""):
        return None
    if isinstance(value, datetime):
        dt = value
    else:
        try:
            dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        except ValueError:
            return None
    if dt.tzinfo is not None:
        dt = dt.astimezone(timezone.utc).replace(tzinfo=None)
    return dt


def _domain(url: str) -> str:
    return urlsplit(url).netloc.lower() if url else ""


def config_hash(config_snapshot: dict[str, Any]) -> str:
    return bam(json.dumps(config_snapshot, sort_keys=True, ensure_ascii=False))


# --- xoá một lần chạy ------------------------------------------------------

# Xoá tường minh từng bảng thay vì dựa vào ON DELETE CASCADE: SQLite mặc định
# TẮT khoá ngoại, nên cascade chỉ chạy trên MySQL và bộ test sẽ xanh giả.


def xoa_run(session: Session, run_id: str) -> None:
    """Xoá mọi hàng sinh ra từ một lần chạy. Không đụng nhóm nhãn người gán."""
    stmt_ids = [
        r[0]
        for r in session.execute(
            m.StatementRow.__table__.select().with_only_columns(
                m.StatementRow.__table__.c.id
            ).where(m.StatementRow.run_id == run_id)
        ).all()
    ]
    if stmt_ids:
        session.execute(
            delete(m.StatementEvidence).where(
                m.StatementEvidence.statement_id.in_(stmt_ids)
            )
        )
    cluster_ids = [
        r[0]
        for r in session.execute(
            m.EvidenceClusterRow.__table__.select().with_only_columns(
                m.EvidenceClusterRow.__table__.c.id
            ).where(m.EvidenceClusterRow.run_id == run_id)
        ).all()
    ]
    if cluster_ids:
        session.execute(
            delete(m.EvidenceClusterMember).where(
                m.EvidenceClusterMember.cluster_id.in_(cluster_ids)
            )
        )
    conflict_ids = [
        r[0]
        for r in session.execute(
            m.ConflictRow.__table__.select().with_only_columns(
                m.ConflictRow.__table__.c.id
            ).where(m.ConflictRow.run_id == run_id)
        ).all()
    ]
    if conflict_ids:
        session.execute(
            delete(m.ConflictClaim).where(
                m.ConflictClaim.conflict_id.in_(conflict_ids)
            )
        )
    for model in (
        m.RunModel,
        m.StepEvent,
        m.QueryLog,
        m.ResearchRound,
        m.ExtractionStats,
        m.LlmCall,
        m.SubQueryRow,
        m.SourceRow,
        m.ClaimRow,
        m.EvidenceRow,
        m.DependencyEdgeRow,
        m.EvidenceMetricRow,
        m.EvidenceClusterRow,
        m.SourceProfileRow,
        m.ConflictRow,
        m.ReportRow,
        m.StatementRow,
        m.UnansweredSubQuery,
        m.Verification,
        m.VerificationIssue,
    ):
        session.execute(delete(model).where(model.run_id == run_id))
    session.execute(delete(m.Run).where(m.Run.run_id == run_id))


# --- nạp -------------------------------------------------------------------


def _statement_id(run_id: str, thu_tu: int) -> str:
    """Id xác định, không ngẫu nhiên: nạp lại cho ra đúng id cũ.

    Cần thế vì ``label_statement_support`` trỏ tới ``statement_id``; nếu id
    đổi mỗi lần nạp thì nhãn người gán mất neo.
    """
    return f"{run_id}-st{thu_tu:04d}"


def nap_payload(
    session: Session,
    payload: dict[str, Any],
    *,
    json_path: Optional[str] = None,
    code_version: Optional[str] = None,
) -> str:
    """Nạp một payload ``save_run`` vào session. Trả về ``run_id``."""
    run_id = payload.get("run_id") or Path(json_path or "").stem
    if not run_id:
        raise ValueError("payload không có run_id và không suy ra được từ tên tệp")

    state = payload.get("state") or {}
    snapshot = payload.get("config_snapshot") or {}
    saved_at = _thoi_diem(payload.get("saved_at"))

    xoa_run(session, run_id)

    # --- config (khử trùng theo hash) ---
    chash = config_hash(snapshot) if snapshot else None
    if chash and session.get(m.Config, chash) is None:
        session.add(
            m.Config(config_hash=chash, json_data=snapshot, first_seen_at=saved_at)
        )

    plan = state.get("plan") or {}
    metrics = state.get("metrics") or []
    eec = [x["effective_evidence_count"] for x in metrics if x.get("effective_evidence_count") is not None]
    ir = [x["independence_ratio"] for x in metrics if x.get("independence_ratio") is not None]

    session.add(
        m.Run(
            run_id=run_id,
            query=plan.get("original_query", "") or (state.get("report") or {}).get("query", ""),
            saved_at=saved_at,
            imported_at=datetime.now(timezone.utc).replace(tzinfo=None),
            status="succeeded" if state.get("report") else "partial",
            config_hash=chash,
            synthesis_mode=(snapshot.get("report") or {}).get("synthesis_mode"),
            schema_version=payload.get("schema_version"),
            code_version=code_version,
            steps_taken=state.get("steps_taken", 0),
            queries_issued=state.get("queries_issued", 0),
            so_vong=state.get("so_vong", 1),
            so_nguon=len(state.get("sources") or []),
            so_nhan_dinh=len(state.get("claims") or []),
            so_bang_chung=len(state.get("evidence") or []),
            so_canh_phu_thuoc=len(state.get("dependency_edges") or []),
            # Không có nhận định nào thì để NULL = "chưa đo được", không phải 0.
            eec_trung_vi=median(eec) if eec else None,
            ir_trung_binh=fmean(ir) if ir else None,
            json_path=json_path,
        )
    )

    # Đẩy hàng run xuống trước: mọi bảng con đều có khoá ngoại tới nó, và
    # trên SQLite (bật PRAGMA foreign_keys) thứ tự chèn phải đúng tại chỗ.
    session.flush()

    # Dòng thời gian từng bước (API ghi vào payload "events" từ 17/10/2026).
    # xoa_run ở trên đã xoá cả các dòng step_event do server đồng bộ trực
    # tiếp; nạp lại từ payload để không mất chúng.
    from ..api.trang_thai import dong_step_event

    for i, row in enumerate(dong_step_event(payload.get("events") or [])):
        session.add(m.StepEvent(id=f"{run_id}-{i}", run_id=run_id, **row))

    for vai_tro, chuoi in (payload.get("model_versions") or {}).items():
        provider, _, model_name = str(chuoi).partition(":")
        session.add(
            m.RunModel(
                run_id=run_id,
                vai_tro=vai_tro[:32],
                provider=provider if model_name else "",
                model=model_name or provider,
            )
        )

    for thu_tu, q in enumerate(state.get("query_log") or []):
        session.add(
            m.QueryLog(
                id=f"{run_id}-q{thu_tu:04d}",
                run_id=run_id,
                thu_tu=thu_tu,
                loai=q.get("loai", ""),
                noi_dung=q.get("noi_dung", ""),
                so_nguon_moi=q.get("so_nguon_moi", 0),
                vong=q.get("vong", 1),
            )
        )

    for v in state.get("vong_log") or []:
        session.add(
            m.ResearchRound(
                run_id=run_id,
                vong=int(v.get("vong", 1)),
                so_nhanh_thieu=v.get("so_nhanh_thieu", 0),
                truy_van_moi=v.get("truy_van_moi") or [],
                truy_van_do_llm=bool(v.get("truy_van_do_llm", False)),
                so_nguon_moi=v.get("so_nguon_moi", 0),
                so_bang_chung_moi=v.get("so_bang_chung_moi", 0),
                so_nhan_dinh_duoi_k=v.get("so_nhan_dinh_duoi_k"),
                ly_do_dung=(v.get("ly_do_dung") or None),
            )
        )

    stats = state.get("extraction_stats")
    if stats:
        session.add(m.ExtractionStats(run_id=run_id, **{
            k: stats.get(k, 0)
            for k in (
                "so_nguon_dua_vao",
                "so_nguon_json_hong",
                "so_muc_thieu_truong",
                "so_muc_id_sai",
                "so_trich_dan_khong_nguyen_van",
                "so_muc_giu_lai",
            )
        }))

    for sq in plan.get("sub_queries") or []:
        session.add(
            m.SubQueryRow(
                id=sq["id"],
                run_id=run_id,
                text=sq.get("text", ""),
                rationale=sq.get("rationale", ""),
                priority=sq.get("priority", 1),
            )
        )

    for s in state.get("sources") or []:
        raw = s.get("raw_text") or ""
        session.add(
            m.SourceRow(
                id=s["id"],
                run_id=run_id,
                url=(s.get("url") or "")[:2048],
                url_hash=url_hash(s.get("url") or ""),
                domain=(s.get("domain") or _domain(s.get("url", "")))[:255] or None,
                title=s.get("title", ""),
                language=s.get("language", "other"),
                source_type=s.get("source_type", "web"),
                venue=(s.get("venue") or "")[:512],
                doi=s.get("doi"),
                fulltext_url=(s.get("fulltext_url") or None),
                retrieved_at=_thoi_diem(s.get("retrieved_at")),
                retrieved_via=(s.get("retrieved_via") or "")[:64],
                published_at=_thoi_diem(s.get("published_at")),
                external_ids=s.get("external_ids") or [],
                referenced_ids=s.get("referenced_ids") or [],
                raw_text=raw,
                raw_text_sha256=bam(raw) if raw else None,
                raw_text_len=len(raw),
            )
        )

    for c in state.get("claims") or []:
        session.add(
            m.ClaimRow(
                id=c["id"],
                run_id=run_id,
                sub_query_id=c.get("sub_query_id"),
                text=c.get("text", ""),
            )
        )

    for e in state.get("evidence") or []:
        blob, dim = dong_goi_embedding(e.get("embedding"))
        session.add(
            m.EvidenceRow(
                id=e["id"],
                run_id=run_id,
                claim_id=e.get("claim_id", ""),
                source_id=e.get("source_id", ""),
                quote=e.get("quote", ""),
                segmented_tokens=e.get("segmented_tokens") or [],
                embedding=blob,
                embedding_dim=dim,
            )
        )

    for i, d in enumerate(state.get("dependency_edges") or []):
        session.add(
            m.DependencyEdgeRow(
                id=f"{run_id}-e{i:05d}",
                run_id=run_id,
                source_a=d.get("source_a", ""),
                source_b=d.get("source_b", ""),
                signal=d.get("signal", ""),
                weight=d.get("weight", 0.0),
                detail=d.get("detail", ""),
            )
        )

    # Hàng con gom lại rồi chèn sau một nhịp flush: lược đồ này cố ý không
    # khai relationship() ORM (chỉ đọc bằng SQL là chính), mà thiếu nó thì
    # SQLAlchemy không tự sắp thứ tự chèn cha trước con.
    thanh_vien_cum: list[tuple[str, str]] = []
    for i, mt in enumerate(metrics):
        session.add(
            m.EvidenceMetricRow(
                run_id=run_id,
                claim_id=mt["claim_id"],
                raw_source_count=mt.get("raw_source_count", 0),
                effective_evidence_count=mt.get("effective_evidence_count", 0.0),
                independence_ratio=mt.get("independence_ratio", 0.0),
                formula=mt.get("formula", "design_effect"),
                so_nguon_goc=mt.get("so_nguon_goc"),
                eir_chuan_hoa=mt.get("eir_chuan_hoa"),
                don_nguon_goc=mt.get("don_nguon_goc"),
            )
        )
        for j, cl in enumerate(mt.get("clusters") or []):
            cid = f"{run_id}-c{i:04d}-{j:03d}"
            session.add(
                m.EvidenceClusterRow(
                    id=cid,
                    run_id=run_id,
                    claim_id=cl.get("claim_id", mt["claim_id"]),
                    representative_evidence_id=cl.get("representative_evidence_id"),
                    average_pairwise_weight=cl.get("average_pairwise_weight", 0.0),
                )
            )
            for ev_id in cl.get("evidence_ids") or []:
                thanh_vien_cum.append((cid, ev_id))

    session.flush()
    for cid, ev_id in thanh_vien_cum:
        session.add(m.EvidenceClusterMember(run_id=run_id, cluster_id=cid, evidence_id=ev_id)
            )

    for p in state.get("source_profiles") or []:
        session.add(
            m.SourceProfileRow(
                run_id=run_id,
                source_id=p["source_id"],
                url=(p.get("url") or "")[:2048],
                ten_hien_thi=(p.get("ten_hien_thi") or "")[:512],
                phan_loai=p.get("phan_loai", "chua_phan_loai"),
                nhan_phan_loai=(p.get("nhan_phan_loai") or "")[:128],
                loai_nguon=p.get("loai_nguon", "web"),
                ngay_cong_bo=p.get("ngay_cong_bo"),
                lay_qua=(p.get("lay_qua") or "")[:64],
                co_toan_van=bool(p.get("co_toan_van")),
                doi=p.get("doi"),
                trung_voi_source_ids=p.get("trung_voi_source_ids") or [],
            )
        )

    report = state.get("report") or {}
    # Bất đồng có thể nằm ở state (nguồn đúng) hoặc chỉ trong report (log cũ
    # ghi trước khi state có trường này).
    conflicts = state.get("conflicts") or report.get("conflicts") or []
    claim_cua_bat_dong: list[tuple[str, str]] = []
    for cf in conflicts:
        session.add(
            m.ConflictRow(
                id=cf["id"],
                run_id=run_id,
                sub_query_id=cf.get("sub_query_id"),
                evidence_id_a=cf.get("evidence_id_a", ""),
                evidence_id_b=cf.get("evidence_id_b", ""),
                source_url_a=(cf.get("source_url_a") or "")[:2048],
                source_url_b=(cf.get("source_url_b") or "")[:2048],
                loai=cf.get("loai", ""),
                mo_ta=cf.get("mo_ta", ""),
                phat_hien_boi=cf.get("phat_hien_boi", ""),
            )
        )
        for claim_id in cf.get("claim_ids") or []:
            claim_cua_bat_dong.append((cf["id"], claim_id))

    session.flush()
    for conflict_id, claim_id in claim_cua_bat_dong:
        session.add(m.ConflictClaim(
                    run_id=run_id, conflict_id=conflict_id, claim_id=claim_id
                )
            )

    if report:
        session.add(
            m.ReportRow(
                run_id=run_id,
                query=report.get("query", ""),
                summary_vi=report.get("summary_vi", ""),
                summary_en=report.get("summary_en", ""),
                generated_at=_thoi_diem(report.get("generated_at")),
                glossary_terms_used=report.get("glossary_terms_used") or [],
            )
        )
        trich_dan_cua_cau: list[tuple[str, str, int]] = []
        for thu_tu, st in enumerate(report.get("statements") or []):
            sid = _statement_id(run_id, thu_tu)
            session.add(
                m.StatementRow(
                    id=sid,
                    run_id=run_id,
                    thu_tu=thu_tu,
                    sub_query_id=st.get("sub_query_id") or None,
                    claim_id=st.get("claim_id") or None,
                    text_vi=st.get("text_vi", ""),
                    text_en=st.get("text_en", ""),
                )
            )
            for k, ev_id in enumerate(st.get("evidence_ids") or []):
                trich_dan_cua_cau.append((sid, ev_id, k))
        session.flush()
        for sid, ev_id, k in trich_dan_cua_cau:
            session.add(
                m.StatementEvidence(statement_id=sid, evidence_id=ev_id, thu_tu=k)
            )

        for gap in report.get("unanswered_sub_queries") or []:
            session.add(
                m.UnansweredSubQuery(
                    run_id=run_id,
                    sub_query_id=gap["sub_query_id"],
                    text=gap.get("text", ""),
                )
            )

    kiem = state.get("bao_cao_kiem_tra")
    if kiem:
        # Log không mang thời điểm kiểm riêng; dùng saved_at làm mốc. Lần
        # kiểm chạy lại sau này (kịch bản demo: sửa lệch một con số) sẽ có
        # verified_at khác nên nằm cạnh chứ không đè lên hàng này.
        verified_at = saved_at or datetime.now(timezone.utc).replace(tzinfo=None)
        session.add(
            m.Verification(
                run_id=run_id,
                verified_at=verified_at,
                nhan="tu_run_log",
                so_cau=kiem.get("so_cau", 0),
                so_cau_khong_trich_dan=kiem.get("so_cau_khong_trich_dan", 0),
                so_id_khong_ton_tai=kiem.get("so_id_khong_ton_tai", 0),
                so_cau_co_so_lieu_lech=kiem.get("so_cau_co_so_lieu_lech", 0),
                so_so_lieu_kiem=kiem.get("so_so_lieu_kiem", 0),
            )
        )
        for i, loi in enumerate(kiem.get("loi") or []):
            session.add(
                m.VerificationIssue(
                    id=f"{run_id}-v{i:04d}",
                    run_id=run_id,
                    verified_at=verified_at,
                    loai=loi.get("loai", ""),
                    sub_query_id=loi.get("sub_query_id", ""),
                    trich_cau=loi.get("trich_cau", ""),
                    chi_tiet=loi.get("chi_tiet", ""),
                )
            )

    return run_id


def nap_tep(
    session: Session, path: Path, *, code_version: Optional[str] = None
) -> str:
    """Nạp một tệp ``runs/<run_id>.json``."""
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return nap_payload(
        session, payload, json_path=str(path), code_version=code_version
    )


def nap_llm_jsonl(session: Session, run_id: str, path: Path) -> int:
    """Nạp ``runs/<run_id>.llm.jsonl`` nếu có. Trả về số dòng đã nạp.

    Tách khỏi ``nap_payload`` vì nhật ký gọi mô hình ghi theo dòng trong lúc
    chạy, còn payload ghi một lần lúc kết thúc — hai nhịp khác nhau, và một
    lần chạy hỏng giữa chừng vẫn còn nhật ký để soi.
    """
    path = Path(path)
    if not path.exists():
        return 0
    session.execute(delete(m.LlmCall).where(m.LlmCall.run_id == run_id))
    n = 0
    # split("\n"), không splitlines(): U+2028 trong nội dung trang cắt đôi dòng
    # JSON và json.loads vỡ (PL-10, 08/11/2026).
    for i, line in enumerate(path.read_text(encoding="utf-8").split("\n")):
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        session.add(
            m.LlmCall(
                id=rec.get("id") or f"{run_id}-l{i:05d}",
                run_id=run_id,
                buoc=rec.get("buoc"),
                vai_tro=rec.get("vai_tro", ""),
                provider=rec.get("provider", ""),
                model=rec.get("model", ""),
                temperature=rec.get("temperature"),
                sub_query_id=rec.get("sub_query_id"),
                system_prompt=rec.get("system_prompt"),
                messages=rec.get("messages"),
                response_raw=rec.get("response_raw"),
                parsed_ok=rec.get("parsed_ok"),
                token_in=rec.get("token_in"),
                token_out=rec.get("token_out"),
                latency_ms=rec.get("latency_ms"),
                error=rec.get("error"),
                at=_thoi_diem(rec.get("at")),
            )
        )
        n += 1
    return n
