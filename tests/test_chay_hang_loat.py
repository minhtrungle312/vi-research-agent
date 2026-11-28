"""Chạy hàng loạt: lưu ngay sau từng câu, chạy lại thì tiếp từ chỗ dừng,
dừng cả đợt khi gặp lỗi hết tiền/khoá."""
import importlib.util
import json
from pathlib import Path

import pytest

from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import BilingualReport, PipelineState

GOC = Path(__file__).resolve().parents[1]


@pytest.fixture
def hl(monkeypatch, tmp_path):
    spec = importlib.util.spec_from_file_location("chay_hang_loat", GOC / "scripts" / "chay_hang_loat.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    monkeypatch.setattr(mod, "GOC", tmp_path)
    da_chay: list[str] = []

    class _AgentGia:
        def __init__(self, config=None):
            self.config = config or load_config()
            self.trang_thai_dang_chay = None

        def bat_nhat_ky_llm(self, nhat_ky, run_id=""):
            pass

        def run(self, query):
            da_chay.append(query)
            self.trang_thai_dang_chay = PipelineState()
            if "HONG" in query:
                raise RuntimeError("lỗi bất kỳ")
            if "HETTIEN" in query:
                raise RuntimeError("Your credit balance is too low to access the Anthropic API")
            st = PipelineState()
            st.report = BilingualReport(query=query)
            if "GEMINI_HET" in query:
                # Bước phụ hết hạn mức: lần chạy XONG nhưng mang cờ.
                st.het_han_muc = "phát hiện bất đồng (scoring_llm): RateLimitError: You exceeded your current quota"
            return st

    monkeypatch.setattr("vi_research_agent.pipeline.orchestrator.DeepResearchAgent", _AgentGia)
    mod.da_chay = da_chay
    return mod


def _cau(tmp_path, *texts):
    p = tmp_path / "cau.json"
    p.write_text(json.dumps([{"id": f"C{i}", "text": t} for i, t in enumerate(texts, 1)], ensure_ascii=False), encoding="utf-8")
    return p


def _so(tmp_path, ten="d"):
    p = tmp_path / "ket_qua" / "hang_loat" / ten / "tien_do.jsonl"
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines()]


def test_luu_tung_cau_va_chay_tiep_bo_qua_cau_da_xong(hl, tmp_path):
    cau = _cau(tmp_path, "một", "HONG hai", "ba")
    runs = tmp_path / "runs"
    assert hl.main([str(cau), "--ten", "d", "--runs-dir", str(runs)]) == 0
    so = _so(tmp_path)
    assert [d["trang_thai"] for d in so] == ["xong", "loi", "xong"]
    assert (tmp_path / "ket_qua/hang_loat/d/C1.md").exists() and (tmp_path / "ket_qua/hang_loat/d/C3.md").exists()
    assert len(list(runs.glob("*.json"))) == 2 and len(list((runs / "do_dang").glob("*.json"))) == 1

    hl.da_chay.clear()
    hl.main([str(cau), "--ten", "d", "--runs-dir", str(runs)])
    assert hl.da_chay == ["HONG hai"], "lần sau chỉ chạy lại câu chưa xong"


def test_loi_het_tien_dung_ca_dot_va_van_ghi_so(hl, tmp_path):
    cau = _cau(tmp_path, "một", "HETTIEN hai", "ba")
    assert hl.main([str(cau), "--ten", "d", "--runs-dir", str(tmp_path / "runs")]) == 3
    assert [d["trang_thai"] for d in _so(tmp_path)] == ["xong", "loi_chan"]
    assert hl.da_chay == ["một", "HETTIEN hai"], "không đốt tiền vào câu thứ ba"


def test_ba_cau_lien_tiep_vo_thi_dung(hl, tmp_path):
    cau = _cau(tmp_path, "HONG 1", "HONG 2", "HONG 3", "bốn")
    assert hl.main([str(cau), "--ten", "d", "--runs-dir", str(tmp_path / "runs")]) == 4
    assert "bốn" not in hl.da_chay


def test_kiem_tra_khong_goi_agent(hl, tmp_path, monkeypatch):
    monkeypatch.setattr(hl.subprocess, "run", lambda *a, **k: type("R", (), {"returncode": 0})())
    cau = _cau(tmp_path, "một")
    assert hl.main([str(cau), "--ten", "d", "--kiem-tra", "--runs-dir", str(tmp_path / "runs")]) == 0
    assert hl.da_chay == []


def test_doc_bo_cau_hoi_theo_linh_vuc():
    import importlib.util as iu

    spec = iu.spec_from_file_location("chl", GOC / "scripts" / "chay_hang_loat.py")
    m = iu.module_from_spec(spec)
    spec.loader.exec_module(m)
    ds = m.doc_cau_hoi(GOC / "data" / "eval" / "bo_cau_hoi_3_linh_vuc.json")
    assert len(ds) == 15 and ds[0]["id"] == "KT-01" and ds[0]["linh_vuc"]



def test_buoc_phu_het_han_muc_luu_cau_do_roi_dung_ca_dot(hl, tmp_path):
    """08/11/2026: Gemini hết 20 request/ngày ở bước bất đồng — đợt cứ chạy tiếp
    và 18/35 câu thiếu bất đồng. Nay: câu đó vẫn lưu 'xong' kèm cờ, đợt dừng."""
    cau = _cau(tmp_path, "một", "GEMINI_HET hai", "ba")
    runs = tmp_path / "runs"
    assert hl.main([str(cau), "--ten", "d", "--runs-dir", str(runs)]) == 3
    so = _so(tmp_path)
    assert [d["trang_thai"] for d in so] == ["xong", "xong"]
    assert "exceeded your current quota" in so[1]["het_han_muc"]
    assert hl.da_chay == ["một", "GEMINI_HET hai"], "câu thứ ba không được chạy"


def test_loi_het_han_muc_gemini_o_buoc_chinh_cung_dung_dot(hl, tmp_path):
    from vi_research_agent.llm.han_muc import la_loi_het_han_muc

    msg = ("RateLimitError: Error code: 429 - Quota exceeded for metric: generate_content_free_tier_requests, "
           "limit: 20 … RESOURCE_EXHAUSTED")
    assert la_loi_het_han_muc(msg) and hl.la_loi_chan(RuntimeError(msg))
    assert la_loi_het_han_muc("Your credit balance is too low to access the Anthropic API")
    assert la_loi_het_han_muc("AccessDenied.Unpurchased") and la_loi_het_han_muc("Arrearage")
    assert not la_loi_het_han_muc("JSONDecodeError: Expecting ',' delimiter")
