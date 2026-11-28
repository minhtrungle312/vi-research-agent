"""TN3 (14/11/2026): lập trường nguồn → EEC trên nguồn ủng hộ → AUC."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from fakes import FakeEmbeddingModel, FakeLLMClient

from vi_research_agent.config import load_config
from vi_research_agent.danh_gia import tn3
from vi_research_agent.models.schemas import Source, SourceLanguage

ROOT = Path(__file__).resolve().parents[1]
CLAIM = "Năm 2023, Việt Nam xuất khẩu 8,2 triệu tấn gạo, cao nhất từ trước đến nay."
CAU = "Năm 2023, Việt Nam xuất khẩu 8,2 triệu tấn gạo, mức cao nhất từ trước tới nay."


def _src(url, text):
    return Source(url=url, title="Gạo", raw_text=text, language=SourceLanguage.VI)


class _Tim:
    def __init__(self, ds):
        self.ds, self.goi = ds, []

    def search(self, query, max_results=8, *, exclude_domains=None, include_domains=None):
        self.goi.append(dict(query=query, max_results=max_results, exclude_domains=exclude_domains))
        return [s.model_copy(deep=True) for s in self.ds]


def _cfg():
    load_config.cache_clear()
    return load_config()


def _chay(ds, payload, chan=("tuoitre.vn",)):
    tim = _Tim(ds)
    llm = FakeLLMClient(json_responses=[payload])
    rec = tn3.xu_ly_nhan_dinh(dict(id="VFC-1", nhan="Supported", claim=CLAIM), search=tim, llm=llm,
                              embedding_model=FakeEmbeddingModel(), chan=list(chan))
    return rec, tim, llm


def test_mau_can_bang_moi_tien_to_va_khong_trung_bai_goc():
    m = tn3.doc_mau(ROOT / "data/eval/tn3_mau_vifactcheck.json")
    it = m["items"]
    assert len(it) == 500 and len({x["url_goc"] for x in it}) == 500
    for n in (20, 100, 300):
        assert sum(x["nhan"] == "Supported" for x in it[:n]) == n // 2
    assert {x["mien_goc"] for x in it} <= set(m["mien_vifactcheck"])
    assert set(m["mien_vifactcheck"]) <= set(tn3.mien_chan(m)) and "huggingface.co" in tn3.mien_chan(m)


def test_chan_mien_goc_mxh_va_kiem_trich_dan():
    ds = [
        _src("https://vietnamnet.vn/a", f"Mở đầu. {CAU} Kết bài."),
        _src("https://tuoitre.vn/b", f"{CAU}"),                       # báo gốc lọt qua API → bị loại
        _src("https://www.facebook.com/x", f"{CAU}"),                  # mạng xã hội
        _src("https://vov.vn/c", "Xuất khẩu gạo năm 2023 đạt 7,1 triệu tấn theo số liệu hải quan."),
        _src("https://laodong.vn/d", "Bài về bóng đá."),
    ]
    payload = {"ket_qua": [
        {"nguon": 1, "lap_truong": "ung_ho", "trich": CAU},
        {"nguon": 2, "lap_truong": "bac_bo", "trich": "Xuất khẩu gạo năm 2023 đạt 7,1 triệu tấn"},
        {"nguon": 3, "lap_truong": "ung_ho", "trich": "câu không có trong nguồn"},
    ]}
    rec, tim, llm = _chay(ds, payload)
    assert tim.goi[0]["exclude_domains"] == ["tuoitre.vn"]
    assert rec["nguon_bi_loai"] == {"mien_bi_chan": 1, "mang_xa_hoi": 1}
    assert [s["url"] for s in rec["sources"]] == ["https://vietnamnet.vn/a", "https://vov.vn/c", "https://laodong.vn/d"]
    lt = rec["lap_truong"]
    assert [x["lap_truong"] for x in lt] == ["ung_ho", "bac_bo", "ung_ho"]
    assert [x["trich_khop"] for x in lt] == [True, True, False]
    # nguồn 3 bị loại vì trích không khớp; mỗi nhóm một bằng chứng
    assert sorted(e["claim_id"] for e in rec["evidence"]) == [tn3.ID_BAC_BO, tn3.ID_UNG_HO]
    assert all(e["embedding"] for e in rec["evidence"])
    assert "NHẬN ĐỊNH:" in llm.calls[0]["messages"][0].content and llm.calls[0]["system"] == tn3.PROMPT_LAP_TRUONG


def test_nguon_bo_sot_va_lap_truong_la_thanh_khong_ro():
    ds = [_src("https://a.vn/1", CAU), _src("https://b.vn/2", CAU)]
    lt = tn3.doc_lap_truong({"ket_qua": [{"nguon": 1, "lap_truong": "dong_y", "trich": CAU}, {"nguon": 9}]}, ds, {})
    assert [x["lap_truong"] for x in lt] == ["khong_ro", "khong_ro"] and lt[1].get("bo_sot")


def test_bai_dang_lai_dem_mot_nguon_doc_lap_dem_hai():
    cfg = _cfg()
    kw = dict(formula=cfg.evidence_metrics.formula, edge_threshold=cfg.evidence_metrics.edge_threshold)
    sao = [_src("https://a.vn/1", f"Theo hải quan, {CAU} Ngành gạo khởi sắc."), _src("https://b.vn/2", f"Theo hải quan, {CAU} Ngành gạo khởi sắc.")]
    p = {"ket_qua": [{"nguon": i, "lap_truong": "ung_ho", "trich": CAU} for i in (1, 2)]}
    d_sao = tn3.dac_trung(_chay(sao, p, chan=())[0], cfg.evidence_merging, **kw)
    khac = [_src("https://a.vn/1", f"Theo hải quan, {CAU}"),
            _src("https://c.vn/3", "Bộ Nông nghiệp cho biết cả năm 2023 lượng gạo xuất khẩu lên 8,2 triệu tấn, kỷ lục mới.")]
    p2 = {"ket_qua": [{"nguon": 1, "lap_truong": "ung_ho", "trich": CAU},
                      {"nguon": 2, "lap_truong": "ung_ho", "trich": "lượng gạo xuất khẩu lên 8,2 triệu tấn, kỷ lục mới"}]}
    d_khac = tn3.dac_trung(_chay(khac, p2, chan=())[0], cfg.evidence_merging, **kw)
    assert d_sao["n_ung_ho"] == d_khac["n_ung_ho"] == 2
    assert d_sao["eec_ung_ho"] < 1.5 < d_khac["eec_ung_ho"], (d_sao["eec_ung_ho"], d_khac["eec_ung_ho"])
    assert d_sao["y"] == 1 and d_sao["diem_n"] == 2


def test_khong_nguon_nao_van_ra_ban_ghi_rong():
    rec, _, llm = _chay([], {})
    assert rec["sources"] == [] and llm.calls == []
    cfg = _cfg()
    d = tn3.dac_trung(rec, cfg.evidence_merging, formula=cfg.evidence_metrics.formula, edge_threshold=0.5)
    assert d["n_ung_ho"] == 0 and d["eec_ung_ho"] == 0.0


def test_auc_xu_ly_hoa_va_bootstrap_ghep_cap():
    assert tn3.auc([3, 2, 1, 0], [1, 1, 0, 0]) == 1.0
    assert tn3.auc([1, 1, 1, 1], [1, 0, 1, 0]) == 0.5
    assert abs(tn3.auc([2, 1, 1, 0], [1, 1, 0, 0]) - 0.875) < 1e-12
    df = pd.DataFrame(dict(y=[1, 1, 0, 0] * 20, a=[3, 2, 1, 0] * 20, b=[1, 1, 1, 1] * 20))
    r = tn3.bootstrap_auc(df, "a", "b", B=200)
    assert r["auc"] == 1.0 and abs(r["hieu"] - 0.5) < 1e-12 and r["p_mot_phia"] == 0.0


def test_ece_hieu_chinh_tot_hon_khi_dac_trung_co_tin_hieu():
    rng = np.random.default_rng(0)
    y = np.tile([1, 0], 200)
    df = pd.DataFrame(dict(y=y, tot=y * 2 + rng.integers(0, 2, 400), nhieu=rng.integers(0, 3, 400),
                           nua=np.where((np.arange(400) // 2) % 2 == 0, "A", "B")))
    assert tn3.ece_hieu_chinh(df, "tot")["brier"] < tn3.ece_hieu_chinh(df, "nhieu")["brier"]


def test_tavily_truyen_exclude_domains():
    from vi_research_agent.search.tavily_provider import TavilySearchProvider

    class _Client:
        def search(self, **kw):
            self.kw = kw
            return {"results": []}

    p = object.__new__(TavilySearchProvider)
    p._client = _Client()
    p.search("q", exclude_domains=["tuoitre.vn"])
    assert p._client.kw["exclude_domains"] == ["tuoitre.vn"]
    p.search("q")
    assert p._client.kw["exclude_domains"] == []


def test_chan_theo_bai_goc_bo_dung_bai_va_ban_chep_giu_bai_khac_cung_bao():
    vang = "Theo Bộ Nông nghiệp, năm 2023 Việt Nam xuất khẩu 8,2 triệu tấn gạo, mức cao nhất từ trước tới nay. Giá gạo bình quân tăng."
    ds = [
        _src("https://www.tuoitre.vn/xuat-khau-gao-2023.htm?utm=x", f"{vang} Kết bài."),   # đúng bài gốc
        _src("https://baomoi.com/copy.htm", f"Tin đăng lại: {vang}"),                    # bản chép đoạn vàng
        _src("https://tuoitre.vn/bai-khac.htm", "Bài khác cùng báo: lượng gạo xuất khẩu cả năm lên 8,2 triệu tấn, kỷ lục."),  # giữ
        _src("https://tavily.com/x", f"{CAU}"),                                         # trang công cụ tìm
        _src("https://vov.vn/c", "Hải quan cho biết gạo xuất khẩu năm ngoái đạt 8,2 triệu tấn."),
    ]
    item = dict(id="VFC-2", nhan="Supported", claim=CLAIM, url_goc="https://tuoitre.vn/xuat-khau-gao-2023.htm",
                bang_chung_vang=vang)
    tim = _Tim(ds)
    llm = FakeLLMClient(json_responses=[{"ket_qua": []}])
    rec = tn3.xu_ly_nhan_dinh(item, search=tim, llm=llm, embedding_model=FakeEmbeddingModel(), chan=list(tn3.MIEN_DU_LIEU))
    assert rec["nguon_bi_loai"] == {"bai_goc": 1, "ban_sao_bai_goc": 1, "trang_cong_cu_tim": 1}
    assert [s["url"] for s in rec["sources"]] == ["https://tuoitre.vn/bai-khac.htm", "https://vov.vn/c"]
    assert rec["che_do_chan"] == "bai_goc" and rec["phien_ban_prompt"] == "v3"
    assert [x["ly_do"] for x in rec["nguon_bo"]] == ["bai_goc", "ban_sao_bai_goc", "trang_cong_cu_tim"]
    noi_dung = llm.calls[0]["messages"][0].content + llm.calls[0]["system"]
    assert "Giá gạo bình quân" not in noi_dung, "bằng chứng vàng không được lọt vào prompt"


def test_che_do_mien_khong_bo_ban_chep_va_tu_choi_che_do_la():
    vang = "Theo Bộ Nông nghiệp, năm 2023 Việt Nam xuất khẩu 8,2 triệu tấn gạo, mức cao nhất từ trước tới nay."
    item = dict(id="VFC-3", nhan="Supported", claim=CLAIM, url_goc="https://tuoitre.vn/a.htm", bang_chung_vang=vang)
    rec = tn3.xu_ly_nhan_dinh(item, search=_Tim([_src("https://baomoi.com/copy", vang)]), llm=FakeLLMClient(json_responses=[{}]),
                              embedding_model=FakeEmbeddingModel(), chan=["tuoitre.vn"], che_do_chan="mien")
    assert len(rec["sources"]) == 1 and rec["che_do_chan"] == "mien"
    import pytest

    with pytest.raises(ValueError):
        tn3.xu_ly_nhan_dinh(item, search=_Tim([]), llm=FakeLLMClient(), embedding_model=FakeEmbeddingModel(), chan=[], che_do_chan="x")


def test_prompt_v3_yeu_cau_cung_su_viec_va_xu_ly_bai_bac_bo():
    p = tn3.PROMPT_LAP_TRUONG
    assert "BƯỚC 1" in p and "BÀI NHẮC LẠI ĐỂ BÁC BỎ" in p
    assert "BÀI NHẮC LẠI ĐỂ BÁC BỎ" not in tn3.PROMPT_LAP_TRUONG_V2 and "BƯỚC 1" in tn3.PROMPT_LAP_TRUONG_V2
