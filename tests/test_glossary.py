from vi_research_agent.terminology.glossary import Glossary, load_glossary


def test_glossary_prompt_block_lists_terms_sorted():
    g = Glossary({"b thuật ngữ": "b term", "a thuật ngữ": "a term"})
    block = g.as_prompt_block()
    assert block.index("a thuật ngữ") < block.index("b thuật ngữ")


def test_glossary_empty_prompt_block():
    assert Glossary().as_prompt_block() == ""


def test_terms_present_in_is_case_insensitive():
    g = Glossary({"Tác Tử": "agent"})
    assert g.terms_present_in("báo cáo về tác tử nghiên cứu") == ["Tác Tử"]
    assert g.terms_present_in("không liên quan") == []


def test_load_glossary_missing_file_returns_empty(tmp_path):
    missing = tmp_path / "missing.json"
    assert load_glossary(missing) == Glossary()


def test_load_glossary_reads_seed_file():
    from pathlib import Path

    seed_path = (
        Path(__file__).resolve().parents[1] / "data" / "glossary" / "vi_en_academic_terms.json"
    )
    glossary = load_glossary(seed_path)
    assert glossary["tác tử nghiên cứu sâu"] == "deep research agent"



def _lv(vi, en, dung=True):
    return {"vi": vi, "en": en, "dung_trong_prompt": dung}


def test_thuat_ngu_linh_vuc_chi_vao_prompt_khi_co_trong_ngu_canh():
    g = Glossary({"tác tử": "agent"}, linh_vuc=[_lv("nghị định", "decree"), _lv("học phí", "tuition fees")])
    assert "nghị định" not in g.as_prompt_block(), "không có ngữ cảnh → chỉ bảng lõi (hành vi cũ)"
    b = g.as_prompt_block("Theo Nghị định 13/2023 của Chính phủ…")
    assert "- nghị định = decree" in b and "học phí" not in b and "- tác tử = agent" in b


def test_khong_khop_giua_am_tiet_va_uu_tien_cum_dai():
    g = Glossary(linh_vuc=[_lv("trung học", "secondary school"), _lv("trường trung học phổ thông", "high school"),
                           _lv("lạm phát", "inflation")])
    assert [m["vi"] for m in g.thuat_ngu_linh_vuc_trong("trường trung học phổ thông Chu Văn An")][0] == "trường trung học phổ thông"
    assert g.thuat_ngu_linh_vuc_trong("lạm phátx") == []


def test_muc_chua_duyet_khong_vao_prompt():
    g = Glossary(linh_vuc=[_lv("bảo mật", "be confidential", dung=False)])
    assert g.as_prompt_block("vấn đề bảo mật dữ liệu") == ""


def test_tran_so_thuat_ngu_moi_prompt():
    g = Glossary(linh_vuc=[_lv(f"từ{i} thử", f"t{i}") for i in range(100)])
    van = " ".join(f"từ{i} thử" for i in range(100))
    assert len(g.thuat_ngu_linh_vuc_trong(van)) == 60


def test_nap_bang_linh_vuc_canh_bang_loi():
    from pathlib import Path

    seed = Path(__file__).resolve().parents[1] / "data" / "glossary" / "vi_en_academic_terms.json"
    g = load_glossary(seed)
    assert len(g.linh_vuc) > 500
    assert all(m["vi"] and m["en"] and m["linh_vuc"] for m in g.linh_vuc)
    assert load_glossary(seed, linh_vuc_path=None).linh_vuc == []
    assert any(m["trang_thai"] == "web" and m["vi"] == "Nghị định" for m in g.linh_vuc)



def test_thuat_ngu_da_dung_quet_tom_tat_va_cau():
    from types import SimpleNamespace

    from vi_research_agent.terminology.glossary import thuat_ngu_da_dung

    g = Glossary({"tác tử": "agent"}, linh_vuc=[_lv("thuế quan", "tariff"), _lv("học phí", "tuition fees")])
    r = SimpleNamespace(summary_vi="Tác tử tổng hợp.", statements=[SimpleNamespace(text_vi="Thuế quan tăng."), SimpleNamespace(text_vi="Thuế quan giảm.")])
    assert thuat_ngu_da_dung(r, g) == ["tác tử", "thuế quan"]
    assert thuat_ngu_da_dung(r, None) == []
