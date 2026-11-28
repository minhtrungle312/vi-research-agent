"""Test lớp CSDL. Chạy trên SQLite; phần riêng của MySQL kiểm bằng DDL sinh ra.

Không test được trên MySQL thật ở CI, nên hai thứ dễ sai nhất phải pin bằng
cách khác: kiểu cột MEDIUMTEXT (sai thành TEXT là mất dữ liệu trong im lặng)
kiểm bằng cách biên dịch DDL với dialect MySQL; còn tính nạp-lại-được kiểm
bằng cách nạp hai lần và so số hàng.
"""
from __future__ import annotations

from datetime import datetime, timezone

import pytest
from sqlalchemy import func, select
from sqlalchemy.dialects import mysql
from sqlalchemy.schema import CreateTable

from vi_research_agent.config import load_config
from vi_research_agent.db import models as m
from vi_research_agent.db import doc_env, nap_payload, session_scope, tao_bang
from vi_research_agent.db import models as m
from vi_research_agent.db.importer import (
    chuan_hoa_url,
    dong_goi_embedding,
    mo_goi_embedding,
)
from vi_research_agent.db.session import make_engine
from vi_research_agent.models.schemas import (
    BilingualReport,
    CitedStatement,
    Claim,
    DependencyEdge,
    DependencySignal,
    EvidenceCluster,
    EvidenceMetrics,
    ExtractedEvidence,
    KetQuaKiemTra,
    LoiKiemTra,
    PipelineState,
    ResearchPlan,
    Source,
    SubQuery,
    TruyVanDaPhat,
)
from vi_research_agent.pipeline.run_logger import save_run


@pytest.fixture()
def engine(tmp_path):
    eng = make_engine(f"sqlite:///{tmp_path / 'test.db'}")
    tao_bang(eng)
    return eng


def _payload(tmp_path) -> dict:
    sq = SubQuery(id="sq1", text="Tỉ lệ bao phủ là bao nhiêu?", priority=1)
    s1 = Source(id="s1", url="https://vnexpress.net/bai-a?id=7", raw_text="a" * 100)
    s2 = Source(id="s2", url="https://VnExpress.net/bai-a/?id=7", raw_text="a" * 100)
    claim = Claim(id="c1", text="Tỉ lệ đạt 92%", sub_query_id="sq1")
    e1 = ExtractedEvidence(
        id="e1", source_id="s1", claim_id="c1", quote="đạt 92%", embedding=[0.5, -0.25]
    )
    e2 = ExtractedEvidence(id="e2", source_id="s2", claim_id="c1", quote="đạt 92%")
    state = PipelineState(
        plan=ResearchPlan(original_query="Bao phủ ra sao?", sub_queries=[sq]),
        sources=[s1, s2],
        claims=[claim],
        evidence=[e1, e2],
        dependency_edges=[
            DependencyEdge(
                source_a="s1",
                source_b="s2",
                signal=DependencySignal.NEAR_DUPLICATE_SAME_LANGUAGE,
                weight=0.95,
            )
        ],
        metrics=[
            EvidenceMetrics(
                claim_id="c1",
                raw_source_count=2,
                effective_evidence_count=1.05,
                independence_ratio=0.525,
                clusters=[
                    EvidenceCluster(
                        claim_id="c1",
                        evidence_ids=["e1", "e2"],
                        representative_evidence_id="e1",
                        average_pairwise_weight=0.95,
                    )
                ],
            )
        ],
        query_log=[TruyVanDaPhat(loai="tim_kiem", noi_dung="bao phủ", so_nguon_moi=2)],
        steps_taken=6,
        queries_issued=1,
        bao_cao_kiem_tra=KetQuaKiemTra(
            so_cau=1,
            so_id_khong_ton_tai=1,
            loi=[LoiKiemTra(loai="id_khong_ton_tai", trich_cau="...", chi_tiet="e9")],
        ),
        report=BilingualReport(
            query="Bao phủ ra sao?",
            statements=[
                CitedStatement(
                    claim_id="c1",
                    sub_query_id="sq1",
                    text_vi="Tỉ lệ đạt 92%.",
                    text_en="The rate is 92%.",
                    evidence_ids=["e1", "e2"],
                )
            ],
            summary_vi="Tóm tắt",
            summary_en="Summary",
        ),
    )
    path = save_run(state, load_config(), tmp_path, run_id="20260920T000000Z-test0001")
    import json

    return json.loads(path.read_text(encoding="utf-8"))


