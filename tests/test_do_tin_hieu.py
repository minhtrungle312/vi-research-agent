"""Test cho phép đo precision/recall từng tín hiệu trên bộ nhãn.

Ba hành vi được pin vì cả ba đều là chỗ dễ báo cáo ra số sai trong Chương 4:
thiếu mô hình nhúng phải ra "chưa đo được" chứ không ra 0; thiếu tập âm phải
ra precision ``None`` chứ không ra 1.0; và cặp thiếu văn bản phải bị loại
khỏi mẫu số chứ không kéo recall xuống.
"""
from __future__ import annotations

import json
from pathlib import Path

from vi_research_agent.config import EvidenceMergingConfig
from vi_research_agent.evaluation.do_tin_hieu import (
    CapCoNhan,
    bang_ket_qua,
    do_tin_hieu,
    nap_cap_co_nhan,
)
from vi_research_agent.models.schemas import SourceLanguage

_DOAN_GOC = (
    "Theo Công văn số 412/TTg-TCCV của Thủ tướng Chính phủ, các bộ ngành phải "
    "hoàn tất rà soát biên chế trước ngày 30 tháng 9 năm nay."
)
_DOAN_SAO = (
    "Các bộ ngành phải hoàn tất rà soát biên chế trước ngày 30 tháng 9, theo "
    "Công văn số 412/TTg-TCCV của Thủ tướng Chính phủ vừa ban hành."
)
_DOAN_DOC_LAP = (
    "Phóng viên có mặt tại hiện trường ghi nhận hàng trăm hộ dân đã di dời "
    "trong đêm, theo lời kể của ông Trần Văn B, tổ trưởng dân phố."
)


def _cap(a: str, b: str, phu_thuoc: bool, cum_id: str = "C01") -> CapCoNhan:
    return CapCoNhan(
        cum_id=cum_id,
        url_a="https://bao-a.vn/bai",
        url_b="https://bao-b.vn/bai",
        van_ban_a=a,
        van_ban_b=b,
        ngon_ngu_a=SourceLanguage.VI,
        ngon_ngu_b=SourceLanguage.VI,
        phu_thuoc=phu_thuoc,
    )


def _theo_ten(bao_cao):
    return {r.tin_hieu: r for r in bao_cao.ket_qua}


def test_thieu_mo_hinh_nhung_thi_bao_chua_do_duoc_chu_khong_tra_0() -> None:
    bao_cao = do_tin_hieu([_cap(_DOAN_GOC, _DOAN_SAO, True)])
    r = _theo_ten(bao_cao)["near_duplicate_same_language"]

    assert r.do_duoc is False
    assert r.recall is None
    assert r.duong_bat_duoc == 0 and r.duong_bo_sot == 0  # không đếm gì cả
    assert "ma_hoa" in r.ly_do_khong_do


def test_co_ma_hoa_thi_tin_hieu_tuong_dong_do_duoc() -> None:
    """``ma_hoa`` giả: hai đoạn cùng nhắc 412/TTg-TCCV cho vector gần trùng."""

    def ma_hoa(text: str) -> list[float]:
        return [1.0, 0.0] if "412/TTg-TCCV" in text else [0.0, 1.0]

    bao_cao = do_tin_hieu(
        [_cap(_DOAN_GOC, _DOAN_SAO, True)],
        config=EvidenceMergingConfig(same_language_similarity_threshold=0.90),
        ma_hoa=ma_hoa,
    )
    r = _theo_ten(bao_cao)["near_duplicate_same_language"]

    assert r.do_duoc is True
    assert r.duong_bat_duoc == 1
    assert r.recall == 1.0


def test_khong_co_tap_am_thi_precision_la_none_chu_khong_phai_1() -> None:
    bao_cao = do_tin_hieu([_cap(_DOAN_GOC, _DOAN_SAO, True)])
    r = _theo_ten(bao_cao)["common_source"]

    assert bao_cao.so_cap_am == 0
    assert r.precision is None
    assert "chưa có tập âm" in "\n".join(bang_ket_qua(bao_cao))


def test_co_tap_am_thi_precision_ra_so() -> None:
    bao_cao = do_tin_hieu(
        [
            _cap(_DOAN_GOC, _DOAN_SAO, True),
            _cap(_DOAN_DOC_LAP, "Một bản tin hoàn toàn khác về giá xăng.", False),
        ]
    )
    r = _theo_ten(bao_cao)["common_source"]

    assert bao_cao.so_cap_am == 1
    assert r.precision is not None
    assert r.am_bat_nham + r.am_dung == 1


def test_cap_thieu_van_ban_bi_loai_khoi_mau_so_va_duoc_dem(tmp_path: Path) -> None:
    """Cặp không có toàn văn lẫn doan_dau_hieu không được tính là 'bỏ sót' —
    detector chưa từng được cho cơ hội trên cặp đó."""
    nhan = tmp_path / "nhan.json"
    nhan.write_text(
        json.dumps(
            {
                "examples": [
                    {
                        "id": "C01",
                        "linh_vuc": "x",
                        "original_url": "https://a.vn/1",
                        "doan_dau_hieu_goc": _DOAN_GOC,
                        "duplicates": [
                            {"url": "https://b.vn/1", "doan_dau_hieu": _DOAN_SAO},
                            {"url": "https://c.vn/1"},  # thiếu văn bản
                        ],
                    }
                ]
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    cap, thieu = nap_cap_co_nhan(nhan)
    assert len(cap) == 1 and thieu == 1

    bao_cao = do_tin_hieu(cap, bo_qua_thieu_van_ban=thieu)
    r = _theo_ten(bao_cao)["common_source"]
    assert r.duong_bat_duoc + r.duong_bo_sot == 1  # mẫu số là 1, không phải 2
    assert bao_cao.bo_qua_thieu_van_ban == 1
    assert "Bỏ qua 1 cặp" in "\n".join(bang_ket_qua(bao_cao))


def test_nap_duoc_ca_tap_am_tu_file_nhan(tmp_path: Path) -> None:
    nhan = tmp_path / "nhan.json"
    nhan.write_text(
        json.dumps(
            {
                "examples": [],
                "cap_doc_lap": [
                    {
                        "id": "AM01",
                        "url_a": "https://a.vn/2",
                        "url_b": "https://b.vn/2",
                        "doan_a": _DOAN_DOC_LAP,
                        "doan_b": "Sở Xây dựng cho biết đã cấp phép 12 công trình.",
                    }
                ],
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    cap, thieu = nap_cap_co_nhan(nhan)
    assert thieu == 0
    assert len(cap) == 1 and cap[0].phu_thuoc is False
