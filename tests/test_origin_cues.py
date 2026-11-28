"""Kiểm thử việc trích khoá nguồn gốc (``evidence/origin_cues.py``).

Các ca DƯƠNG được dựng theo đúng dạng dấu hiệu của 9 cạnh gán nhãn
``common_source`` trong ``data/eval/cap_trung_lap_tieng_viet.json`` (mỗi ca
ghi rõ id cụm tương ứng). Văn bản ở đây do tôi viết lại theo dạng dấu hiệu
đó, KHÔNG phải nội dung thật của các bài — nên các test này kiểm chứng logic
trích khoá, không phải độ chính xác trên dữ liệu thật (việc đó cần chạy
detector trên toàn văn các URL, xem data/eval/ghi_chu_phuong_phap.md).

Các ca ÂM quan trọng ngang ca dương: tín hiệu này nối cạnh theo lớp tương
đương nên một khoá quá lỏng sẽ gộp cả cụm và kéo EEC xuống sai hàng loạt.
"""
from vi_research_agent.evidence.origin_cues import extract_origin_keys


# --- Khoá vb: số hiệu văn bản (mẫu theo cụm C08) -------------------------


def test_legal_document_number_is_shared_across_two_phrasings():
    a = extract_origin_keys(
        "Thủ tướng yêu cầu sơ kết một năm sắp xếp đơn vị hành chính "
        "theo Công văn 412/TTg-TCCV."
    )
    b = extract_origin_keys(
        "Tại Công văn số 412/TTg-TCCV, Thủ tướng đặt thời hạn báo cáo."
    )
    assert "vb:412/ttg-tccv" in a & b


def test_document_number_ignores_trailing_sentence_period():
    """Số hiệu ở cuối câu phải cho cùng khoá với số hiệu giữa câu.

    Đây là hồi quy cho một lỗi thật: dấu chấm hết câu bị bắt vào số hiệu,
    làm loại khoá có độ chính xác cao nhất trượt mất.
    """
    at_end = extract_origin_keys("Nội dung nêu tại Nghị định 12/2026/NĐ-CP.")
    mid = extract_origin_keys("Nghị định 12/2026/NĐ-CP quy định rõ điều này.")
    assert at_end & mid == {"vb:12/2026/nđ-cp"}


def test_bare_number_without_document_type_is_not_a_key():
    """Không có từ chỉ loại văn bản thì không sinh khoá vb.

    Nếu bắt số hiệu "trần" thì mốc ngày dạng ``5/4`` cũng khớp định dạng và
    sẽ nối cạnh sai hàng loạt.
    """
    keys = extract_origin_keys("Tỷ lệ 412/1000 dân số được khảo sát ngày 5/4.")
    assert not any(k.startswith("vb:") for k in keys)


# --- Khoá so: trị số đặc thù (mẫu theo cụm C03, C04, C10) ----------------


def test_distinctive_percentage_is_shared():
    a = extract_origin_keys("GDP sáu tháng tăng 8,18%, cao nhất 15 năm.")
    b = extract_origin_keys("Mức tăng nửa đầu năm đạt 8,18% so với cùng kỳ.")
    assert "so:pct:8,18" in a & b


def test_round_percentages_are_not_distinctive():
    """``50%``, ``100%`` bị loại: hai bài độc lập trùng nhau là chuyện thường."""
    keys = extract_origin_keys("Khoảng 50% doanh nghiệp gặp khó, giải ngân đạt 100%.")
    assert not any(k.startswith("so:") for k in keys)


def test_grouped_thousands_match_plain_digits():
    """``85.000`` và ``85000`` phải cho cùng khoá (mẫu theo cụm C10)."""
    a = extract_origin_keys("Thiệt hại khoảng 85.000 tỷ đồng.")
    b = extract_origin_keys("Tổng thiệt hại 85000 tỷ đồng được ghi nhận.")
    assert "so:num:85000" in a & b


def test_integer_needs_a_unit_to_count_as_statistic():
    with_unit = extract_origin_keys("Vụ việc khiến 409 người thiệt mạng.")
    without_unit = extract_origin_keys("Tài liệu dài 409 và được lưu trữ.")
    assert "so:num:409" in with_unit
    assert not any(k.startswith("so:") for k in without_unit)


def test_percentage_does_not_also_emit_a_decimal_key():
    keys = extract_origin_keys("Tăng trưởng đạt 8,18% trong kỳ.")
    assert "so:pct:8,18" in keys
    assert "so:dec:8,18" not in keys