def _dem(session, model) -> int:
    return session.execute(select(func.count()).select_from(model)).scalar_one()


def test_nap_day_du_cac_bang(engine, tmp_path):
    payload = _payload(tmp_path)
    with session_scope(engine) as s:
        run_id = nap_payload(s, payload)
    assert run_id == "20260920T000000Z-test0001"

    with session_scope(engine) as s:
        run = s.get(m.Run, run_id)
        assert run.so_nguon == 2 and run.so_bang_chung == 2
        assert run.eec_trung_vi == pytest.approx(1.05)
        assert _dem(s, m.SourceRow) == 2
        assert _dem(s, m.DependencyEdgeRow) == 1
        assert _dem(s, m.EvidenceClusterMember) == 2
        assert _dem(s, m.StatementEvidence) == 2
        assert _dem(s, m.VerificationIssue) == 1
        # report/scoring/local_reader/embedding + extraction_llm/prompt_boc_tach/so_khop_trich_dan (08/11/2026)
    assert _dem(s, m.RunModel) == 7


def test_nap_lai_khong_nhan_ban(engine, tmp_path):
    payload = _payload(tmp_path)
    with session_scope(engine) as s:
        nap_payload(s, payload)
    with session_scope(engine) as s:
        truoc = {t: _dem(s, t) for t in (m.SourceRow, m.EvidenceRow, m.StatementRow)}
    with session_scope(engine) as s:
        nap_payload(s, payload)
    with session_scope(engine) as s:
        sau = {t: _dem(s, t) for t in (m.SourceRow, m.EvidenceRow, m.StatementRow)}
        # config khử trùng theo hash nên vẫn đúng 1 hàng
        assert _dem(s, m.Config) == 1
    assert truoc == sau


def test_nap_lai_khong_xoa_nhan_nguoi_gan(engine, tmp_path):
    """Nhãn người gán là dữ liệu duy nhất không tái tạo được — nạp lại không được đụng."""
    payload = _payload(tmp_path)
    with session_scope(engine) as s:
        run_id = nap_payload(s, payload)
        s.add(
            m.LabelStatementSupport(
                id="lb1",
                run_id=run_id,
                statement_id=f"{run_id}-st0000",
                nhan="duoc_ho_tro",
                labeled_at=datetime.now(timezone.utc).replace(tzinfo=None),
            )
        )
    with session_scope(engine) as s:
        nap_payload(s, payload)
    with session_scope(engine) as s:
        nhan = s.get(m.LabelStatementSupport, "lb1")
        assert nhan is not None and nhan.nhan == "duoc_ho_tro"
        # và nó vẫn trỏ đúng câu, vì statement_id sinh xác định
        assert s.get(m.StatementRow, nhan.statement_id) is not None


def test_url_hash_gop_bien_the_hoa_va_dau_gach_cuoi(engine, tmp_path):
    """Hai biến thể cùng một URL phải cho cùng url_hash, nếu không đồ thị phụ
    thuộc xuyên lần chạy sẽ đếm chúng thành hai nguồn."""
    payload = _payload(tmp_path)
    with session_scope(engine) as s:
        nap_payload(s, payload)
    with session_scope(engine) as s:
        hashes = {r[0] for r in s.execute(select(m.SourceRow.url_hash)).all()}
    assert len(hashes) == 1


