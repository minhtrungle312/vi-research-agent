"""Chạy BÙ bước phát hiện bất đồng cho các lần chạy đã lưu mà bước đó bị lỗi.

Vì sao cần (đợt ghi50, 08/11/2026): Gemini gói miễn phí giới hạn 20 request/ngày,
18/35 câu có ``report.loi_kiem_bat_dong``. Bước phát hiện bất đồng chỉ cần nhận
định + bằng chứng + đồ thị phụ thuộc — đều đã có trong ``runs/<id>.json`` — nên
chạy bù KHÔNG tìm kiếm lại, KHÔNG bóc tách lại, KHÔNG gọi Claude/Qwen: mỗi câu
đúng 1 lượt gọi mô hình chấm điểm (Gemini).

Phạm vi (phương án A): chỉ điền danh sách bất đồng + mục "Bất đồng giữa các
nguồn" trong báo cáo. Phần chữ thân bài giữ nguyên (đã viết lúc chưa biết bất
đồng) — muốn thân bài nhắc tới bất đồng thì phải viết lại bước 6.

    python scripts/chay_lai_bat_dong.py --ten ghi50 --kiem-tra   # chỉ liệt kê
    python scripts/chay_lai_bat_dong.py --ten ghi50
    python scripts/chay_lai_bat_dong.py --run 20261108T...-abcd1234 ...
    python scripts/chay_lai_bat_dong.py --ten ghi50 --tat-ca   # chạy lại MỌI run
                                        # bằng cấu hình bất đồng hiện hành; run đã
                                        # chạy với đúng phiên bản này thì bỏ qua

Mỗi run sửa xong là ghi ngay (bản cũ giữ ở ``runs/<id>.json.truoc_bat_dong``).
Gặp lỗi hết hạn mức → DỪNG NGAY (mã 3); chạy lại cùng lệnh để tiếp tục.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))


def _doc_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    ra = []
    for l in p.read_text(encoding="utf-8").split("\n"):
        if l.strip():
            try:
                ra.append(json.loads(l))
            except json.JSONDecodeError:
                continue
    return ra


def phien_ban_bat_dong(config) -> str:
    """Nhãn cấu hình bất đồng — run đã bù với đúng nhãn này thì không bù lại."""
    c = config.conflict_detection
    return (f"{c.cach_chon}:p{c.max_pairs}:l{c.so_cap_moi_luot}:cos{c.cos_toi_thieu}:"
            f"bc{c.toi_da_moi_bang_chung}:{config.llm.scoring.provider}:{config.llm.scoring.model}"
            + (f":{c.prompt_phan_xu}:lt{int(c.loc_lam_tron)}:gt{int(c.gop_trung)}"
               if (c.prompt_phan_xu, c.loc_lam_tron, c.gop_trung) != ("goc", False, False) else "")
            + (f":kpv-{c.kiem_pham_vi_llm}" if c.kiem_pham_vi else ""))


def tim_run_can_bu(runs_dir: Path, ten: str | None, run_ids: list[str], *,
                   tat_ca: bool = False, phien_ban: str | None = None) -> list[tuple[str, Path | None]]:
    """[(run_id, đường dẫn báo cáo .md hoặc None)] cần chạy bù.

    Mặc định: chỉ run còn lỗi bất đồng. ``tat_ca``: mọi run chưa được chạy với
    ``phien_ban`` (để cả đợt dùng CÙNG một phiên bản bộ phát hiện)."""
    ung_vien: list[tuple[str, Path | None]] = []
    if ten:
        thu_muc = GOC / "ket_qua" / "hang_loat" / ten
        moi_nhat: dict[str, dict] = {}
        for d in _doc_jsonl(thu_muc / "tien_do.jsonl"):
            if d.get("trang_thai") == "xong":
                moi_nhat[d["id"]] = d
        ung_vien += [(d["run_id"], thu_muc / f"{qid}.md") for qid, d in moi_nhat.items()]
    ung_vien += [(r, None) for r in run_ids]
    ra = []
    for rid, md in ung_vien:
        p = runs_dir / f"{rid}.json"
        if not p.exists():
            print(f"   bỏ qua {rid}: không có {p.name}")
            continue
        st = json.loads(p.read_text(encoding="utf-8"))["state"]
        rep = st.get("report") or {}
        if tat_ca:
            if (st.get("bat_dong_chay_bu") or {}).get("phien_ban") != phien_ban:
                ra.append((rid, md))
        elif rep.get("loi_kiem_bat_dong"):
            ra.append((rid, md))
    return ra


def chay_bu_mot_run(rid: str, md_path: Path | None, runs_dir: Path, config, llm, *,
                    kpv_llm=None, chi_kpv: bool = False) -> int:
    """``chi_kpv``: KHÔNG phân xử lại — chỉ chạy lượt kiểm phạm vi trên các bất
    đồng đã có (rẻ: vài cặp/run, mô hình ``kiem_pham_vi_llm``)."""
    from vi_research_agent.evidence.conflict import kiem_pham_vi, phat_hien_bat_dong
    from vi_research_agent.export.markdown import to_markdown
    from vi_research_agent.llm.nhat_ky import boi_canh
    from vi_research_agent.models.schemas import PipelineState

    p = runs_dir / f"{rid}.json"
    R = json.loads(p.read_text(encoding="utf-8"))
    st = PipelineState.model_validate(R["state"])
    # Run trước 10/11/2026 chưa có ngày đăng do nguồn tự khai: điền trước khi
    # phân xử (prompt "co_ngay" dùng ngày để tách "thông tin đã cập nhật").
    from vi_research_agent.evidence.source_trust import lap_ho_so_nguon
    from vi_research_agent.search.ngay_dang import gan_ngay_dang

    gan_ngay_dang(st.sources)
    c = config.conflict_detection
    if chi_kpv:
        conflicts = list(st.conflicts)
    else:
      with boi_canh(buoc=6, ghi_chu="chay_bu_bat_dong"):
        conflicts = phat_hien_bat_dong(
            st.claims, st.evidence, st.dependency_edges, st.sources, llm,
            max_pairs=c.max_pairs, cach_chon=c.cach_chon, so_cap_moi_luot=c.so_cap_moi_luot,
            cos_toi_thieu=c.cos_toi_thieu, toi_da_moi_bang_chung=c.toi_da_moi_bang_chung,
        prompt_phan_xu=c.prompt_phan_xu, loc_lam_tron=c.loc_lam_tron, gop_trung=c.gop_trung,
        )
    bi_loai = list(st.bat_dong_bi_loai) if chi_kpv else []
    tk_kpv: dict = {}
    if c.kiem_pham_vi and conflicts and kpv_llm is not None:
        chua = [x for x in conflicts if x.kiem_pham_vi in (None, "chua_kiem")]
        da = [x for x in conflicts if x.kiem_pham_vi not in (None, "chua_kiem")]
        with boi_canh(buoc=6, ghi_chu="chay_bu_kiem_pham_vi"):
            giu, loai = kiem_pham_vi(chua, st.evidence, st.sources, kpv_llm, thong_ke=tk_kpv)
        thu_tu = {x.id: i for i, x in enumerate(conflicts)}
        conflicts = sorted(da + giu, key=lambda x: thu_tu.get(x.id, 0))
        bi_loai += loai
    if c.gop_chu_de and conflicts:
        from vi_research_agent.evidence.conflict import gan_nhom_chu_de

        tk_kpv["so_nhom"] = gan_nhom_chu_de(conflicts, st.evidence, chung_trich_dan=c.gop_chu_de_chung_trich_dan)
    # Ghi: giữ bản cũ một lần, rồi sửa đúng các trường liên quan.
    bak = p.with_name(p.name + ".truoc_bat_dong")
    if not bak.exists():
        shutil.copy2(p, bak)
    ds = [c.model_dump(mode="json") for c in conflicts]
    so_cu = len(R["state"].get("conflicts") or [])
    # Giữ kết quả của phiên bản trước NGAY TRONG file (bản .truoc_bat_dong chỉ
    # giữ lần đầu) — để so được các phiên bản bộ phát hiện trên cùng run.
    cu = R["state"].get("bat_dong_chay_bu") or {}
    R["state"].setdefault("bat_dong_cac_phien_ban", []).append({
        "phien_ban": cu.get("phien_ban", "ban_dau"),
        "conflicts": R["state"].get("conflicts") or [],
    })
    R["state"]["sources"] = [s.model_dump(mode="json") for s in st.sources]
    R["state"]["source_profiles"] = [h.model_dump(mode="json") for h in lap_ho_so_nguon(
        st.sources, st.evidence, st.dependency_edges,
        config.report.domain_categories, config.search.mien_mang_xa_hoi,
    )]
    R["state"]["conflicts"] = ds
    R["state"]["report"]["conflicts"] = ds
    R["state"]["bat_dong_bi_loai"] = [x.model_dump(mode="json") for x in bi_loai]
    loi_cu = R["state"]["report"].get("loi_kiem_bat_dong")
    R["state"]["report"]["loi_kiem_bat_dong"] = None
    R["state"]["bat_dong_chay_bu"] = {
        "at": datetime.now(timezone.utc).isoformat(),
        "model": f"{config.llm.scoring.provider}:{config.llm.scoring.model}",
        "loi_truoc_do": loi_cu,
        "phien_ban": phien_ban_bat_dong(config),
        "so_bat_dong_truoc": so_cu,
        "so_bat_dong_sau": len(ds),
        "kiem_pham_vi": tk_kpv or None,
        "chi_kiem_pham_vi": chi_kpv,
        "ghi_chu": "Chỉ chạy bù phát hiện bất đồng; thân bài báo cáo không viết lại.",
    }
    tam = p.with_name(p.name + ".tmp")
    tam.write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")
    tam.replace(p)
    if md_path is not None:
        st2 = PipelineState.model_validate(R["state"])
        md = to_markdown(st2.report, st2.sources, config.report, st2.evidence,
                         st2.dependency_edges, st2.source_profiles, st2.plan)
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_path.write_text(md, encoding="utf-8")
    return len(conflicts)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ten", help="tên đợt chạy hàng loạt (ket_qua/hang_loat/<ten>)")
    ap.add_argument("--run", nargs="*", default=[], help="run_id cụ thể")
    ap.add_argument("--runs-dir", default=str(GOC / "runs"))
    ap.add_argument("--kiem-tra", action="store_true", help="chỉ liệt kê, không gọi API")
    ap.add_argument("--tat-ca", action="store_true",
                    help="chạy lại MỌI run chưa dùng cấu hình bất đồng hiện hành (không chỉ run lỗi)")
    ap.add_argument("--chi-kiem-pham-vi", action="store_true",
                    help="KHÔNG phân xử lại: chỉ chạy lượt kiểm phạm vi trên bất đồng đã có (mọi run chưa dùng phiên bản hiện hành)")
    a = ap.parse_args(argv)
    if a.chi_kiem_pham_vi:
        a.tat_ca = True
    if not a.ten and not a.run:
        ap.error("cần --ten hoặc --run")

    from vi_research_agent.config import load_config
    from vi_research_agent.db.env import doc_env

    for c in doc_env(GOC / ".env"):
        print(f"CẢNH BÁO: {c}")
    runs_dir = Path(a.runs_dir)
    config = load_config()
    pb_ = phien_ban_bat_dong(config)
    can = tim_run_can_bu(runs_dir, a.ten, a.run, tat_ca=a.tat_ca, phien_ban=pb_)
    print(f"== Chạy bù phát hiện bất đồng: {len(can)} run cần chạy"
          + (" (mọi run chưa dùng phiên bản này)" if a.tat_ca else " (còn lỗi bất đồng)") + " · mô hình "
          f"{config.llm.scoring.provider}:{config.llm.scoring.model} · {config.conflict_detection.cach_chon}, "
          f"tối đa {config.conflict_detection.max_pairs} cặp/run, {config.conflict_detection.so_cap_moi_luot} cặp/lượt"
          + (" · chế độ TẤT CẢ" if a.tat_ca else "")
          + (f" · CHỈ KIỂM PHẠM VI ({config.conflict_detection.kiem_pham_vi_llm}), không phân xử lại" if a.chi_kiem_pham_vi else "")
          + (f" · kiểm phạm vi: {config.conflict_detection.kiem_pham_vi_llm}" if config.conflict_detection.kiem_pham_vi and not a.chi_kiem_pham_vi else ""))
    for rid, md in can:
        print(f"   - {rid}" + (f"  → {md.relative_to(GOC).as_posix()}" if md else ""))
    if a.kiem_tra or not can:
        return 0

    from vi_research_agent.llm.factory import get_scoring_llm
    from vi_research_agent.llm.han_muc import la_loi_het_han_muc
    from vi_research_agent.llm.nhat_ky import NhatKyLLM

    # Mô hình cho lượt kiểm phạm vi: dựng MỘT lần. Không dựng được (thiếu SDK,
    # thiếu khoá) thì tắt lượt kiểm và nói rõ — nhãn phiên bản cũng đổi theo,
    # để run không bị ghi nhầm là "đã kiểm phạm vi".
    kpv_llm, kpv_vai = None, config.conflict_detection.kiem_pham_vi_llm
    if config.conflict_detection.kiem_pham_vi:
        from vi_research_agent.llm import factory as _f

        try:
            kpv_llm = {"report": _f.get_report_llm, "extraction": _f.get_extraction_llm,
                       "scoring": _f.get_scoring_llm}[kpv_vai]()
        except Exception as exc:  # noqa: BLE001
            print(f"CẢNH BÁO: không dựng được mô hình kiểm phạm vi ({kpv_vai}): {exc} — bỏ lượt kiểm phạm vi.")
            kpv_llm = None
        if kpv_llm is None:
            if a.chi_kiem_pham_vi:
                print("DỪNG: --chi-kiem-pham-vi cần mô hình kiểm phạm vi.")
                return 2
            config.conflict_detection.kiem_pham_vi = False
            pb_ = phien_ban_bat_dong(config)
    xong = 0
    tong_bd = 0
    for i, (rid, md) in enumerate(can, 1):
        llm = get_scoring_llm()
        if hasattr(llm, "gan_nhat_ky"):
            # Ghi nối vào nhật ký của chính run đó (đánh dấu ghi_chu=chay_bu_bat_dong).
            llm.gan_nhat_ky(NhatKyLLM.cho_run(runs_dir, rid), vai_tro="scoring_llm", run_id=rid,
                            provider=config.llm.scoring.provider)
        if kpv_llm is not None and hasattr(kpv_llm, "gan_nhat_ky") and kpv_llm is not llm:
            kpv_llm.gan_nhat_ky(NhatKyLLM.cho_run(runs_dir, rid), vai_tro=f"{kpv_vai}_llm", run_id=rid,
                                provider=kpv_vai)
        try:
            n = chay_bu_mot_run(rid, md, runs_dir, config, llm, kpv_llm=kpv_llm if config.conflict_detection.kiem_pham_vi else None, chi_kpv=a.chi_kiem_pham_vi)
        except Exception as exc:  # noqa: BLE001
            print(f"[{i}/{len(can)}] {rid}: LỖI {type(exc).__name__}: {str(exc)[:300]}")
            if la_loi_het_han_muc(exc):
                print(f"\nDỪNG: hết hạn mức. Đã bù {xong}/{len(can)} run — nạp thêm rồi chạy lại cùng lệnh.")
                return 3
            continue
        xong += 1
        print(f"[{i}/{len(can)}] {rid}: {n} bất đồng — đã ghi", flush=True)
        tong_bd += n
    print(f"\n== Xong: bù được {xong}/{len(can)} run, tổng {tong_bd} bất đồng.")
    return 0 if xong == len(can) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
