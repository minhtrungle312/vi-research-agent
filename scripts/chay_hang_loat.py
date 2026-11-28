"""Chạy hàng loạt câu hỏi — LƯU NGAY sau từng câu, chạy lại thì tiếp từ chỗ dừng.

Mỗi câu hỏi chạy xong (hoặc vỡ) là ghi ngay, không đợi hết đợt:

* ``runs/<run_id>.json`` + ``runs/<run_id>.llm.jsonl`` (như CLI); lần vỡ giữa
  chừng → ``runs/do_dang/<run_id>.json`` (phần đã trả tiền không mất);
* ``ket_qua/hang_loat/<ten>/<id>.md`` — báo cáo Markdown của câu đó;
* ``ket_qua/hang_loat/<ten>/tien_do.jsonl`` — sổ tiến độ, MỘT dòng mỗi lần thử,
  ghi + fsync ngay. Chạy lại cùng ``--ten`` thì câu đã ``xong`` được BỎ QUA;
* (tuỳ chọn ``--nap-db``) nạp lần chạy vào CSDL ngay — lỗi CSDL chỉ cảnh báo.

Dừng cả đợt (thay vì đốt tiền vào các câu chắc chắn hỏng) khi:

* lỗi xác thực / hết tiền / hết hạn mức / mô hình chưa mua (401, 403,
  credit balance, insufficient_quota, Unpurchased…);
* 3 câu liên tiếp vỡ;
* chi phí Claude cộng dồn của đợt chạm ``--tran-claude`` (USD);
* Ctrl+C — câu đang chạy được lưu dở dang trước khi thoát.

Cách dùng (từ gốc repo, đã kích hoạt .venv):

    python scripts/chay_hang_loat.py CAU_HOI.json --ten dot1 --kiem-tra      # chỉ kiểm, không gọi API
    python scripts/chay_hang_loat.py CAU_HOI.json --ten dot1 --snapshot ghi --tran-claude 9

``CAU_HOI``: .json (danh sách {"id","text"}, hoặc định dạng
``data/eval/bo_cau_hoi_3_linh_vuc.json``) hoặc .txt (mỗi dòng một câu).
Mô hình lấy theo config/biến môi trường hiện hành (VIRA_REPORT_LLM,
VIRA_EXTRACTION_LLM, VIRA_PROMPT_BOC_TACH…) — MỘT cấu hình cho cả đợt.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))
sys.path.insert(0, str(GOC / "scripts"))

MAU_LOI_CHAN = (
    "AuthenticationError", "PermissionDeniedError", "invalid_api_key", "Incorrect API key",
    "credit balance", "credit_balance", "insufficient_quota", "Unpurchased", "billing",
    "quota exceeded", "Arrearage", "account is not active",
    # Tavily hết credit / sai khoá: tìm kiếm hỏng thì mọi câu sau đều hỏng.
    "UsageLimitExceeded", "usage limit", "exceeds your plan", "InvalidAPIKey", "MissingAPIKey",
)
SO_LOI_LIEN_TIEP_TOI_DA = 3


# --- đọc câu hỏi -----------------------------------------------------------

def doc_cau_hoi(path: Path) -> list[dict]:
    if path.suffix.lower() == ".txt":
        dong = [l.strip() for l in path.read_text(encoding="utf-8").splitlines()]
        return [{"id": f"Q{i:03d}", "text": t} for i, t in enumerate((d for d in dong if d and not d.startswith("#")), 1)]
    d = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(d, dict) and "linh_vuc" in d:
        ra = []
        for lv in d["linh_vuc"]:
            for c in lv.get("cau_hoi", []):
                ra.append({"id": c["id"], "text": c["text"], "linh_vuc": lv.get("ten", "")})
        return ra
    if isinstance(d, dict):
        d = d.get("cau_hoi") or d.get("items") or []
    ra = []
    for i, c in enumerate(d, 1):
        if isinstance(c, str):
            c = {"text": c}
        ra.append({"id": c.get("id") or f"Q{i:03d}", "text": c["text"], "linh_vuc": c.get("linh_vuc", "")})
    ids = [c["id"] for c in ra]
    if len(ids) != len(set(ids)):
        raise SystemExit("Trùng id câu hỏi trong tệp — sửa trước khi chạy (id dùng để tiếp tục đợt).")
    return ra


# --- sổ tiến độ ------------------------------------------------------------

def ghi_dong(so: Path, dong: dict) -> None:
    so.parent.mkdir(parents=True, exist_ok=True)
    with open(so, "a", encoding="utf-8") as f:
        f.write(json.dumps(dong, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


def doc_so(so: Path) -> list[dict]:
    if not so.exists():
        return []
    ra = []
    # split("\n"), KHÔNG splitlines(): splitlines cắt cả U+2028/U+0085 nằm
    # trong nội dung trang web → dòng JSON bị chặt đôi (PL-10, 08/11/2026).
    for l in so.read_text(encoding="utf-8").split("\n"):
        try:
            ra.append(json.loads(l))
        except json.JSONDecodeError:
            continue  # dòng cuối ghi dở khi mất điện — bỏ qua
    return ra


def da_xong(so: Path) -> dict[str, dict]:
    return {d["id"]: d for d in doc_so(so) if d.get("trang_thai") == "xong"}


# --- chi phí ---------------------------------------------------------------

def chi_phi_run(runs_dir: Path, run_id: str) -> dict:
    from so_sanh_mo_hinh import GIA

    p = runs_dir / f"{run_id}.llm.jsonl"
    kq = {"claude_usd": 0.0, "khac_usd": 0.0, "token_vao": 0, "token_ra": 0, "luot_goi": 0}
    if not p.exists():
        return kq
    for l in p.read_text(encoding="utf-8").split("\n"):
        if not l.strip():
            continue
        try:
            x = json.loads(l)
        except json.JSONDecodeError:
            continue
        if x.get("vai_tro") not in ("report_llm", "extraction_llm"):
            continue
        ti, to = x.get("token_in") or 0, x.get("token_out") or 0
        kq["token_vao"] += ti
        kq["token_ra"] += to
        kq["luot_goi"] += 1
        g = GIA.get(x.get("model") or "")
        if g:
            c = ti / 1e6 * g[0] + to / 1e6 * g[1]
            kq["claude_usd" if str(x.get("model", "")).startswith("claude") else "khac_usd"] += c
    kq["claude_usd"] = round(kq["claude_usd"], 4)
    kq["khac_usd"] = round(kq["khac_usd"], 4)
    return kq


def la_loi_chan(exc: BaseException) -> bool:
    from vi_research_agent.llm.han_muc import la_loi_het_han_muc

    chuoi = f"{type(exc).__name__}: {exc}"
    return la_loi_het_han_muc(exc) or any(m.lower() in chuoi.lower() for m in MAU_LOI_CHAN)


# --- chạy -------------------------------------------------------------------

def mo_ta_cau_hinh(config) -> dict:
    L = config.llm
    return {
        "viet": f"{L.report.provider}:{L.report.model}",
        "boc_tach": f"{L.buoc3.provider}:{L.buoc3.model}",
        "prompt": f"{L.buoc3.prompt_boc_tach}/{L.buoc3.so_khop_trich_dan}",
        "cham_diem": f"{L.scoring.provider}:{L.scoring.model}",
        "snapshot": f"{config.snapshot.che_do} @ {config.snapshot.thu_muc}",
        "tieu_chi_dung": config.workflow_limits.tieu_chi_dung,
        "max_search_rounds": config.workflow_limits.max_search_rounds,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("cau_hoi", help="Tệp câu hỏi (.json hoặc .txt)")
    ap.add_argument("--ten", required=True, help="Tên đợt (thư mục ket_qua/hang_loat/<ten>/; dùng lại để chạy tiếp)")
    ap.add_argument("--snapshot", choices=["tat", "ghi", "phat_lai"], help="Ghi đè snapshot.che_do cho cả đợt")
    ap.add_argument("--chi-id", nargs="*", help="Chỉ chạy các id này")
    ap.add_argument("--gioi-han", type=int, help="Chạy tối đa N câu chưa xong trong lần này")
    ap.add_argument("--tran-claude", type=float, help="Dừng khi chi phí Claude của đợt (mọi lần chạy) đạt N USD")
    ap.add_argument("--nap-db", action="store_true", help="Nạp từng lần chạy vào CSDL ngay khi xong (cần VRA_DATABASE_URL)")
    ap.add_argument("--kiem-tra", action="store_true", help="Chỉ in cấu hình + danh sách việc, KHÔNG gọi API")
    ap.add_argument("--runs-dir", default=str(GOC / "runs"))
    a = ap.parse_args(argv)

    if a.snapshot:
        os.environ["VIRA_SNAPSHOT_CHE_DO"] = a.snapshot
    from vi_research_agent.config import load_config

    load_config.cache_clear()
    config = load_config()
    runs_dir = Path(a.runs_dir)
    thu_muc = GOC / "ket_qua" / "hang_loat" / a.ten
    so = thu_muc / "tien_do.jsonl"

    tat_ca = doc_cau_hoi(Path(a.cau_hoi))
    if a.chi_id:
        tat_ca = [c for c in tat_ca if c["id"] in set(a.chi_id)]
    xong = da_xong(so)
    con = [c for c in tat_ca if c["id"] not in xong]
    if a.gioi_han:
        con = con[: a.gioi_han]
    da_tieu = sum((d.get("chi_phi") or {}).get("claude_usd", 0) for d in doc_so(so))
    ch = mo_ta_cau_hinh(config)

    print("== Cấu hình đợt", a.ten)
    for k, v in ch.items():
        print(f"   {k:18s} {v}")
    print(f"   câu hỏi: {len(tat_ca)} | đã xong: {len(xong)} | sẽ chạy lần này: {len(con)}")
    print(f"   Claude đã tiêu trong đợt: ${da_tieu:.2f}" + (f" / trần ${a.tran_claude:.2f}" if a.tran_claude else ""))
    if config.snapshot.che_do == "tat":
        print("   CẢNH BÁO: snapshot đang TẮT — kết quả tìm kiếm sẽ không được đóng băng cho TN4.")
    if config.snapshot.che_do == "phat_lai":
        print("   (phát lại: câu nào chưa từng chạy ghi sẽ trả rỗng ở bước tìm kiếm)")

    if a.kiem_tra:
        for c in con[:10]:
            print(f"   - {c['id']}: {c['text'][:90]}")
        if len(con) > 10:
            print(f"   … và {len(con) - 10} câu nữa")
        # Biên dịch toàn bộ mã nguồn: lỗi cú pháp ở module chỉ dùng khi chạy
        # thật (tavily_provider.py, 11/11/2026) không lộ qua test với provider giả.
        import py_compile

        loi_bd = []
        for p in sorted((GOC / "src" / "vi_research_agent").rglob("*.py")):
            try:
                py_compile.compile(str(p), doraise=True)
            except py_compile.PyCompileError as exc:
                loi_bd.append(f"{p.relative_to(GOC)}: {str(exc).strip().splitlines()[-1]}")
        print("\n== Biên dịch mã nguồn:", "OK" if not loi_bd else f"{len(loi_bd)} LỖI", flush=True)
        for x in loi_bd:
            print("   [CHẶN]", x)
        print("\n== Preflight", flush=True)
        r = subprocess.run([sys.executable, str(GOC / "scripts" / "preflight.py")], cwd=GOC)
        if loi_bd:
            print("\n(--kiem-tra: chưa gọi API nào.)")
            return 1
        print("\n(--kiem-tra: chưa gọi API nào.)")
        return r.returncode

    if not con:
        print("Không còn câu nào để chạy.")
        return 0

    from vi_research_agent.export.markdown import to_markdown
    from vi_research_agent.llm.nhat_ky import NhatKyLLM
    from vi_research_agent.pipeline.orchestrator import DeepResearchAgent
    from vi_research_agent.pipeline.run_logger import make_run_id, save_run, save_run_do_dang

    print("\nNạp mô hình (một lần cho cả đợt)…", flush=True)
    agent = DeepResearchAgent(config=config)
    loi_lien_tiep = 0
    ma_thoat = 0

    for i, c in enumerate(con, 1):
        if a.tran_claude is not None and da_tieu >= a.tran_claude:
            print(f"\nDỪNG: chi phí Claude ${da_tieu:.2f} đã chạm trần ${a.tran_claude:.2f}.")
            ma_thoat = 2
            break
        run_id = make_run_id()
        bat_dau = datetime.now(timezone.utc).isoformat()
        print(f"\n[{i}/{len(con)}] {c['id']} — {c['text'][:80]}  (run {run_id})", flush=True)
        agent.bat_nhat_ky_llm(NhatKyLLM.cho_run(runs_dir, run_id), run_id)
        t0 = time.time()
        dong = {"id": c["id"], "text": c["text"], "linh_vuc": c.get("linh_vuc", ""), "run_id": run_id,
                "bat_dau": bat_dau, "cau_hinh": ch}
        try:
            state = agent.run(c["text"])
            run_path = save_run(state, agent.config, runs_dir, run_id=run_id)
            md = to_markdown(state.report, state.sources, agent.config.report, state.evidence,
                             state.dependency_edges, state.source_profiles, state.plan)
            (thu_muc / f"{c['id']}.md").parent.mkdir(parents=True, exist_ok=True)
            (thu_muc / f"{c['id']}.md").write_text(md, encoding="utf-8")
            dong.update(trang_thai="xong", run_path=str(run_path), so_cau=len(state.report.statements),
                        so_nhan_dinh=len(state.claims), so_nguon=len(state.sources))
            loi_lien_tiep = 0
            if getattr(state, "het_han_muc", None):
                # Lần chạy xong (phần đã trả tiền được giữ) nhưng một mô hình đã
                # hết hạn mức ở bước phụ → các câu sau cũng sẽ thiếu phần đó.
                dong["het_han_muc"] = state.het_han_muc
        except KeyboardInterrupt as exc:
            p = save_run_do_dang(agent.trang_thai_dang_chay, agent.config, runs_dir, run_id=run_id, exc=exc)
            dong.update(trang_thai="dung_tay", run_path=str(p))
            dong.update(ket_thuc=datetime.now(timezone.utc).isoformat(), giay=round(time.time() - t0),
                        chi_phi=chi_phi_run(runs_dir, run_id))
            ghi_dong(so, dong)
            print(f"\nĐã dừng tay — lưu dở dang: {p}. Chạy lại cùng lệnh để tiếp tục.")
            return 130
        except Exception as exc:  # noqa: BLE001 — một câu hỏng không được làm mất cả đợt
            p = None
            if getattr(agent, "trang_thai_dang_chay", None) is not None:
                try:
                    p = save_run_do_dang(agent.trang_thai_dang_chay, agent.config, runs_dir, run_id=run_id, exc=exc)
                except Exception:  # noqa: BLE001
                    pass
            chan = la_loi_chan(exc)
            dong.update(trang_thai="loi_chan" if chan else "loi", loi=f"{type(exc).__name__}: {str(exc)[:500]}",
                        run_path=str(p) if p else None, traceback=traceback.format_exc()[-2000:])
            loi_lien_tiep += 1
            print(f"   LỖI: {type(exc).__name__}: {str(exc)[:200]}")
            if chan:
                dong.update(ket_thuc=datetime.now(timezone.utc).isoformat(), giay=round(time.time() - t0),
                            chi_phi=chi_phi_run(runs_dir, run_id))
                ghi_dong(so, dong)
                print("\nDỪNG CẢ ĐỢT: lỗi khoá / hết tiền / hết hạn mức — các câu sau cũng sẽ hỏng. "
                      "Sửa rồi chạy lại cùng lệnh để tiếp tục.")
                return 3
        dong.update(ket_thuc=datetime.now(timezone.utc).isoformat(), giay=round(time.time() - t0),
                    chi_phi=chi_phi_run(runs_dir, run_id))
        ghi_dong(so, dong)
        da_tieu += dong["chi_phi"]["claude_usd"]
        print(f"   {dong['trang_thai']} · {dong['giay']}s · Claude ${dong['chi_phi']['claude_usd']:.3f} "
              f"(đợt ${da_tieu:.2f}) · đã ghi {so.relative_to(GOC).as_posix()}", flush=True)

        if dong.get("het_han_muc"):
            print(f"\nDỪNG CẢ ĐỢT: {dong['het_han_muc'][:300]}\n"
                  "Câu này đã lưu đủ trừ phần bị ảnh hưởng — chạy bù bằng scripts/chay_lai_bat_dong.py "
                  "sau khi nạp thêm hạn mức, rồi chạy lại cùng lệnh để tiếp tục các câu còn lại.")
            return 3

        if a.nap_db and dong["trang_thai"] == "xong":
            try:
                from vi_research_agent.db import make_engine, nap_llm_jsonl, nap_tep, session_scope

                with session_scope(make_engine()) as s:
                    nap_tep(s, Path(dong["run_path"]))
                    nap_llm_jsonl(s, run_id, runs_dir / f"{run_id}.llm.jsonl")
                print("   đã nạp CSDL")
            except Exception as exc:  # noqa: BLE001
                print(f"   CẢNH BÁO: không nạp được CSDL ({type(exc).__name__}: {str(exc)[:150]}) — tệp vẫn đủ, nạp sau bằng import_run.py")

        if loi_lien_tiep >= SO_LOI_LIEN_TIEP_TOI_DA:
            print(f"\nDỪNG: {loi_lien_tiep} câu liên tiếp vỡ — xem traceback trong {so.name}.")
            ma_thoat = 4
            break

    tong = doc_so(so)
    print(f"\n== Tổng kết đợt {a.ten}: xong {len(da_xong(so))}/{len(tat_ca)} câu, "
          f"lỗi {sum(1 for d in tong if d.get('trang_thai', '').startswith('loi'))} lần thử, "
          f"Claude ${sum((d.get('chi_phi') or {}).get('claude_usd', 0) for d in tong):.2f}")
    return ma_thoat


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
