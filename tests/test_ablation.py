"""Test cho thí nghiệm cắt bỏ sáu tín hiệu phụ thuộc (proposal mục 5.4).

Trọng tâm không phải "hàm có chạy không" mà là hai cách đọc kết quả dễ sai:

1. Leave-one-out cho ``delta_eec == 0`` KHÔNG có nghĩa tín hiệu vô dụng —
   có thể nó bị tín hiệu khác trùm lên. Cột ``so_cap_doc_quyen`` phải phân
   biệt được hai trường hợp này, nếu không bảng Chương 4 sẽ dẫn tới kết luận
   "bỏ được tín hiệu X" trong khi thực ra X là tín hiệu duy nhất bắt đúng
   một lớp ca nào đó.
2. Mốc ``khong_tin_hieu`` phải cho đúng EEC = n, IR = 1 — nếu mốc sai thì
   mọi delta trong bảng đều lệch theo.
"""
from __future__ import annotations

from vi_research_agent.config import EvidenceMergingConfig
from vi_research_agent.evaluation.ablation import (
    DAY_DU,
    KHONG_TIN_HIEU,
    TEN_CAC_TIN_HIEU,
    bang_csv,
    cap_chong_lan,
    chay_ablation,
    nhom_theo_claim,
)
from vi_research_agent.models.schemas import (
    ExtractedEvidence,
    Source,
    SourceLanguage,
    SourceType,
)

_QUOTE_DAI = (
    "Chính sách thuế carbon mới được đề xuất sẽ ảnh hưởng đáng kể đến chi phí "
    "sản xuất của ngành thép trong nước theo báo cáo của bộ công thương."
)


def _config() -> EvidenceMergingConfig:
    return EvidenceMergingConfig(
        same_language_similarity_threshold=0.90,
        cross_lingual_similarity_threshold=0.85,
        enable_signals={t: True for t in TEN_CAC_TIN_HIEU},
    )


def _bo_du_lieu() -> tuple[dict[str, list[ExtractedEvidence]], list[Source]]:
    """Một Claim với 4 bằng chứng, dựng sao cho mỗi tín hiệu có vai trò rõ:

    - A và B: cùng tiếng Việt, embedding gần trùng VÀ trùng câu văn →
      hai tín hiệu cùng bắt một cặp (ca chồng lấn).
    - C: bài học thuật dẫn bài D theo danh mục tài liệu tham khảo →
      chỉ ``citation_metadata`` bắt được (ca độc quyền).
    - Không cặp nào khác có quan hệ.
    """
    a = Source(url="https://a.vn/tin", language=SourceLanguage.VI)
    b = Source(url="https://b.vn/tin", language=SourceLanguage.VI)
    c = Source(
        url="https://tapchi.vn/bai-1",
        language=SourceLanguage.VI,
        source_type=SourceType.SCHOLARLY,
        external_ids=["W1"],
        referenced_ids=["W2"],
    )
    d = Source(
        url="https://tapchi.vn/bai-2",
        language=SourceLanguage.VI,
        source_type=SourceType.SCHOLARLY,
        external_ids=["W2"],
        referenced_ids=[],
    )
    ev = [
        ExtractedEvidence(
            source_id=a.id, claim_id="c1", quote=_QUOTE_DAI, embedding=[1.0, 0.0]
        ),
        ExtractedEvidence(
            source_id=b.id, claim_id="c1", quote=_QUOTE_DAI, embedding=[0.99, 0.01]
        ),
        ExtractedEvidence(
            source_id=c.id, claim_id="c1", quote="Một kết quả khác hẳn.", embedding=[0.0, 1.0]
        ),
        ExtractedEvidence(
            source_id=d.id, claim_id="c1", quote="Một kết quả thứ ba.", embedding=[0.0, -1.0]
        ),
    ]
    return {"c1": ev}, [a, b, c, d]


def _theo_ten(ket_qua):
    return {d.ten_cau_hinh: d for d in ket_qua}


def test_moc_khong_tin_hieu_cho_eec_bang_n_va_ir_bang_1() -> None:
    nhom, sources = _bo_du_lieu()
    dong = _theo_ten(chay_ablation(nhom, sources, _config()))[KHONG_TIN_HIEU]

    assert dong.tong_nguon == 4
    assert dong.tong_eec == 4.0
    assert dong.ir_tong_hop == 1.0
    assert dong.so_canh == 0


def test_bat_du_tin_hieu_thi_eec_thap_hon_so_nguon_tho() -> None:
    nhom, sources = _bo_du_lieu()
    day_du = _theo_ten(chay_ablation(nhom, sources, _config()))[DAY_DU]

    assert day_du.tong_eec < day_du.tong_nguon
    assert day_du.so_cum == 2  # {A,B} và {C,D}