def test_english_and_vietnamese_number_formats_give_the_same_key():
    """Mẫu theo cụm C04 — bài Xinhua tiếng Anh cùng số liệu gốc với bài Việt.

    Đây là ca đau nhất của tín hiệu ``cross_lingual_equivalence``: hai bài
    KHÔNG dịch của nhau nên detector dịch-tương-đương đúng khi không nối
    cạnh, mà kết luận "hai xác nhận độc lập" vẫn sai. Chuẩn hoá lối viết số
    là cách bắt được nó mà không cần dịch máy.
    """
    vi = extract_origin_keys("GDP sáu tháng tăng 8,18%, thiệt hại 85.000 tỷ đồng.")
    en = extract_origin_keys(
        "GDP expanded 8.18 percent in the first half, with 85,000 billion dong at stake."
    )
    assert "so:pct:8,18" in vi & en
    assert "so:num:85000" in vi & en


# --- Khoá cq: cơ quan + mốc thời gian (mẫu theo cụm C11, C04) ------------


def test_organization_and_date_together_form_a_key():
    a = extract_origin_keys(
        "Theo số liệu Cục Thống kê công bố ngày 3/7/2026, kinh tế phục hồi."
    )
    b = extract_origin_keys("Cục Thống kê cho biết hôm 3/7/2026 rằng đà tăng tiếp tục.")
    assert "cq:cục thống kê|03/07/2026" in a & b


def test_organization_alone_is_not_a_key():
    keys = extract_origin_keys("Bộ Tài chính đang xây dựng dự thảo về thuế.")
    assert not any(k.startswith("cq:") for k in keys)


def test_date_alone_is_not_a_key():
    keys = extract_origin_keys("Sự việc xảy ra ngày 3/7/2026 tại khu công nghiệp.")
    assert not any(k.startswith("cq:") for k in keys)


def test_different_organizations_on_the_same_date_do_not_match():
    """Hai bài cùng ngày nhưng khác cơ quan nguồn thì KHÔNG phụ thuộc nhau."""
    a = extract_origin_keys("Cục Thống kê công bố ngày 3/7/2026 số liệu tăng trưởng.")
    b = extract_origin_keys("Bộ Tài chính họp ngày 3/7/2026 về dự toán ngân sách.")
    assert not (a & b)


def test_full_date_also_matches_day_month_only_form():
    """Mẫu theo cụm C11: một bài ghi ``ngày 5/4``, bài kia ghi ``05/4/2025``."""
    a = extract_origin_keys("Văn phòng Chính phủ thông báo ý kiến chỉ đạo ngày 5/4.")
    b = extract_origin_keys("Theo thông báo của Văn phòng Chính phủ ngày 05/4/2025.")
    assert "cq:văn phòng chính phủ|05/04" in a & b


def test_organization_aliases_normalize_to_one_key():
    """``Thủ tướng Chính phủ`` và ``Thủ tướng`` phải cho cùng tên chuẩn.

    Và ``Thủ tướng Chính phủ`` không được đồng thời sinh khoá ``chính phủ``
    — tên lồng bên trong bị tiêu thụ khi quét.
    """
    long_form = extract_origin_keys("Thủ tướng Chính phủ ký ban hành ngày 5/4/2025.")
    short_form = extract_origin_keys("Thủ tướng ký ban hành văn bản ngày 5/4/2025.")
    assert "cq:thủ tướng|05/04/2025" in long_form & short_form
    assert not any(k.startswith("cq:chính phủ") for k in long_form)


def test_statistics_agency_rename_is_treated_as_one_body():
    """``Tổng cục Thống kê`` (tên cũ) và ``Cục Thống kê`` (tên sau sắp xếp)."""
    old = extract_origin_keys("Tổng cục Thống kê công bố ngày 3/7/2026.")
    new = extract_origin_keys("Cục Thống kê công bố ngày 3/7/2026.")
    assert old & new


# --- Biên ----------------------------------------------------------------


def test_empty_and_cueless_text_yield_no_keys():
    assert extract_origin_keys("") == set()
    assert extract_origin_keys("Người dân phản ánh tình trạng ùn tắc kéo dài.") == set()


def test_combining_and_precomposed_diacritics_give_the_same_keys():
    """NFC/NFD: hai nguồn mã hoá dấu khác nhau vẫn phải khớp được.

    Trượt ca này nghĩa là tín hiệu hỏng ngẫu nhiên theo nguồn dữ liệu —
    loại lỗi rất khó truy khi chạy pipeline thật.
    """
    import unicodedata

    text = "Cục Thống kê công bố ngày 3/7/2026 mức tăng 8,18%."
    assert extract_origin_keys(unicodedata.normalize("NFC", text)) == extract_origin_keys(
        unicodedata.normalize("NFD", text)
    )