def test_khong_gop_url_khac_query_string():
    """Bỏ query string sẽ gộp nhầm hai bài khác nhau — EEC tụt xuống sai."""
    a = chuan_hoa_url("https://x.vn/tin?id=1")
    b = chuan_hoa_url("https://x.vn/tin?id=2")
    assert a != b


def test_embedding_di_ve_nguyen_ven():
    blob, dim = dong_goi_embedding([0.5, -0.25, 0.125])
    assert dim == 3 and len(blob) == 12
    assert mo_goi_embedding(blob) == [0.5, -0.25, 0.125]
    assert dong_goi_embedding(None) == (None, None)


def test_eec_chua_do_duoc_thi_null(engine, tmp_path):
    """Không có nhận định nào thì EEC là 'chưa đo được', không phải 0."""
    payload = _payload(tmp_path)
    payload["state"]["metrics"] = []
    with session_scope(engine) as s:
        run_id = nap_payload(s, payload)
    with session_scope(engine) as s:
        run = s.get(m.Run, run_id)
        assert run.eec_trung_vi is None and run.ir_trung_binh is None


def test_ddl_mysql_dung_mediumtext_va_innodb():
    """TEXT của MySQL chỉ 64 KB và cắt cụt trong im lặng — phải là MEDIUMTEXT."""
    ddl = str(CreateTable(m.SourceRow.__table__).compile(dialect=mysql.dialect()))
    assert "raw_text MEDIUMTEXT" in ddl
    assert "ENGINE=InnoDB" in ddl and "utf8mb4" in ddl
    assert "url VARCHAR(2048)" in ddl

    llm = str(CreateTable(m.LlmCall.__table__).compile(dialect=mysql.dialect()))
    assert "response_raw MEDIUMTEXT" in llm

    run = str(CreateTable(m.Run.__table__).compile(dialect=mysql.dialect()))
    assert "DATETIME(6)" in run and "TIMESTAMP" not in run


def test_doc_env_khong_chet_khi_tep_khong_doc_duoc(tmp_path):
    """Biến môi trường đặt sẵn ở shell vẫn đủ để chạy, nên .env hỏng chỉ được
    cảnh báo — chết ở đây là chặn một đường vẫn dùng được."""
    assert doc_env(tmp_path / "khong-ton-tai.env") == []
    canh_bao = doc_env(tmp_path)  # thư mục: read_text ném OSError
    assert len(canh_bao) == 1 and "Không đọc được" in canh_bao[0]


def test_doc_env_khong_ghi_de_bien_da_co(tmp_path, monkeypatch):
    monkeypatch.setenv("VRA_TEST_KEY", "tu-shell")
    (tmp_path / ".env").write_text('VRA_TEST_KEY="tu-tep"\n', encoding="utf-8")
    assert doc_env(tmp_path / ".env") == []
    import os

    assert os.environ["VRA_TEST_KEY"] == "tu-shell"


def test_hai_lan_chay_khac_nhau_dung_id_cuc_bo_giong_nhau(tmp_path, engine):
    """Hai lần chạy đều sinh id cục bộ "c1"/"e1"/"s1" — lần thứ hai không
    được đâm vào lần thứ nhất, và dữ liệu hai bên không được lẫn.

    Test cũ chỉ nạp CÙNG một lần chạy hai lần (đường xoá-rồi-chèn), nên
    không chạm tới va chạm khoá chính giữa hai lần chạy khác nhau — đó
    đúng là chỗ đã để lọt lỗi lược đồ.
    """
    p1, p2 = _payload(tmp_path), _payload(tmp_path)
    p1["run_id"] = "run-mot"
    p2["run_id"] = "run-hai"
    p2["state"]["claims"][0]["text"] = "Tỉ lệ đạt 71%"

    with session_scope(engine) as s:
        nap_payload(s, p1)
        nap_payload(s, p2)

    with session_scope(engine) as s:
        claims = {
            c.run_id: c.text
            for c in s.execute(select(m.ClaimRow).where(m.ClaimRow.id == "c1"))
            .scalars()
            .all()
        }
        assert claims == {"run-mot": "Tỉ lệ đạt 92%", "run-hai": "Tỉ lệ đạt 71%"}
        thanh_vien = s.execute(
            select(m.EvidenceClusterMember).where(
                m.EvidenceClusterMember.run_id == "run-hai"
            )
        ).scalars().all()
        assert thanh_vien and all(x.run_id == "run-hai" for x in thanh_vien)


