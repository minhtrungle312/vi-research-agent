"""Snapshot đóng băng tầng nguồn (đề cương §6.7.2)."""
import json

import pytest
from fakes import FakeSearchProvider

from vi_research_agent.models.schemas import Source, SourceLanguage
from vi_research_agent.search.snapshot import SnapshotSearchProvider, boc_snapshot, khoa_loi_goi


def _nguon(url, text):
    return Source(url=url, raw_text=text, language=SourceLanguage.VI)


def test_ghi_roi_phat_lai_tra_dung_noi_dung_va_khong_goi_mang(tmp_path):
    that = FakeSearchProvider(default=[_nguon("https://a.vn/1", "Nội dung một."), _nguon("https://b.vn/2", "Nội dung hai.")])
    ghi = SnapshotSearchProvider(that, tmp_path, "tavily", "ghi")
    goc = ghi.search("thép EU", 5, include_domains=["b.vn", "a.vn"])

    phat = SnapshotSearchProvider(None, tmp_path, "tavily", "phat_lai")
    lai = phat.search("thép EU", 5, include_domains=["a.vn", "b.vn"])  # thứ tự khác, cùng khoá

    assert [(s.url, s.raw_text, s.id) for s in lai] == [(s.url, s.raw_text, s.id) for s in goc]
    assert len(that.calls) == 1, "phát lại không được gọi nhà cung cấp"
    du_lieu = json.loads(next(tmp_path.rglob("*.json")).read_text(encoding="utf-8"))
    assert len(du_lieu["sha256"]) == 2 and du_lieu["ghi_luc"]


def test_phat_lai_thieu_thi_tra_rong_va_ghi_lai_chu_khong_goi_mang(tmp_path):
    phat = SnapshotSearchProvider(None, tmp_path, "tavily", "phat_lai")
    assert phat.search("chưa từng ghi") == []
    assert phat.thieu == ["chưa từng ghi"]


def test_snapshot_bi_sua_tay_thi_bao_loi(tmp_path):
    that = FakeSearchProvider(default=[_nguon("https://a.vn/1", "Số liệu gốc 8,18%.")])
    SnapshotSearchProvider(that, tmp_path, "tavily", "ghi").search("q")
    tep = next(tmp_path.rglob("*.json"))
    d = json.loads(tep.read_text(encoding="utf-8"))
    d["sources"][0]["raw_text"] = "Số liệu đã sửa 9,99%."
    tep.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    with pytest.raises(ValueError, match="bị thay đổi"):
        SnapshotSearchProvider(None, tmp_path, "tavily", "phat_lai").search("q")


def test_khoa_tach_theo_nha_cung_cap_va_so_ket_qua():
    assert khoa_loi_goi("tavily", "q", 5, None) != khoa_loi_goi("openalex", "q", 5, None)
    assert khoa_loi_goi("tavily", "q", 5, None) != khoa_loi_goi("tavily", "q", 8, None)


def test_nha_cung_cap_dang_tat_van_tat_khi_phat_lai(tmp_path):
    assert boc_snapshot(None, "openalex", "phat_lai", tmp_path) is None
    that = FakeSearchProvider(default=[])
    assert boc_snapshot(that, "x", "tat", tmp_path) is that


def test_ghi_can_nha_cung_cap_that(tmp_path):
    with pytest.raises(ValueError):
        SnapshotSearchProvider(None, tmp_path, "tavily", "ghi")



def test_agent_phat_lai_thay_dung_tap_nguon_cua_lan_ghi(tmp_path, monkeypatch):
    """Đầu-cuối: lần chạy phát lại thấy ĐÚNG tập nguồn (URL, toàn văn) của lần
    ghi — điều kiện để so sánh các cấu hình trên cùng một mặt bằng nguồn."""
    import test_vong_nghien_cuu as tv
    from fakes import FakeLLMClient

    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )

    def _chay(provider):
        llm = FakeLLMClient(json_responses=[
            tv._ke_hoach_mot_nhanh, tv._boc_tach(tv._QUOTE_A, "Xuất khẩu giảm."), tv._bao_cao,
        ])
        return tv._agent(llm, provider, max_rounds=1).run("CBAM?")

    that = FakeSearchProvider(default=[_nguon("https://a.vn/1", f"Theo hải quan, {tv._QUOTE_A}")])
    lan_ghi = _chay(SnapshotSearchProvider(that, tmp_path, "tavily", "ghi"))
    phat = SnapshotSearchProvider(None, tmp_path, "tavily", "phat_lai")
    lan_lai = _chay(phat)

    assert [(s.url, s.raw_text) for s in lan_lai.sources] == [(s.url, s.raw_text) for s in lan_ghi.sources]
    assert phat.thieu == []
    assert len(that.calls) == len({c["query"] for c in that.calls})
