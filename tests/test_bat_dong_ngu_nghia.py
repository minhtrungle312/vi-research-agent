"""Chọn cặp bất đồng theo độ giống nội dung + mốc thời gian (10/11/2026).

Tái hiện hai ca bỏ sót của đợt ghi50: KT-04 (khởi công 12/2026 vs 12/2027) và
KT-05 (biểu thuế áp dụng từ 01/01/2026 vs 01/7/2026).
"""
import pytest

from vi_research_agent.evidence import conflict as C
from vi_research_agent.models.schemas import Claim, EvidenceConflict, ExtractedEvidence


def test_tin_hieu_moc_hieu_ngay_thang_khi_chung_nam():
    a = "biểu thuế 5 bậc sẽ được áp dụng từ kỳ tính thuế năm 2026, tức là từ 01/01/2026"
    b = "Thuế TNCN 2026 áp dụng từ 01/7/2026: biểu thuế rút còn 5 bậc"
    assert not C._tin_hieu_lech_so(a, b), "tín hiệu cũ tắt vì cùng có 2026 — đúng lỗi đã gặp"
    assert C._tin_hieu_lech_moc(a, b)


def test_tin_hieu_moc_khac_nam_cung_thang():
    assert C._tin_hieu_lech_moc("khởi công xây dựng trước ngày 31 tháng 12 năm 2026",
                                "nỗ lực để khởi công dự án vào tháng 12/2027")


def test_tin_hieu_moc_cung_moc_hoac_thang_nam_trong_quy():
    assert not C._tin_hieu_lech_moc("hiệu lực từ 01/7/2026", "có hiệu lực từ ngày 1 tháng 7 năm 2026")
    assert not C._tin_hieu_lech_moc("khởi công tháng 11/2026", "khởi công trong quý IV/2026")


def test_lech_so_bo_qua_nam_va_ngay():
    assert not C._tin_hieu_lech_so_ngoai_moc("năm 2026 tăng 8%", "năm 2025 tăng 8%")
    assert C._tin_hieu_lech_so_ngoai_moc("năm 2026 tăng 8%", "năm 2026 tăng 12%")


def _ev(id_, src, claim, quote, vec):
    return ExtractedEvidence(id=id_, source_id=src, claim_id=claim, quote=quote, embedding=vec)


def test_xep_theo_do_giong_noi_dung_va_gioi_han_moi_bang_chung():
    claims = [Claim(id="c1", text="x", sub_query_id="sq1"), Claim(id="c2", text="y", sub_query_id="sq1")]
    ev = [
        _ev("a", "s1", "c1", "khởi công trước 31/12/2026", [1.0, 0.0, 0.0]),
        _ev("b", "s2", "c2", "khởi công vào tháng 12/2027", [0.95, 0.31, 0.0]),
        # lệch mốc nhưng nói chuyện khác hẳn (cosine thấp) → không vào danh sách
        _ev("c", "s3", "c2", "Quốc hội thông qua ngày 10/11/2024", [0.0, 0.0, 1.0]),
    ]
    cap = C.tim_cap_ung_vien_ngu_nghia(claims, ev, [], max_pairs=10)
    assert [(x.id, y.id) for x, y in cap] == [("a", "b")]
    assert C.tim_cap_ung_vien(claims, ev, [], max_pairs=10), "cách cũ vẫn chạy được (giữ để so sánh)"


def test_chia_luot_va_bo_luot_json_hong(monkeypatch):
    claims = [Claim(id="c1", text="x", sub_query_id="sq1")]
    goi = []

    def _phan_xu(cap, *a, **k):
        goi.append(len(cap))
        if len(goi) == 2:
            raise ValueError("JSON hỏng")
        return [EvidenceConflict(claim_ids=["c1"], evidence_id_a=cap[0][0].id, evidence_id_b=cap[0][1].id)]

    ev = [_ev(f"e{i}", f"s{i}", "c1", f"áp dụng từ 01/{i % 12 + 1}/2026", [1.0, 0.01 * i, 0.0]) for i in range(8)]
    monkeypatch.setattr(C, "phan_xu_cap", _phan_xu)
    kq = C.phat_hien_bat_dong(claims, ev, [], [], llm=None, cach_chon="ngu_nghia", max_pairs=10, so_cap_moi_luot=4)
    assert goi == [4, 4, 2] and len(kq) == 2, "lượt hỏng bị bỏ, các lượt khác giữ"


def test_moi_luot_deu_hong_thi_bao_loi(monkeypatch):
    claims = [Claim(id="c1", text="x", sub_query_id="sq1")]
    ev = [_ev(f"e{i}", f"s{i}", "c1", f"áp dụng từ 01/{i + 1}/2026", [1.0, 0.01 * i, 0.0]) for i in range(3)]
    monkeypatch.setattr(C, "phan_xu_cap", lambda *a, **k: (_ for _ in ()).throw(ValueError("hỏng")))
    with pytest.raises(ValueError):
        C.phat_hien_bat_dong(claims, ev, [], [], llm=None, cach_chon="ngu_nghia", max_pairs=10)


def test_cau_hinh_mac_dinh_dung_ngu_nghia():
    from vi_research_agent.config import load_config

    load_config.cache_clear()
    c = load_config().conflict_detection
    assert (c.cach_chon, c.max_pairs, c.so_cap_moi_luot) == ("ngu_nghia", 60, 20)
