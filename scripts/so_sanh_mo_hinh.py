"""So sánh các lần chạy (thường là PHÁT LẠI cùng một câu hỏi) giữa các mô hình
viết báo cáo: cùng snapshot nguồn → khác biệt chỉ do mô hình.

Cách dùng (từ gốc repo):
    python scripts/so_sanh_mo_hinh.py                       # tự chọn: lần chạy phát lại mới nhất của mỗi mô hình
    python scripts/so_sanh_mo_hinh.py <run_id> <run_id> ...  # chỉ định
Ghi thêm bảng ra ket_qua/so_sanh_mo_hinh.md
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
RUNS = GOC / "runs"

# USD / 1 triệu token (vào, ra) — Model Studio Singapore & Anthropic, 11/2026.
# Giá giảm ban đêm (40%) KHÔNG tính ở đây.
GIA = {
    "claude-sonnet-5": (2.0, 10.0),
    "qwen3.8-max": (2.0, 6.0),
    "qwen3.7-max": (2.5, 7.5),
    "qwen3.7-plus": (0.40, 1.60),
    "qwen3.8-flash": (0.15, 0.47),
}


def _doc_run(rid: str) -> tuple[dict, Path]:
    for p in (RUNS / f"{rid}.json", RUNS / "do_dang" / f"{rid}.json"):
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8")), p
    raise SystemExit(f"Không thấy run {rid}")


def _nhat_ky(rid: str) -> list[dict]:
    p = RUNS / f"{rid}.llm.jsonl"
    if not p.exists():
        return []
    # split("\n") chứ không splitlines(): U+2028 trong nội dung trang cắt đôi dòng JSON.
    return [json.loads(l) for l in p.read_text(encoding="utf-8").split("\n") if l.strip()]


def chi_so(rid: str) -> dict:
    run, path = _doc_run(rid)
    st = run["state"]
    rep = st.get("report") or {}
    ex = st.get("extraction_stats") or {}
    kt = st.get("bao_cao_kiem_tra") or {}
    mvs = run.get("model_versions") or {}
    mv = mvs.get("report_llm", "")
    model = mv.split(":", 1)[-1]
    tat_ca = [x for x in _nhat_ky(rid) if x.get("vai_tro") in ("report_llm", "extraction_llm")]
    L = tat_ca
    ti = sum(x.get("token_in") or 0 for x in L)
    to = sum(x.get("token_out") or 0 for x in L)
    # Chi phí theo MÔ HÌNH của từng lượt (bước 3 có thể dùng mô hình khác bước 6).
    chi_phi = 0.0
    thieu_gia = False
    theo_mh: dict[str, float] = {}
    for x in L:
        g = GIA.get(x.get("model") or "")
        if g is None:
            thieu_gia = True
            continue
        c = (x.get("token_in") or 0) / 1e6 * g[0] + (x.get("token_out") or 0) / 1e6 * g[1]
        chi_phi += c
        theo_mh[x.get("model")] = theo_mh.get(x.get("model"), 0.0) + c
    gia = None if thieu_gia else True
    tg = sorted(x["at"] for x in L if x.get("at"))
    phut = None
    if len(tg) >= 2:
        phut = (datetime.fromisoformat(tg[-1]) - datetime.fromisoformat(tg[0])).total_seconds() / 60
    loi_soan = [g for g in rep.get("unanswered_sub_queries") or [] if g.get("ly_do") in ("loi_soan", "cau_bi_loai")]
    tra_ve = sorted({x.get("model_tra_ve") for x in L if x.get("model_tra_ve")})
    return {
        "run_id": rid,
        "mo_hinh": mv,
        "mo_hinh_boc_tach": mvs.get("extraction_llm", mv),
        "prompt": f'{mvs.get("prompt_boc_tach", "goc")}/{mvs.get("so_khop_trich_dan", "chinh_xac")}',
        "khop_noi_long": ex.get("so_trich_dan_khop_noi_long", 0),
        "nhan_dinh_meta": ex.get("so_nhan_dinh_meta", 0),
        "model_tra_ve": ", ".join(tra_ve) or "—",
        "hoan_tat": "do_dang" not in path.as_posix(),
        "che_do_snapshot": ((run.get("config_snapshot") or {}).get("snapshot") or {}).get("che_do"),
        "nguon": len(st.get("sources") or []),
        "nhan_dinh": len(st.get("claims") or []),
        "bang_chung": len(st.get("evidence") or []),
        "trich_dan_khong_nguyen_van": ex.get("so_trich_dan_khong_nguyen_van"),
        "nguon_json_hong": ex.get("so_nguon_json_hong"),
        "luot_parse_hong": sum(1 for x in L if x.get("parsed_ok") is False),
        "luot_loi_api": sum(1 for x in L if x.get("error")),
        "cau_bao_cao": len(rep.get("statements") or []),
        "muc_loi": len(loi_soan),
        "id_bang_chung_sai": kt.get("so_id_khong_ton_tai"),
        "cau_so_lieu_lech": kt.get("so_cau_co_so_lieu_lech"),
        "cau_so_tu_cau_hoi": kt.get("so_cau_co_so_tu_cau_hoi", "—"),
        "nhan_dinh_luoc": len(rep.get("nhan_dinh_luoc") or []),
        "thuat_ngu_dung": len(rep.get("glossary_terms_used") or []),
        "luot_goi": len(L),
        "token_vao": ti,
        "token_ra": to,
        "chi_phi_usd": round(chi_phi, 3) if gia else None,
        "chi_phi_theo_mo_hinh": ", ".join(f"{k} ${v:.3f}" for k, v in theo_mh.items()) or "—",
        "phut": round(phut, 1) if phut is not None else None,
    }


def tu_chon() -> list[str]:
    """Lần chạy phat_lai mới nhất của mỗi mô hình (kể cả run dở dang)."""
    moi_nhat: dict[str, tuple[float, str]] = {}
    for p in list(RUNS.glob("*.json")) + list((RUNS / "do_dang").glob("*.json")):
        try:
            run = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if ((run.get("config_snapshot") or {}).get("snapshot") or {}).get("che_do") != "phat_lai":
            continue
        v = run.get("model_versions") or {}
        mv = f'{v.get("report_llm", "?")}|{v.get("extraction_llm", "")}|{v.get("prompt_boc_tach", "goc")}|{v.get("so_khop_trich_dan", "chinh_xac")}'
        t = p.stat().st_mtime
        if mv not in moi_nhat or t > moi_nhat[mv][0]:
            moi_nhat[mv] = (t, p.stem)
    return [rid for _, rid in sorted(moi_nhat.values())]


COT = [
    ("mo_hinh", "Mô hình viết"), ("mo_hinh_boc_tach", "Mô hình bóc tách"), ("prompt", "Prompt / so khớp"), ("hoan_tat", "Chạy xong"), ("nguon", "Nguồn"), ("nhan_dinh", "Nhận định"),
    ("bang_chung", "Bằng chứng"), ("trich_dan_khong_nguyen_van", "Trích dẫn sai nguyên văn"),
    ("khop_noi_long", "Giữ nhờ so khớp nới lỏng"), ("nhan_dinh_meta", "Nhận định meta bị lọc"),
    ("nguon_json_hong", "Nguồn JSON hỏng"), ("luot_parse_hong", "Lượt parse hỏng"), ("luot_loi_api", "Lượt lỗi API"),
    ("cau_bao_cao", "Câu báo cáo"), ("muc_loi", "Mục lỗi"), ("id_bang_chung_sai", "ID bằng chứng sai"),
    ("cau_so_lieu_lech", "Câu lệch số liệu"), ("cau_so_tu_cau_hoi", "Câu dùng số từ câu hỏi"), ("nhan_dinh_luoc", "Nhận định lược"), ("thuat_ngu_dung", "Thuật ngữ dùng"),
    ("luot_goi", "Lượt gọi"), ("token_vao", "Token vào"), ("token_ra", "Token ra"),
    ("chi_phi_usd", "Chi phí (USD)"), ("chi_phi_theo_mo_hinh", "Chi phí theo mô hình"), ("phut", "Thời gian gọi mô hình (phút)"), ("model_tra_ve", "Model API trả về"),
]


def main(argv: list[str]) -> int:
    ids = argv or tu_chon()
    if not ids:
        print("Không có lần chạy phat_lai nào.")
        return 1
    ds = [chi_so(r) for r in ids]
    dong = ["| Chỉ số | " + " | ".join(d["run_id"][-8:] for d in ds) + " |", "|---|" + "---|" * len(ds)]
    for k, ten in COT:
        dong.append(f"| {ten} | " + " | ".join("—" if d[k] is None else str(d[k]) for d in ds) + " |")
    bang = "\n".join(dong)
    print(bang)
    ra = GOC / "ket_qua" / "so_sanh_mo_hinh.md"
    ra.parent.mkdir(exist_ok=True)
    ra.write_text("# So sánh mô hình viết báo cáo (cùng snapshot)\n\n" + bang + "\n", encoding="utf-8")
    print(f"\nĐã ghi {ra.relative_to(GOC).as_posix()}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv[1:]))
