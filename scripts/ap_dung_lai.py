"""Áp các chính sách mới (10/11/2026) lên các lần chạy ĐÃ LƯU — không tìm kiếm, không bóc tách lại.

Vì sao: đợt ghi50 chạy trước khi có các sửa sau đánh giá (nguồn mạng xã hội,
ngày đăng, cờ nhẹ số từ tiêu đề). Chạy lại cả đợt tốn ~$11 Claude + hạn mức
Max; phần lớn thay đổi lại áp được từ dữ liệu đã có.

Mặc định (OFFLINE, không gọi API nào):

1. Điền ngày đăng do nguồn tự khai (search/ngay_dang.py).
2. Chính sách mạng xã hội theo ``search.nguon_mxh``:
   * ``loai_bo``: bỏ bằng chứng từ nguồn mạng xã hội; câu báo cáo chỉ dựa vào
     nguồn đó bị bỏ, câu dựa thêm nguồn khác thì bỏ id đó; bất đồng dính nguồn
     đó bị bỏ; dựng lại đồ thị phụ thuộc + EEC/IR trên bằng chứng còn lại.
     GIỚI HẠN: suất đọc mà nguồn MXH đã chiếm KHÔNG được bù bằng nguồn khác
     (muốn vậy phải phát lại snapshot toàn bộ).
   * ``danh_dau``: giữ bằng chứng, tính lại EEC/IR không tính nguồn MXH.
3. Lập lại hồ sơ nguồn (nhãn "mạng xã hội — không phải nguồn uy tín").
4. Chấm lại câu lệch số theo bộ kiểm hiện hành (cờ nhẹ số từ tiêu đề nguồn).
5. Xuất lại báo cáo Markdown.

``--viet-lai`` (GỌI CLAUDE, ~$0,15–0,2/run): viết lại bước 6 (các mục + tóm
tắt) từ bằng chứng đã áp chính sách — dùng cho run thiếu tóm tắt (XH-03,
PL-08) hoặc khi cần báo cáo hoàn chỉnh sau khi chạy lại bất đồng.

Bản gốc giữ ở ``runs/<id>.json.truoc_ap_dung_lai`` (lần đầu). Ghi vào
``state.ap_dung_lai`` những gì đã làm. Mỗi run ghi xong ngay (an toàn khi dừng
giữa chừng).

Dùng:
    python scripts/ap_dung_lai.py --ten ghi50 --kiem-tra
    python scripts/ap_dung_lai.py --ten ghi50
    python scripts/ap_dung_lai.py --ten ghi50 --chi XH-03 PL-08 --viet-lai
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


def _doc_so(so: Path) -> list[dict]:
    if not so.exists():
        return []
    # split("\n"), không splitlines(): U+2028 trong nội dung trang (PL-10).
    return [json.loads(x) for x in so.read_text(encoding="utf-8").split("\n") if x.strip()]


def tim_run(runs_dir: Path, ten: str | None, run_ids: list[str], chi: list[str]) -> list[tuple[str, str, Path | None]]:
    """[(id câu hỏi hoặc run_id, run_id, đường dẫn .md)]"""
    ra = []
    if ten:
        thu_muc = GOC / "ket_qua" / "hang_loat" / ten
        xong = {}
        for d in _doc_so(thu_muc / "tien_do.jsonl"):
            if d.get("trang_thai") == "xong" and d.get("run_id"):
                xong[d["id"]] = d["run_id"]
        for qid, rid in xong.items():
            if chi and qid not in chi:
                continue
            md = thu_muc / f"{qid}.md"
            ra.append((qid, rid, md if md.exists() else thu_muc / f"{rid}.md"))
    for rid in run_ids:
        ra.append((rid, rid, None))
    return [(q, r, m) for q, r, m in ra if (runs_dir / f"{r}.json").exists()]


def ap_dung_offline(st, config) -> dict:
    """Sửa ``st`` (PipelineState) tại chỗ; trả thống kê."""
    from vi_research_agent.evidence.source_trust import lap_ho_so_nguon
    from vi_research_agent.models.schemas import KetQuaKiemTra
    from vi_research_agent.pipeline.step4_evidence_merging import merge_evidence
    from vi_research_agent.pipeline.step5_evidence_evaluation import evaluate_evidence
    from vi_research_agent.report import verify as V
    from vi_research_agent.search.loai_nguon import la_mang_xa_hoi
    from vi_research_agent.search.ngay_dang import gan_ngay_dang

    tk: dict = {"nguon_mxh": config.search.nguon_mxh}
    if config.search.khoi_phuc_mat_ky_tu:
        # 14/11/2026: khôi phục chữ â trong nguồn + trích dẫn (giữ quan hệ nguyên văn).
        from vi_research_agent.preprocessing.khoi_phuc_a import khoi_phuc_nguon

        tk.update(khoi_phuc_nguon(st.sources, st.evidence))
    tk["so_nguon_dien_ngay"] = gan_ngay_dang(st.sources)
    if st.report is not None:
        st.report.tach_muc_cap_nhat = config.report.tach_muc_cap_nhat

    mxh_src = {s.id for s in st.sources if la_mang_xa_hoi(s.url or s.domain, config.search.mien_mang_xa_hoi)}
    mxh_ev = {e.id for e in st.evidence if e.source_id in mxh_src}
    tk["so_bang_chung_mxh"] = len(mxh_ev)
    bo_tinh: set[str] = set()
    rep = st.report
    if config.search.nguon_mxh == "loai_bo" and mxh_ev:
        st.evidence = [e for e in st.evidence if e.id not in mxh_ev]
        for c in st.claims:
            c.evidence_ids = [i for i in c.evidence_ids if i not in mxh_ev]
        tk["so_nhan_dinh_mat_het_bang_chung"] = sum(1 for c in st.claims if not c.evidence_ids)
        st.conflicts = [c for c in st.conflicts if not ({c.evidence_id_a, c.evidence_id_b} & mxh_ev)]
        if rep is not None:
            truoc = len(rep.statements)
            giu = []
            for s in rep.statements:
                ids = [i for i in s.evidence_ids if i not in mxh_ev]
                if not ids and s.evidence_ids:
                    continue
                s.evidence_ids = ids
                mxh_url = {st_s.url for st_s in st.sources if st_s.id in mxh_src}
                s.source_urls = [u for u in (s.source_urls or []) if u not in mxh_url]
                giu.append(s)
            rep.statements = giu
            tk["so_cau_bo_vi_chi_dua_mxh"] = truoc - len(giu)
            rep.conflicts = list(st.conflicts)
            if getattr(rep, "nhan_dinh_luoc", None):
                ds = []
                for n in rep.nhan_dinh_luoc:
                    n.urls = [u for u in n.urls if not la_mang_xa_hoi(u, config.search.mien_mang_xa_hoi)]
                    n.so_nguon = len(n.urls)
                    if n.urls:
                        ds.append(n)
                rep.nhan_dinh_luoc = ds
    elif config.search.nguon_mxh == "danh_dau":
        bo_tinh = mxh_ev

    if config.conflict_detection.gop_chu_de and st.conflicts:
        from vi_research_agent.evidence.conflict import gan_nhom_chu_de

        tk["so_nhom_bat_dong"] = gan_nhom_chu_de(
            st.conflicts, st.evidence,
            chung_trich_dan=config.conflict_detection.gop_chu_de_chung_trich_dan,
        )
        if rep is not None:
            rep.conflicts = list(st.conflicts)
    graph, edges, cum = merge_evidence(st.claims, st.evidence, st.sources, config.evidence_merging)
    st.dependency_edges = edges
    st.metrics = evaluate_evidence(
        st.claims, graph, cum,
        formula=config.evidence_metrics.formula,
        edge_threshold=config.evidence_metrics.edge_threshold,
        bo_evidence_ids=bo_tinh,
    )
    st.source_profiles = lap_ho_so_nguon(
        st.sources, st.evidence, st.dependency_edges,
        config.report.domain_categories, config.search.mien_mang_xa_hoi,
    )
    if rep is not None:
        rep.evidence_metrics = list(st.metrics)
        if config.report.bat_dong_trich_hai_ben != "tat" and st.conflicts:
            # 14/11/2026: câu thuật lại bất đồng trích thêm bằng chứng bên kia.
            tk["so_cau_bat_dong_bo_sung_ben_kia"] = V.bo_sung_ben_kia_bat_dong(
                rep.statements, st.conflicts, {e.id: e for e in st.evidence},
                {s.id: s.url for s in st.sources},
            )
        # Chấm lại câu lệch số (thân bài). Cờ của TÓM TẮT giữ nguyên bản cũ:
        # muốn chấm lại tóm tắt thì dùng --viet-lai.
        ev = {e.id: e for e in st.evidence}
        td = {s.id: s.title or "" for s in st.sources} if config.report.so_tieu_de_la_co_nhe else None
        kho_hoi: set[str] = set()
        for _, dang in V._cac_so(st.plan.original_query if st.plan else "", bo_ten=False):
            kho_hoi |= dang
        moi = KetQuaKiemTra()
        for s in rep.statements:
            moi.so_cau += 1
            V._kiem_mot_cau(s, s.sub_query_id or "", ev, moi, kho_hoi, td)
        cu = st.bao_cao_kiem_tra
        if cu is not None:
            moi.loi += [x for x in cu.loi if (x.chi_tiet or "").startswith("tóm tắt")]
        tk["so_cau_lech_truoc"] = cu.so_cau_co_so_lieu_lech if cu else None
        tk["so_cau_lech_sau"] = moi.so_cau_co_so_lieu_lech
        tk["so_cau_so_tu_tieu_de"] = moi.so_cau_co_so_tu_tieu_de
        st.bao_cao_kiem_tra = moi
    return tk


def viet_lai_buoc6(st, config, llm, glossary) -> dict:
    from vi_research_agent.report.bundle import tu_state
    from vi_research_agent.report.sections import sang_bao_cao_song_ngu, soan_theo_muc
    from vi_research_agent.report.verify import kiem_tra
    from vi_research_agent.terminology.glossary import thuat_ngu_da_dung

    query = st.plan.original_query if st.plan else ""
    loi_bd = st.report.loi_kiem_bat_dong if st.report else None
    goi = tu_state(st, config, truy_van_goc=query)
    theo_muc = soan_theo_muc(
        goi, llm, glossary,
        max_nhan_dinh_moi_muc=config.report.max_nhan_dinh_moi_muc,
        an_nhan_dinh_co_so_la=config.report.an_nhan_dinh_co_so_la,
        dat_tieu_de=config.report.tieu_de_muc == "dien_dat_lai",
    )
    st.bao_cao_kiem_tra = kiem_tra(theo_muc, goi, cau_hoi=query, tieu_de_nguon=config.report.so_tieu_de_la_co_nhe)
    st.report = sang_bao_cao_song_ngu(theo_muc, goi)
    st.report.glossary_terms_used = thuat_ngu_da_dung(st.report, glossary)
    st.report.loi_kiem_bat_dong = loi_bd
    return {
        "so_luot_goi": theo_muc.so_luot_goi_mo_hinh,
        "loi_tom_tat": theo_muc.loi_tom_tat,
        "so_muc_loi": len(theo_muc.muc_loi),
        "so_nhan_dinh_an_chu": theo_muc.so_nhan_dinh_an_chu,
        "so_cau": len(st.report.statements),
        "so_cau_lech_sau": st.bao_cao_kiem_tra.so_cau_co_so_lieu_lech,
    }


def xu_ly_mot_run(rid: str, md: Path | None, runs_dir: Path, config, *, viet_lai: bool, llm=None, glossary=None,
                  bu_tieu_de: bool = False) -> dict:
    from vi_research_agent.export.markdown import to_markdown
    from vi_research_agent.models.schemas import PipelineState

    p = runs_dir / f"{rid}.json"
    R = json.loads(p.read_text(encoding="utf-8"))
    bak = p.with_name(p.name + ".truoc_ap_dung_lai")
    if not bak.exists():
        shutil.copy2(p, bak)
    # Luôn áp từ BẢN GỐC trước lần áp đầu tiên: chạy lại script không áp chồng
    # (vd bỏ MXH hai lần). Nhưng giữ kết quả bất đồng mới nhất nếu đã chạy bù.
    goc = json.loads(bak.read_text(encoding="utf-8"))
    # Kết quả bất đồng mới nhất (chạy bù, kiểm phạm vi) nằm trong R, không nằm
    # trong bản gốc — phải mang sang, kể cả danh sách cặp bị loại (trước
    # 11/11/2026 bat_dong_bi_loai bị mất ở bước này).
    for k in ("conflicts", "bat_dong_chay_bu", "bat_dong_cac_phien_ban", "bat_dong_bi_loai"):
        if k in R["state"]:
            goc["state"][k] = R["state"][k]
    if R["state"].get("report") and "conflicts" in R["state"]["report"]:
        goc["state"].setdefault("report", {})["conflicts"] = R["state"]["report"]["conflicts"]
    st = PipelineState.model_validate(goc["state"])
    tk = ap_dung_offline(st, config)
    if bu_tieu_de and not viet_lai and st.report is not None and not st.report.tieu_de_muc \
            and config.report.tieu_de_muc == "dien_dat_lai":
        # Chỉ lấp run THIẾU tiêu đề (một lượt gọi nhỏ, không thấy bằng chứng).
        from vi_research_agent.report.sections import dat_tieu_de_muc

        st.report.tieu_de_muc = dat_tieu_de_muc(st.plan, llm)
        tk["bu_tieu_de"] = len(st.report.tieu_de_muc)
    if viet_lai:
        tk["viet_lai"] = viet_lai_buoc6(st, config, llm, glossary)
    moi = st.model_dump(mode="json")
    for k in ("bat_dong_chay_bu", "bat_dong_cac_phien_ban"):
        if k in goc["state"]:
            moi[k] = goc["state"][k]
    assert len(moi.get("bat_dong_bi_loai") or []) == len(goc["state"].get("bat_dong_bi_loai") or []), "mất bat_dong_bi_loai"
    tk["at"] = datetime.now(timezone.utc).isoformat()
    moi["ap_dung_lai"] = tk
    R["state"] = moi
    tam = p.with_name(p.name + ".tmp")
    tam.write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")
    tam.replace(p)
    if md is not None and st.report is not None:
        md.parent.mkdir(parents=True, exist_ok=True)
        md.write_text(
            to_markdown(st.report, st.sources, config.report, st.evidence,
                        st.dependency_edges, st.source_profiles, st.plan),
            encoding="utf-8",
        )
    return tk


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ten", help="tên đợt chạy hàng loạt (ket_qua/hang_loat/<ten>)")
    ap.add_argument("--run", nargs="*", default=[], help="run_id cụ thể")
    ap.add_argument("--chi", nargs="*", default=[], help="chỉ các id câu hỏi này (với --ten)")
    ap.add_argument("--runs-dir", default=str(GOC / "runs"))
    ap.add_argument("--viet-lai", action="store_true", help="viết lại bước 6 bằng Claude (TỐN TIỀN)")
    ap.add_argument("--bu-tieu-de", action="store_true",
                    help="đặt tiêu đề mục cho run CHƯA có (một lượt gọi nhỏ mỗi run thiếu; run đủ thì không gọi)")
    ap.add_argument("--kiem-tra", action="store_true", help="chỉ liệt kê, không ghi gì")
    a = ap.parse_args(argv)
    if not a.ten and not a.run:
        ap.error("cần --ten hoặc --run")

    from vi_research_agent.config import load_config
    from vi_research_agent.db.env import doc_env

    for c in doc_env(GOC / ".env"):
        print(f"CẢNH BÁO: {c}")
    runs_dir = Path(a.runs_dir)
    config = load_config()
    can = tim_run(runs_dir, a.ten, a.run, a.chi)
    print(f"== Áp chính sách mới: {len(can)} run · nguon_mxh={config.search.nguon_mxh} · "
          f"so_tieu_de_la_co_nhe={config.report.so_tieu_de_la_co_nhe}"
          + (f" · VIẾT LẠI bước 6 bằng {config.llm.report.provider}:{config.llm.report.model}" if a.viet_lai else " · offline"))
    for q, rid, _ in can:
        print(f"   - {q}: {rid}")
    if a.kiem_tra or not can:
        return 0

    llm = glossary = None
    if a.viet_lai:
        from vi_research_agent.llm.factory import get_report_llm
        from vi_research_agent.terminology.glossary import load_glossary

        _gp = (GOC / "config" / config.report.glossary_path).resolve()
        glossary = load_glossary(str(_gp), linh_vuc_path=str(_gp.parent / config.report.glossary_linh_vuc), khop=config.report.glossary_khop)
    from vi_research_agent.llm.han_muc import la_loi_het_han_muc
    from vi_research_agent.llm.nhat_ky import NhatKyLLM, boi_canh

    xong = 0
    for i, (q, rid, md) in enumerate(can, 1):
        if a.viet_lai or a.bu_tieu_de:
            from vi_research_agent.llm.factory import get_report_llm

            llm = get_report_llm()
            if hasattr(llm, "gan_nhat_ky"):
                llm.gan_nhat_ky(NhatKyLLM.cho_run(runs_dir, rid), vai_tro="report_llm", run_id=rid,
                                provider=config.llm.report.provider)
        try:
            with boi_canh(buoc=6, ghi_chu="ap_dung_lai"):
                tk = xu_ly_mot_run(rid, md, runs_dir, config, viet_lai=a.viet_lai, llm=llm, glossary=glossary,
                                   bu_tieu_de=a.bu_tieu_de)
        except Exception as exc:  # noqa: BLE001
            print(f"[{i}/{len(can)}] {q}: LỖI {type(exc).__name__}: {str(exc)[:300]}")
            if la_loi_het_han_muc(exc):
                print(f"\nDỪNG: hết hạn mức. Đã xong {xong}/{len(can)} — nạp thêm rồi chạy lại cùng lệnh.")
                return 3
            continue
        xong += 1
        tom = (f"bằng chứng MXH {tk.get('so_bang_chung_mxh')}, câu bỏ {tk.get('so_cau_bo_vi_chi_dua_mxh', 0)}, "
               f"lệch số {tk.get('so_cau_lech_truoc')}→{tk.get('so_cau_lech_sau')}, ngày +{tk.get('so_nguon_dien_ngay')}")
        if a.viet_lai:
            tom += f" · viết lại: {tk['viet_lai']['so_cau']} câu, lệch {tk['viet_lai']['so_cau_lech_sau']}"
        print(f"[{i}/{len(can)}] {q}: {tom}", flush=True)
    print(f"\n== Xong {xong}/{len(can)} run.")
    return 0 if xong == len(can) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
