# -*- coding: utf-8 -*-
"""Bản nháp luận văn theo Thesis_Template_MSE_FPT University + 'Tham khảo cách trình bày nội dung'.

Quy định áp dụng
* Template: thứ tự phần (2 trang bìa → Tóm tắt ≤150 từ → Lời cảm ơn → Mục lục → Danh mục bảng/
  phụ lục → các chương → Tài liệu tham khảo → Phụ lục); khổ Letter như template; kiểu "biblio"
  (thụt treo) cho tài liệu tham khảo.
* Hướng dẫn trình bày: Times New Roman 12; cách dòng đôi trừ bảng; lề trên/dưới 2,54, trái 3,0,
  phải 2,8 cm; không lùi đầu dòng; số trang bên phải — bìa không đánh, phần đầu i, ii, iii,
  nội dung từ 1, tài liệu tham khảo + phụ lục bắt đầu lại từ 1; mỗi chương sang trang; đề mục
  ≤ 3 cấp; đầu chương có giới thiệu, cuối chương có tóm tắt + chuyển ý.
"""
import re
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

W = "WAITING RESULT"
FONT = "Times New Roman"
d = Document()


# ---------------------------------------------------------------- kiểu chữ
def _font(style, size, bold=None, italic=None):
    style.font.name = FONT; style.font.size = Pt(size); style.font.color.rgb = RGBColor(0, 0, 0)
    if bold is not None: style.font.bold = bold
    if italic is not None: style.font.italic = italic
    rpr = style.element.get_or_add_rPr(); rf = rpr.find(qn("w:rFonts"))
    if rf is None: rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"): rf.set(qn(a), FONT)


S = d.styles
_font(S["Normal"], 12)
pf = S["Normal"].paragraph_format
pf.line_spacing = 2.0; pf.space_before = Pt(12); pf.space_after = Pt(0); pf.first_line_indent = Cm(0)
for ten, sz, it in (("Heading 1", 16, False), ("Heading 2", 14, False), ("Heading 3", 12, True)):
    _font(S[ten], sz, bold=True, italic=it)
    f = S[ten].paragraph_format; f.line_spacing = 1.15; f.space_before = Pt(18 if ten == "Heading 1" else 12)
    f.space_after = Pt(12 if ten == "Heading 1" else 6); f.keep_with_next = True
for ten in ("List Bullet", "List Number"):
    _font(S[ten], 12); S[ten].paragraph_format.line_spacing = 2.0; S[ten].paragraph_format.space_before = Pt(0)


def _style(ten, base="Normal", **kw):
    st = S.add_style(ten, WD_STYLE_TYPE.PARAGRAPH); st.base_style = S[base]; _font(st, kw.get("size", 12), kw.get("bold"), kw.get("italic"))
    f = st.paragraph_format; f.line_spacing = kw.get("ls", 1.0); f.space_before = Pt(kw.get("sb", 0)); f.space_after = Pt(kw.get("sa", 0))
    if kw.get("center"): f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return st


_style("Front Title", size=16, bold=True, ls=1.15, sb=0, sa=18, center=True)           # tiêu đề phần đầu (không vào mục lục)
_style("Table Caption", bold=True, ls=1.15, sb=12, sa=6, center=True)                   # → Danh mục bảng
_style("Figure Caption", italic=True, ls=1.15, sb=4, sa=12, center=True)                # → Danh mục hình
_style("Table Text", size=11, ls=1.0)
_style("Abstract Text", ls=2.0, sb=0, sa=0)                                              # template: "Abstract text" cách dòng đôi
_style("Cover", ls=1.15, center=True)
bib = _style("biblio", ls=1.15, sb=0, sa=8)                                              # template: "biblio"
bib.paragraph_format.left_indent = Cm(1.0); bib.paragraph_format.first_line_indent = Cm(-1.0)


# ---------------------------------------------------------------- trang, lề, số trang
def _le(sec):
    sec.page_width, sec.page_height = Cm(21.59), Cm(27.94)          # Letter — như template
    sec.top_margin = sec.bottom_margin = Cm(2.54); sec.left_margin = Cm(3.0); sec.right_margin = Cm(2.8)
    sec.header_distance = sec.footer_distance = Cm(1.27)


def _so_trang(sec, fmt=None, start=None):
    """fmt=None: không số trang (bìa). fmt='lowerRoman' | 'decimal'; start=1 để đánh lại."""
    sec.footer.is_linked_to_previous = False
    p = sec.footer.paragraphs[0]; p.text = ""; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    sp = sec._sectPr; pg = sp.find(qn("w:pgNumType"))
    if pg is None: pg = OxmlElement("w:pgNumType"); sp.append(pg)
    if fmt:
        pg.set(qn("w:fmt"), fmt)
        if start: pg.set(qn("w:start"), str(start))
        _field(p, "PAGE", "1")


def _field(p, instr, placeholder=""):
    for kind, val in (("begin", None), ("instr", instr), ("separate", None), ("text", placeholder), ("end", None)):
        r = p.add_run()
        if kind == "instr":
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = f" {val} "; r._r.append(e)
        elif kind == "text":
            r.text = val
        else:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind); r._r.append(e)
    return p


