"""TN2: xuất cặp, phương pháp B0–B5, đánh giá, κ, Vendi (danh_gia/tn2.py)."""
import csv
import json

import pytest

from vi_research_agent.danh_gia import tn2


def _run(tmp_path, *, rid="r1", q="CBAM tác động thế nào?"):
    van = "Xuất khẩu thép sang EU giảm 8,18% trong quý đầu năm theo số liệu hải quan công bố hôm qua."
    st = {
        "plan": {"original_query": q, "sub_queries": []},
        "sources": [
            {"id": "a", "url": "https://www.a.vn/bai-1/", "title": "A", "raw_text": van, "language": "vi", "domain": "a.vn"},
            {"id": "b", "url": "https://a.vn/bai-1", "title": "B", "raw_text": van, "language": "vi", "domain": "a.vn"},
            {"id": "c", "url": "https://c.com/x", "title": "C", "raw_text": "Vietnam steel exports to the EU fell by 8 percent in the first quarter.", "language": "other", "domain": "c.com"},
        ],
        "claims": [{"id": "k1", "text": "Xuất khẩu thép giảm"}],
        "evidence": [
            {"id": "e1", "source_id": "a", "claim_id": "k1", "quote": van, "embedding": [1.0, 0.0, 0.0]},
            {"id": "e2", "source_id": "b", "claim_id": "k1", "quote": van, "embedding": [1.0, 0.0, 0.0]},
            {"id": "e3", "source_id": "c", "claim_id": "k1",
             "quote": "Vietnam steel exports to the EU fell by 8 percent in the first quarter.", "embedding": [0.9, 0.43, 0.0]},
        ],
        "metrics": [{"claim_id": "k1", "effective_evidence_count": 2.0}],
    }
    p = tmp_path / f"{rid}.json"
    p.write_text(json.dumps({"run_id": rid, "state": st}, ensure_ascii=False), encoding="utf-8")
    return p


def test_cap_tu_run_dac_trung(tmp_path):
    ds = {(c.sa, c.sb): c for c in tn2.cap_tu_run(_run(tmp_path))}
    ab, ac = ds[("a", "b")], ds[("a", "c")]
    assert ab.nhom == "cung_nhan_dinh" and ab.dac_trung["b1_trung_url_hoac_bam"] == 1.0
    assert ab.dac_trung["b2_minhash"] == 1.0 and ab.dac_trung["cos_cung_ngon_ngu"] == pytest.approx(1.0)
    assert ac.xuyen_ngu, "ngôn ngữ theo đoạn trích: trang 'other' có câu tiếng Anh → en"
    assert ac.dac_trung["cos_xuyen_ngu"] == pytest.approx(0.9 / (0.9**2 + 0.43**2) ** 0.5)
    assert ac.dac_trung["b2_minhash"] < 0.2


def test_xuat_tep_gan_mu_va_doc_lai(tmp_path):
    ds = tn2.cap_tu_run(_run(tmp_path))
    mau, gan_doi = tn2.chon_mau(ds, 10, ty_le_gan_doi=0.5)
    out = tmp_path / "cap.csv"
    tn2.xuat_tep(mau, gan_doi, out, out.with_suffix(".dac_trung.json"))
    with open(out, encoding="utf-8-sig") as f:
        cot = next(csv.reader(f))
    assert not any(("cos" in c) or ("minhash" in c) or ("b1" in c) for c in cot), "CSV gán nhãn không được lộ điểm"
    dt = json.loads(out.with_suffix(".dac_trung.json").read_text(encoding="utf-8"))
    assert set(dt) == {c.cap_id for c in mau}
    assert tn2.doc_nhan([out])[mau[0].cap_id]["nhan"] == ""


def test_nhan_sai_dinh_dang_bao_loi(tmp_path):
    p = tmp_path / "x.csv"
    p.write_text("cap_id,nhan,nhan_2\nabc,D7,\n", encoding="utf-8")
    with pytest.raises(ValueError, match="D0–D4"):
        tn2.doc_nhan([p])


def test_du_doan_tung_phuong_phap():
    d = {"b1_trung_url_hoac_bam": 0.0, "b2_minhash": 0.3, "cos_max": 0.88,
         "cos_cung_ngon_ngu": None, "cos_xuyen_ngu": 0.88, "w_tin_hieu_khac": 0.0}
    assert not tn2.du_doan("B0", d, {}) and not tn2.du_doan("B1", d, {})
    assert tn2.du_doan("B2", d, {"t": 0.25}) and not tn2.du_doan("B2", d, {"t": 0.5})
    assert not tn2.du_doan("B3", d, {"t": 0.9})
    assert tn2.du_doan("B5", d, {"theta": 1.01, "t_cung": 0.9, "t_xuyen": 0.85}), \
        "ngưỡng xuyên ngữ riêng bắt được cặp mà một ngưỡng chung 0.9 bỏ sót"


def test_chia_dev_test_theo_truy_van_tat_dinh():
    assert tn2.tap_cua("CBAM?") == tn2.tap_cua("  cbam? ")


def test_kappa():
    assert tn2.kappa(["D0", "D4", "D4"], ["D0", "D4", "D4"]) == pytest.approx(1.0)
    assert tn2.kappa(["D0", "D4"], ["D4", "D0"]) < 0
    assert tn2.kappa(["D3", "D4", "D0"], ["D4", "D4", "D0"], trong_so="bac_hai") > \
        tn2.kappa(["D0", "D4", "D0"], ["D4", "D4", "D0"], trong_so="bac_hai")


def test_vendi():
    assert tn2.vendi_score([[1, 0], [1, 0], [1, 0]]) == pytest.approx(1.0)
    assert tn2.vendi_score([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == pytest.approx(3.0)


def test_danh_gia_va_so_sanh_eec(tmp_path, monkeypatch):
    run = _run(tmp_path)
    ds = tn2.cap_tu_run(run)
    nhan = {c.cap_id: {"cap_id": c.cap_id, "nhan": "D4" if (c.sa, c.sb) == ("a", "b") else "D0", "nhan_2": ""} for c in ds}
    dt = {c.cap_id: {**c.__dict__} for c in ds}
    monkeypatch.setattr(tn2, "tap_cua", lambda q, r=0.4: "dev")
    kq = tn2.danh_gia(nhan, dt)
    assert kq["so_cap"] == 3 and kq["test"] == 0
    assert kq["phuong_phap"]["B5"]["f1_dev"] == pytest.approx(1.0)
    [ss] = tn2.so_sanh_eec([run], nhan, dt)
    assert ss["eec_that"] == 2 and ss["so_nguon"] == 3 and ss["eec_run"] == 2.0
