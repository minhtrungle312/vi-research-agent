"""Test bóc tách PDF.

Fixture là PDF dựng bằng tay (``_pdf_toi_gian``) chứ không phải file nhị phân
đi kèm repo: PDF viết bằng tay đọc được ngay trong test nên khi nó vỡ thì thấy
luôn nguyên nhân, còn file nhị phân thì không ai biết bên trong có gì.

Hành vi được pin là hành vi mà khi sai sẽ làm MẤT bằng chứng một cách im lặng:
PDF không đọc được phải cho "" để nguồn đi tiếp như nguồn thiếu toàn văn (đã
có ``so_nguon_thieu_toan_van`` đếm), tuyệt đối không raise giữa lần chạy.
"""

from __future__ import annotations

from vi_research_agent.preprocessing.pdf_text import extract_pdf_text, is_pdf_bytes


def _pdf_toi_gian(dong: list[str]) -> bytes:
    """PDF 1 trang, font Helvetica, mỗi phần tử ``dong`` là một dòng text."""
    ops = "BT /F1 12 Tf 50 700 Td 14 TL\n" + "".join(f"({d}) Tj T*\n" for d in dong) + "ET"
    objs = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R "
        "/Resources << /Font << /F1 5 0 R >> >> >>",
        f"<< /Length {len(ops)} >>\nstream\n{ops}\nendstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    out = "%PDF-1.4\n"
    offsets: list[int] = []
    for so, body in enumerate(objs, 1):
        offsets.append(len(out))
        out += f"{so} 0 obj\n{body}\nendobj\n"
    xref_at = len(out)
    out += f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n"
    out += "".join(f"{o:010d} 00000 n \n" for o in offsets)
    out += f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref_at}\n%%EOF\n"
    return out.encode("latin-1")


def test_doc_duoc_text_cua_pdf() -> None:
    pdf = _pdf_toi_gian(["Xuat khau thep sang EU giam 12% nam 2024.", "Nguon: bao cao nganh."])
    text = extract_pdf_text(pdf)
    assert "Xuat khau thep sang EU giam 12% nam 2024." in text
    assert "Nguon: bao cao nganh." in text


def test_noi_lai_tu_bi_gach_noi_cuoi_dong() -> None:
    """Từ bị ngắt dòng phải được nối lại, nếu không câu dẫn không khớp nguyên
    văn với bất kỳ chuỗi nào bước 3 rút ra và bộ lọc grounding loại oan."""
    pdf = _pdf_toi_gian(["Xuat khau thep giam do co che dieu chinh bien gioi car-", "bon cua EU."])
    assert "carbon" in extract_pdf_text(pdf)


def test_ngat_dong_thuong_van_la_hai_dong() -> None:
    """Đối chứng cho test trên: pdfium chỉ dùng U+FFFE cho chỗ gạch nối bị bỏ,
    ngắt dòng thường nó trả "\r\n". Nhờ phân biệt được nên mới nối liền được
    từ bị gạch nối mà không dính hai dòng rời vào nhau."""
    text = extract_pdf_text(_pdf_toi_gian(["Dong thu nhat.", "Dong thu hai."]))
    assert "\ufffe" not in text and "\ufeff" not in text
    assert text.splitlines() == ["Dong thu nhat.", "Dong thu hai."]


def test_pdf_hong_tra_ve_rong_chu_khong_raise() -> None:
    assert extract_pdf_text(b"%PDF-1.4\nrac khong phai cau truc pdf") == ""


def test_khong_phai_pdf_tra_ve_rong() -> None:
    assert extract_pdf_text(b"<html><body>khong phai pdf</body></html>") == ""


def test_nhan_dien_pdf_theo_chu_ky_dau_tep() -> None:
    """Quyết định theo magic bytes, không theo Content-Type — nhiều cổng thông
    tin trong nước khai báo sai loại theo cả hai chiều."""
    assert is_pdf_bytes(_pdf_toi_gian(["x"])) is True
    assert is_pdf_bytes(b"<!DOCTYPE html>") is False
    assert is_pdf_bytes(b"") is False


def test_ton_trong_tran_so_trang() -> None:
    pdf = _pdf_toi_gian(["Trang dau tien."])
    assert extract_pdf_text(pdf, max_pages=0) == ""