def section_moi(fmt=None, start=None):
    sec = d.add_section(WD_SECTION.NEW_PAGE); _le(sec); _so_trang(sec, fmt, start); return sec


_PB = {"cho": False}


def ngat_trang():
    """Đoạn KẾ TIẾP bắt đầu trang mới (page_break_before) — không để lại dòng trống đầu trang."""
    _PB["cho"] = True


def _ap(p):
    if _PB["cho"]:
        p.paragraph_format.page_break_before = True; _PB["cho"] = False
    return p


# ---------------------------------------------------------------- nội dung (cùng API với bản nháp cũ)
# _nghiêng_ chỉ khi dấu _ không dính chữ (tránh nuốt tên kỹ thuật như phat_lai50, tn2_dev).
TOKEN = re.compile(r"(\*\*.+?\*\*|\[\[W(?::[^\]]*)?\]\]|(?<![\w])_[^_\s][^_]*?_(?![\w]))")


def _runs(p, text):
    for part in TOKEN.split(text):
        if not part: continue
        if part.startswith("**"):
            p.add_run(part[2:-2]).bold = True
        elif part.startswith("[[W"):
            note = part[3:-2].lstrip(":").strip()
            r = p.add_run(f"[{W}{' — ' + note if note else ''}]"); r.bold = True; r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        elif part.startswith("_") and part.endswith("_") and len(part) > 2 and TOKEN.fullmatch(part):
            p.add_run(part[1:-1]).italic = True
        else:
            p.add_run(part)
    return p


TOM_TAT_CHUONG = {}   # điền ở dưới
GIOI_THIEU_CHUONG = {}
_chuong = {"hien_tai": None, "muc_cuoi": None}


def _dong_chuong():
    c = _chuong["hien_tai"]
    if c and c in TOM_TAT_CHUONG:
        so, txt = TOM_TAT_CHUONG[c]
        d.add_heading(f"{c}.{so}. Tóm tắt chương", level=2); P(txt)
    _chuong["hien_tai"] = None


def H(lv, t, trang_moi=True):
    m = re.match(r"Chương (\d+)\.", t) if lv == 1 else None
    if lv == 1:
        _dong_chuong()
        if trang_moi and len(d.paragraphs) and _chuong.get("da_co_h1"):
            ngat_trang()                                   # sau mỗi chương phải sang trang
        _chuong["da_co_h1"] = True
    _ap(d.add_heading(t, level=lv))
    if m:
        _chuong["hien_tai"] = int(m.group(1))
        if int(m.group(1)) in GIOI_THIEU_CHUONG: P(GIOI_THIEU_CHUONG[int(m.group(1))])


def P(t, style=None, align=None):
    p = _ap(d.add_paragraph(style=style)); _runs(p, t)
    if align == "c": p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align is None and style is None: p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p


def B(items, num=False):
    for t in items: P(t, style="List Number" if num else "List Bullet")


def EQ(t):
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(t); r.italic = True; r.font.name = "Cambria Math"


def _shade(cell, fill):
    e = OxmlElement("w:shd"); e.set(qn("w:val"), "clear"); e.set(qn("w:color"), "auto"); e.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().append(e)


def NOTE(t):
    tb = d.add_table(rows=1, cols=1); tb.style = "Table Grid"; c = tb.rows[0].cells[0]
    c.paragraphs[0].style = S["Table Text"]; _runs(c.paragraphs[0], t); _shade(c, "EAF1FB")
    d.add_paragraph(style="Table Text")


def T(head, rows, cap=None, widths=None):
    if cap: P(cap, style="Table Caption")
    tb = d.add_table(rows=1, cols=len(head)); tb.style = "Table Grid"; tb.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(head):
        c = tb.rows[0].cells[i]; c.paragraphs[0].style = S["Table Text"]; r = c.paragraphs[0].add_run(h); r.bold = True; _shade(c, "E7E6E6")
    tr = tb.rows[0]._tr.get_or_add_trPr(); e = OxmlElement("w:tblHeader"); tr.append(e)   # lặp tiêu đề bảng khi sang trang
    for row in rows:
        cs = tb.add_row().cells
        for i, v in enumerate(row):
            cs[i].paragraphs[0].style = S["Table Text"]; _runs(cs[i].paragraphs[0], str(v))
    if widths:
        k = min(1.0, 15.7 / sum(widths))                 # khổ chữ = 21,59 − 3,0 − 2,8 ≈ 15,8 cm
        for row in tb.rows:
            for i, w in enumerate(widths): row.cells[i].width = Cm(w * k)
    d.add_paragraph(style="Table Text")


def FIG(path, cap, width_cm=15.0):
    p = _ap(d.add_paragraph(style="Table Text")); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True; p.add_run().add_picture(path, width=Cm(width_cm))
    P(cap, style="Figure Caption")


exec(open("thesis_front.py", encoding="utf-8").read())
d.save("Ban_nhap_luan_van_LeMinhTrung.docx")
print("saved")