def test_tin_hieu_doc_quyen_bo_di_thi_eec_tang() -> None:
    """``citation_metadata`` là tín hiệu duy nhất bắt cặp C-D (hai bài khác
    hẳn nhau về câu chữ, chỉ nhà xuất bản khai là bài này dẫn bài kia)."""
    nhom, sources = _bo_du_lieu()
    theo_ten = _theo_ten(chay_ablation(nhom, sources, _config()))
    bo_no = theo_ten["bo:citation_metadata"]

    assert bo_no.so_cap_doc_quyen == 1
    assert bo_no.delta_eec > 0
    assert bo_no.so_cum == 3  # C và D tách ra thành hai cụm riêng


def test_tin_hieu_bi_trum_len_cho_delta_bang_khong_nhung_van_co_cap_bat_duoc() -> None:
    """Cặp A-B bị cả hai tín hiệu tương đồng bắt, nên bỏ một cái đi KHÔNG
    tách cụm. Bảng phải cho thấy đó là chồng lấn chứ không phải tín hiệu
    chết: ``so_cap_doc_quyen == 0`` trong khi ``chi:<tín hiệu>`` vẫn bắt
    được cặp.

    Lưu ý cách đọc: delta_eec vẫn khác 0 một chút. Đồ thị lấy **max** trọng
    số khi nhiều tín hiệu cùng bắt một cặp, nên bỏ tín hiệu có trọng số cao
    hơn (Jaccard 1.0) để lại trọng số thấp hơn (cosine 0.990) và EEC nhích
    lên. Đây là chênh lệch về MỨC phụ thuộc, không phải về CẤU TRÚC — phân
    biệt hai thứ đó bằng ``so_cum``.
    """
    nhom, sources = _bo_du_lieu()
    theo_ten = _theo_ten(chay_ablation(nhom, sources, _config()))
    day_du = theo_ten[DAY_DU]
    bo_no = theo_ten["bo:republish_or_syndication"]
    bo_doc_quyen = theo_ten["bo:citation_metadata"]
    chi_no = theo_ten["chi:republish_or_syndication"]

    assert bo_no.so_cap_doc_quyen == 0
    assert bo_no.so_cum == day_du.so_cum  # không tách cụm nào
    assert bo_no.delta_eec < 0.01
    # Tín hiệu độc quyền đổi EEC gấp nhiều lần tín hiệu bị trùm lên.
    assert bo_doc_quyen.delta_eec > 10 * bo_no.delta_eec
    assert chi_no.so_cap_phu_thuoc == 1


def test_so_canh_lon_hon_so_cap_khi_nhieu_tin_hieu_trung_nhau() -> None:
    nhom, sources = _bo_du_lieu()
    day_du = _theo_ten(chay_ablation(nhom, sources, _config()))[DAY_DU]

    assert day_du.so_canh > day_du.so_cap_phu_thuoc


def test_chong_lan_dem_dung_cap_bi_hai_tin_hieu_cung_bat() -> None:
    nhom, sources = _bo_du_lieu()
    chong = cap_chong_lan(nhom, sources, _config())

    assert chong[("near_duplicate_same_language", "republish_or_syndication")] == 1
    assert chong[("citation_metadata", "near_duplicate_same_language")] == 0


def test_bang_co_du_dong_cho_moi_cau_hinh() -> None:
    nhom, sources = _bo_du_lieu()
    ket_qua = chay_ablation(nhom, sources, _config())

    # 1 đầy đủ + 6 leave-one-out + 6 only-one + 1 mốc không tín hiệu.
    assert len(ket_qua) == 14
    csv_text = bang_csv(ket_qua)
    assert csv_text.startswith("\ufeff")
    assert len(csv_text.strip().splitlines()) == 15  # 14 dòng + tiêu đề


def test_nhom_theo_claim_khong_tron_bang_chung_cua_hai_claim() -> None:
    """Hai bằng chứng giống hệt nhau nhưng thuộc hai Claim khác nhau không
    được nối: trùng lặp giữa hai Claim không nói gì về tính độc lập của
    Claim nào cả."""
    a = Source(url="https://a.vn", language=SourceLanguage.VI)
    b = Source(url="https://b.vn", language=SourceLanguage.VI)
    ev = [
        ExtractedEvidence(
            source_id=a.id, claim_id="c1", quote=_QUOTE_DAI, embedding=[1.0, 0.0]
        ),
        ExtractedEvidence(
            source_id=b.id, claim_id="c2", quote=_QUOTE_DAI, embedding=[1.0, 0.0]
        ),
    ]
    nhom = nhom_theo_claim(ev)
    assert set(nhom) == {"c1", "c2"}

    day_du = _theo_ten(chay_ablation(nhom, [a, b], _config()))[DAY_DU]
    assert day_du.so_canh == 0
    assert day_du.tong_eec == 2.0


def test_ir_tong_hop_la_tong_eec_chia_tong_nguon() -> None:
    """IR tổng hợp phải là ΣEEC/Σn chứ không phải trung bình cộng IR từng
    Claim: IR có sàn 1/n nên trung bình cộng thiên vị Claim ít nguồn."""
    nhom, sources = _bo_du_lieu()
    day_du = _theo_ten(chay_ablation(nhom, sources, _config()))[DAY_DU]

    assert day_du.ir_tong_hop == day_du.tong_eec / day_du.tong_nguon