def test_nap_nhat_ky_vong_va_cot_vong_cua_truy_van(tmp_path, engine):
    """Vòng nghiên cứu phải xuống DB được, và nạp lại không nhân bản hàng.

    Không có bảng này thì Chương 4 không trả lời được "vòng động tăng độ bao
    phủ hay chỉ tăng chi phí" — số tổng cuối lần chạy không tách được phần
    nào do vòng tìm tiếp mang lại.
    """
    payload = _payload(tmp_path)
    payload["state"]["so_vong"] = 2
    payload["state"]["query_log"] = [
        {"loai": "search", "noi_dung": "truy vấn vòng 1", "so_nguon_moi": 2, "vong": 1},
        {"loai": "search", "noi_dung": "truy vấn vòng 2", "so_nguon_moi": 1, "vong": 2},
    ]
    payload["state"]["vong_log"] = [
        {
            "vong": 1,
            "so_nhanh_thieu": 1,
            "truy_van_moi": [],
            "truy_van_do_llm": True,
            "so_nguon_moi": 2,
            "so_bang_chung_moi": 2,
            "ly_do_dung": None,
        },
        {
            "vong": 2,
            "so_nhanh_thieu": 0,
            "truy_van_moi": ["số liệu hải quan thép EU"],
            "truy_van_do_llm": False,
            "so_nguon_moi": 1,
            "so_bang_chung_moi": 1,
            "ly_do_dung": "moi_nhanh_du_nguon",
        },
    ]

    with session_scope(engine) as s:
        nap_payload(s, payload)
        nap_payload(s, payload)  # nạp lại: phải thay thế, không cộng thêm

    with session_scope(engine) as s:
        vong = s.execute(
            select(m.ResearchRound).order_by(m.ResearchRound.vong)
        ).scalars().all()
        assert [v.vong for v in vong] == [1, 2]
        assert vong[1].truy_van_moi == ["số liệu hải quan thép EU"]
        assert vong[0].truy_van_do_llm is True
        assert vong[1].ly_do_dung == "moi_nhanh_du_nguon"
        assert s.execute(select(m.Run)).scalar_one().so_vong == 2
        assert sorted(
            q.vong for q in s.execute(select(m.QueryLog)).scalars().all()
        ) == [1, 2]



def test_nap_cot_nguon_goc_va_eir_chuan_hoa(tmp_path, engine):
    """Trường mới phải xuống DB; run cũ thiếu trường thì NULL, không phải 0."""
    payload = _payload(tmp_path)
    mts = payload["state"]["metrics"]
    assert mts, "fixture phải có chỉ số"
    mts[0].update({"so_nguon_goc": 1, "eir_chuan_hoa": 0.0, "don_nguon_goc": True})
    for x in mts[1:]:
        for k in ("so_nguon_goc", "eir_chuan_hoa", "don_nguon_goc"):
            x.pop(k, None)
    with session_scope(engine) as s:
        nap_payload(s, payload)
    with session_scope(engine) as s:
        hang = {r.claim_id: r for r in s.execute(select(m.EvidenceMetricRow)).scalars()}
        dau = hang[mts[0]["claim_id"]]
        assert (dau.so_nguon_goc, dau.eir_chuan_hoa, dau.don_nguon_goc) == (1, 0.0, True)
        for x in mts[1:]:
            assert hang[x["claim_id"]].so_nguon_goc is None
