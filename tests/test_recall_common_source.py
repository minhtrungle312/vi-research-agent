"""Test cho harness đo recall — chính harness phải đúng trước khi tin con số.

Đây là code sinh ra một con số sẽ vào luận văn, nên phải pin hai hành vi dễ
sai và dễ làm con số đẹp lên một cách giả tạo:

1. URL thiếu toàn văn KHÔNG được tính là "trượt" (làm recall thấp giả) mà
   cũng KHÔNG được tính là "bắt được" (làm recall cao giả) — phải bị loại
   khỏi mẫu số.
2. Chỉ cạnh nối tới bài GỐC mới đối chiếu với nhãn, vì bộ nhãn mô tả quan hệ
   "URL này với bài gốc".
"""

from __future__ import annotations

import json

from vi_research_agent.evaluation import recall_common_source as rcs

WEIGHT = 0.9
WINDOW = 400

GOC = "https://vidu.vn/goc"
BAN_A = "https://khac-a.vn/bai"
BAN_B = "https://khac-b.vn/bai"


def _cum(duplicates: list[dict], ma: str = "T01") -> dict:
    return {
        "id": ma,
        "original_url": GOC,
        "original_note": "",
        "duplicates": duplicates,
    }


def _bai(cue: str) -> str:
    return (
        "Mo dau bai viet. "
        + cue
        + " Phan con lai cua bai khong lien quan den dau hieu nguon goc."
    )


def test_bat_duoc_khi_hai_ban_cung_so_hieu_van_ban() -> None:
    cum = _cum([{"url": BAN_A, "relation_type": "common_source", "confidence": "cao",
                 "evidence": "cùng công văn"}])
    toan_van = {
        GOC: _bai("Theo Công văn 412/TTg-TCCV của Thủ tướng Chính phủ."),
        BAN_A: _bai("Công văn 412/TTg-TCCV nêu rõ yêu cầu nói trên."),
    }
    bc = rcs.do_recall([cum], toan_van=toan_van, weight=WEIGHT, context_window=WINDOW)

    assert len(bc.canh) == 1
    assert bc.canh[0].bat_duoc is True
    assert bc.canh[0].loai_khoa == ("vb",)
    assert bc.recall == 1.0


def test_truot_khi_khong_co_dau_hieu_chung() -> None:
    cum = _cum([{"url": BAN_A, "relation_type": "common_source", "confidence": "cao",
                 "evidence": "cùng sự kiện"}])
    toan_van = {
        GOC: _bai("Bai viet ve mot chu de chung khong co so lieu dac thu."),
        BAN_A: _bai("Bai khac cung chu de, cung khong co so lieu dac thu."),
    }
    bc = rcs.do_recall([cum], toan_van=toan_van, weight=WEIGHT, context_window=WINDOW)

    assert bc.canh[0].bat_duoc is False
    assert bc.recall == 0.0


def test_thieu_toan_van_bi_loai_khoi_mau_so() -> None:
    """Không có toàn văn thì không kết luận gì được về cạnh đó."""
    cum = _cum(
        [
            {"url": BAN_A, "relation_type": "common_source", "confidence": "cao",
             "evidence": "cùng công văn"},
            {"url": BAN_B, "relation_type": "common_source", "confidence": "cao",
             "evidence": "cùng công văn"},
        ]
    )
    toan_van = {
        GOC: _bai("Theo Công văn 412/TTg-TCCV của Thủ tướng Chính phủ."),
        BAN_A: _bai("Công văn 412/TTg-TCCV nêu rõ yêu cầu nói trên."),
        # BAN_B: chưa tải được
    }
    bc = rcs.do_recall([cum], toan_van=toan_van, weight=WEIGHT, context_window=WINDOW)

    assert len(bc.canh) == 2
    assert len(bc.canh_do_duoc) == 1
    assert bc.recall == 1.0, "cạnh thiếu văn bản không được kéo recall xuống"
    assert BAN_B in bc.url_thieu_van_ban
    thieu = [c for c in bc.canh if c.thieu_van_ban]
    assert [c.url for c in thieu] == [BAN_B]
    assert thieu[0].bat_duoc is False, "thiếu văn bản cũng không được tính là bắt được"


def test_cum_khong_co_nhan_common_source_bi_bo_qua() -> None:
    cum = _cum([{"url": BAN_A, "relation_type": "verbatim", "confidence": "cao",
                 "evidence": "đăng lại nguyên văn"}])
    toan_van = {GOC: _bai("Công văn 412/TTg-TCCV."), BAN_A: _bai("Công văn 412/TTg-TCCV.")}
    bc = rcs.do_recall([cum], toan_van=toan_van, weight=WEIGHT, context_window=WINDOW)

    assert bc.canh == []
    assert bc.recall is None


def test_cap_giua_hai_ban_khong_tinh_la_canh_co_nhan() -> None:
    """Cạnh A–B (không qua bài gốc) chỉ được ghi vào ``cap_nghi_ngo``."""
    cum = _cum(
        [
            {"url": BAN_A, "relation_type": "verbatim", "confidence": "cao", "evidence": ""},
            {"url": BAN_B, "relation_type": "common_source", "confidence": "cao", "evidence": ""},
        ]
    )
    toan_van = {
        GOC: _bai("Bai goc khong nhac so hieu van ban nao."),
        BAN_A: _bai("Công văn 412/TTg-TCCV được dẫn ở đây."),
        BAN_B: _bai("Công văn 412/TTg-TCCV cũng được dẫn ở đây."),
    }
    bc = rcs.do_recall([cum], toan_van=toan_van, weight=WEIGHT, context_window=WINDOW)

    # B có nhãn common_source nhưng không nối được tới GỐC -> trượt.
    assert [c.bat_duoc for c in bc.canh] == [False]
    # Cặp A–B có một đầu mang nhãn common_source nên KHÔNG vào danh sách nghi ngờ.
    assert bc.cap_nghi_ngo == []


def test_cap_nghi_ngo_khi_ca_hai_dau_deu_mang_nhan_khac() -> None:
    cum = _cum(
        [
            {"url": BAN_A, "relation_type": "verbatim", "confidence": "cao", "evidence": ""},
            {"url": BAN_B, "relation_type": "verbatim", "confidence": "cao", "evidence": ""},
            {"url": "https://c.vn/bai", "relation_type": "common_source",
             "confidence": "cao", "evidence": ""},
        ]
    )
    toan_van = {
        GOC: _bai("Bai goc trung tinh."),
        BAN_A: _bai("Công văn 412/TTg-TCCV được dẫn ở đây."),
        BAN_B: _bai("Công văn 412/TTg-TCCV cũng được dẫn ở đây."),
        "https://c.vn/bai": _bai("Bai C trung tinh."),
    }
    bc = rcs.do_recall([cum], toan_van=toan_van, weight=WEIGHT, context_window=WINDOW)

    assert len(bc.cap_nghi_ngo) == 1
    cum_id, _, _, nhan = bc.cap_nghi_ngo[0]
    assert cum_id == "T01"
    assert nhan == "verbatim/verbatim"


def test_nap_toan_van_bo_qua_tep_tai_loi(tmp_path) -> None:
    (tmp_path / "a.json").write_text(
        json.dumps({"url": GOC, "text": "co noi dung"}), encoding="utf-8"
    )
    (tmp_path / "b.json").write_text(
        json.dumps({"url": BAN_A, "text": "", "loi": "403"}), encoding="utf-8"
    )
    (tmp_path / "c.json").write_text("{khong phai json", encoding="utf-8")

    van_ban = rcs.nap_toan_van(tmp_path)

    assert van_ban == {GOC: "co noi dung"}


def test_phu_dau_hieu_chi_dem_mot_phia() -> None:
    cum = _cum(
        [
            {"url": BAN_A, "relation_type": "common_source", "confidence": "cao",
             "evidence": "Dựa trên Công văn 412/TTg-TCCV."},
            {"url": BAN_B, "relation_type": "common_source", "confidence": "cao",
             "evidence": "Cùng một sự kiện, không nêu số hiệu."},
        ]
    )
    bc = rcs.do_phu_dau_hieu([cum])

    assert [c.co_khoa for c in bc.canh] == [True, False]
    assert bc.ty_le_phu == 0.5
    assert dict(bc.phan_bo_loai_khoa()) == {"vb": 1}
