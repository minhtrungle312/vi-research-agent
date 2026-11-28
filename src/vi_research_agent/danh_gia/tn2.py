"""TN2 — đánh giá bộ phát hiện phụ thuộc giữa NGUỒN trên cặp có nhãn người.

Ba phần, dùng chung một biểu diễn cặp (``CapNguon``):

1. **Xuất cặp để gán nhãn** từ các lần chạy đã lưu (``runs/<id>.json``). Hai
   nhóm cặp:
   * ``cung_nhan_dinh`` — hai nguồn cùng ủng hộ ít nhất một nhận định. Đây
     đúng là các cặp EEC phải phân xử (độc lập hay chép nhau), nên là nhóm
     chính. Cặp âm khó tự nhiên nằm ở đây: cùng nhận định, khác nguồn gốc.
   * ``cung_chu_de`` — hai nguồn ủng hộ nhận định KHÁC nhau nhưng có trích dẫn
     tương đồng cao (cosine BGE-M3). Bù cặp Việt–Anh (mỗi run chỉ ~3 cặp cùng
     nhận định) và thêm cặp âm khó.
   Điểm của các phương pháp KHÔNG ghi vào tệp gán nhãn (gán mù) mà ghi ra tệp
   đặc trưng riêng.

2. **Đặc trưng / phương pháp** — tính được hoàn toàn từ dữ liệu đã lưu (mọi
   ``ExtractedEvidence`` đã có embedding BGE-M3), không gọi mạng, không cần GPU:
   * B0 — coi mọi cặp độc lập (cận dưới);
   * B1 — trùng URL chuẩn hoá hoặc trùng băm toàn văn;
   * B2 — MinHash (Jaccard ước lượng trên 5-gram từ của toàn văn);
   * B3 — MỘT ngưỡng cosine chung cho mọi cặp ngôn ngữ;
   * B5 — phương pháp của luận văn: tín hiệu không-embedding (đăng lại, trích
     lại, cùng nguồn số liệu, metadata) HOẶC cosine vượt ngưỡng TÁCH theo
     cùng ngôn ngữ / xuyên ngữ (ngôn ngữ theo từng đoạn trích).
   Vendi (B4) không phải bộ phát hiện cặp mà là một ước lượng "số nguồn hữu
   hiệu" thay cho EEC — xem ``vendi_score`` và ``so_sanh_eec``.

3. **Đánh giá**: chia dev/test THEO TRUY VẤN, hiệu chỉnh ngưỡng trên dev, báo
   F1 trên test (tổng, cùng ngôn ngữ, xuyên ngữ) kèm khoảng tin cậy bootstrap;
   κ giữa hai người gán.
"""
from __future__ import annotations

import csv
import hashlib
import json
import random
import re
import unicodedata
from dataclasses import asdict, dataclass, field
from itertools import combinations, product
from pathlib import Path
from typing import Iterable, Optional
from urllib.parse import urlsplit

import numpy as np

from ..config import EvidenceMergingConfig
from ..evidence.dependency_graph import build_dependency_graph, gop_trong_so
from ..models.schemas import ExtractedEvidence, Source, SourceLanguage
from ..preprocessing.ngon_ngu import ngon_ngu_trich_dan

NHAN_HOP_LE = ("D0", "D1", "D2", "D3", "D4")
_TIN_HIEU_EMBEDDING = ("near_duplicate_same_language", "cross_lingual_equivalence")


# ---------------------------------------------------------------------------
# Biểu diễn cặp
# ---------------------------------------------------------------------------


@dataclass
class CapNguon:
    cap_id: str
    run_id: str
    truy_van: str
    nhom: str
    sa: str
    sb: str
    url_a: str
    url_b: str
    tieu_de_a: str = ""
    tieu_de_b: str = ""
    ngon_ngu_a: str = ""
    ngon_ngu_b: str = ""
    mien_a: str = ""
    mien_b: str = ""
    nhan_dinh_chung: str = ""
    trich_a: str = ""
    trich_b: str = ""
    dau_a: str = ""
    dau_b: str = ""
    dac_trung: dict = field(default_factory=dict)

    @property
    def xuyen_ngu(self) -> bool:
        return {self.ngon_ngu_a, self.ngon_ngu_b} == {"vi", "en"}


# ---------------------------------------------------------------------------
# Văn bản, URL, MinHash
# ---------------------------------------------------------------------------

_LINK_MD = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
_TU = re.compile(r"[^\W_]+", re.UNICODE)


def _chuan_van_ban(t: str, gioi_han: int = 30000) -> str:
    t = unicodedata.normalize("NFC", _LINK_MD.sub(r"\1", t or ""))[:gioi_han]
    return " ".join(_TU.findall(t.lower()))


def chuan_url(url: str) -> str:
    p = urlsplit((url or "").strip())
    host = p.netloc.lower().removeprefix("www.").removeprefix("m.").removeprefix("amp.")
    duong = re.sub(r"/(amp|index\.html?)/?$", "", p.path).rstrip("/")
    return f"{host}{duong}"


def _shingle(van_ban: str, k: int = 5) -> set[str]:
    tu = van_ban.split()
    if len(tu) < k:
        return {" ".join(tu)} if tu else set()
    return {" ".join(tu[i : i + k]) for i in range(len(tu) - k + 1)}


_P = (1 << 61) - 1
_SO_HAM = 128
_rng = random.Random(20261107)
_A = [_rng.randrange(1, _P) for _ in range(_SO_HAM)]
_B = [_rng.randrange(0, _P) for _ in range(_SO_HAM)]


def minhash(shingles: set[str]) -> Optional[tuple[int, ...]]:
    """MinHash 128 hàm băm (a·h + b) mod p, p = 2^61 − 1. Số nguyên Python
    nên không tràn số; đủ nhanh cho vài trăm nguồn mỗi lần chạy."""
    if not shingles:
        return None
    h = [int.from_bytes(hashlib.blake2b(s.encode("utf-8"), digest_size=7).digest(), "big") for s in shingles]
    return tuple(min((a * x + b) % _P for x in h) for a, b in zip(_A, _B))


def jaccard_minhash(a: Optional[tuple], b: Optional[tuple]) -> float:
    if a is None or b is None:
        return 0.0
    return sum(x == y for x, y in zip(a, b)) / len(a)


# ---------------------------------------------------------------------------
# Trích cặp + đặc trưng từ một lần chạy
# ---------------------------------------------------------------------------


def _lang(e: ExtractedEvidence, nguon: dict[str, Source]) -> SourceLanguage:
    return e.language or ngon_ngu_trich_dan(e.quote, nguon[e.source_id].language)


def _ngon_ngu_nguon(evs: list[ExtractedEvidence], nguon: dict[str, Source]) -> str:
    dem: dict[str, int] = {}
    for e in evs:
        v = _lang(e, nguon).value
        dem[v] = dem.get(v, 0) + 1
    return max(dem, key=dem.get) if dem else "other"


def _cos_max(ea: list[ExtractedEvidence], eb: list[ExtractedEvidence], nguon: dict[str, Source]):
    """(cos lớn nhất mọi cặp, cos lớn nhất cặp cùng ngôn ngữ, cos lớn nhất cặp xuyên ngữ)."""
    best = best_cung = best_xuyen = None
    for x, y in product(ea, eb):
        if x.embedding is None or y.embedding is None:
            continue
        u, v = np.asarray(x.embedding), np.asarray(y.embedding)
        c = float(u @ v / ((np.linalg.norm(u) * np.linalg.norm(v)) or 1.0))
        lx, ly = _lang(x, nguon), _lang(y, nguon)
        best = c if best is None else max(best, c)
        if lx == ly and lx != SourceLanguage.OTHER:
            best_cung = c if best_cung is None else max(best_cung, c)
        elif SourceLanguage.OTHER not in (lx, ly):
            best_xuyen = c if best_xuyen is None else max(best_xuyen, c)
    return best, best_cung, best_xuyen


def cap_tu_run(
    run_path: Path,
    *,
    nguong_chu_de: float = 0.6,
    cfg_gop: Optional[EvidenceMergingConfig] = None,
) -> list[CapNguon]:
    run = json.loads(Path(run_path).read_text(encoding="utf-8"))
    st = run["state"]
    run_id = run.get("run_id") or Path(run_path).stem
    truy_van = (st.get("plan") or {}).get("original_query", "")
    nguon = {s["id"]: Source.model_validate(s) for s in st["sources"]}
    ev = [ExtractedEvidence.model_validate(e) for e in st["evidence"]]
    claims = {c["id"]: c["text"] for c in st.get("claims", [])}
    ev_theo_nguon: dict[str, list[ExtractedEvidence]] = {}
    nhan_dinh_theo_nguon: dict[str, set[str]] = {}
    for e in ev:
        if e.source_id in nguon:
            ev_theo_nguon.setdefault(e.source_id, []).append(e)
            nhan_dinh_theo_nguon.setdefault(e.source_id, set()).add(e.claim_id)

    # Tín hiệu KHÔNG dựa embedding (phần cố định của B5), gộp về cấp nguồn.
    cfg_gop = (cfg_gop or EvidenceMergingConfig()).model_copy(deep=True)
    cfg_gop.enable_signals = {**cfg_gop.enable_signals, **{t: False for t in _TIN_HIEU_EMBEDDING}}
    _, canh = build_dependency_graph(ev, list(nguon.values()), cfg_gop)
    nguon_cua_ev = {e.id: e.source_id for e in ev}
    w_khac: dict[tuple[str, str], float] = {}
    tin_hieu_khac: dict[tuple[str, str], set[str]] = {}
    for (a, b), w in gop_trong_so(canh, cach=cfg_gop.ket_hop_tin_hieu, he_so=cfg_gop.he_so_tin_hieu).items():
        sa, sb = sorted((nguon_cua_ev[a], nguon_cua_ev[b]))
        if sa != sb:
            w_khac[(sa, sb)] = max(w_khac.get((sa, sb), 0.0), w)
    for c in canh:
        sa, sb = sorted((nguon_cua_ev[c.source_a], nguon_cua_ev[c.source_b]))
        if sa != sb:
            tin_hieu_khac.setdefault((sa, sb), set()).add(c.signal.value)

    mh = {sid: minhash(_shingle(_chuan_van_ban(nguon[sid].raw_text or ""))) for sid in ev_theo_nguon}
    bam = {
        sid: hashlib.sha256(_chuan_van_ban(nguon[sid].raw_text or "", 10**9).encode()).hexdigest()
        for sid in ev_theo_nguon
    }
    ds: list[CapNguon] = []
    for sa, sb in combinations(sorted(ev_theo_nguon), 2):
        chung = nhan_dinh_theo_nguon[sa] & nhan_dinh_theo_nguon[sb]
        c_all, c_cung, c_xuyen = _cos_max(ev_theo_nguon[sa], ev_theo_nguon[sb], nguon)
        if not chung and (c_all is None or c_all < nguong_chu_de):
            continue
        A, B = nguon[sa], nguon[sb]
        ea = next((e for e in ev_theo_nguon[sa] if e.claim_id in chung), ev_theo_nguon[sa][0])
        eb = next((e for e in ev_theo_nguon[sb] if e.claim_id == ea.claim_id), ev_theo_nguon[sb][0])
        ds.append(
            CapNguon(
                cap_id=hashlib.sha1(f"{run_id}|{A.url}|{B.url}".encode()).hexdigest()[:12],
                run_id=run_id,
                truy_van=truy_van,
                nhom="cung_nhan_dinh" if chung else "cung_chu_de",
                sa=sa,
                sb=sb,
                url_a=A.url,
                url_b=B.url,
                tieu_de_a=A.title or "",
                tieu_de_b=B.title or "",
                ngon_ngu_a=_ngon_ngu_nguon(ev_theo_nguon[sa], nguon),
                ngon_ngu_b=_ngon_ngu_nguon(ev_theo_nguon[sb], nguon),
                mien_a=A.domain or urlsplit(A.url).netloc,
                mien_b=B.domain or urlsplit(B.url).netloc,
                nhan_dinh_chung=claims.get(ea.claim_id, "") if chung else "",
                trich_a=ea.quote,
                trich_b=eb.quote,
                dau_a=_LINK_MD.sub(r"\1", A.raw_text or "")[:600],
                dau_b=_LINK_MD.sub(r"\1", B.raw_text or "")[:600],
                dac_trung={
                    "b1_trung_url_hoac_bam": float(chuan_url(A.url) == chuan_url(B.url) or bam[sa] == bam[sb]),
                    "b2_minhash": jaccard_minhash(mh[sa], mh[sb]),
                    "cos_max": c_all,
                    "cos_cung_ngon_ngu": c_cung,
                    "cos_xuyen_ngu": c_xuyen,
                    "w_tin_hieu_khac": w_khac.get((sa, sb), 0.0),
                    "tin_hieu_khac": sorted(tin_hieu_khac.get((sa, sb), ())),
                    "so_nhan_dinh_chung": len(chung),
                    "cung_mien": (A.domain or "") == (B.domain or "") and bool(A.domain),
                },
            )
        )
    return ds


# ---------------------------------------------------------------------------
# Chọn mẫu + xuất tệp gán nhãn (gán MÙ: không có điểm phương pháp)
# ---------------------------------------------------------------------------

COT_GAN_NHAN = [
    "cap_id", "truy_van", "url_a", "tieu_de_a", "ngon_ngu_a", "url_b", "tieu_de_b",
    "ngon_ngu_b", "nhan_dinh_chung", "trich_a", "trich_b", "dau_a", "dau_b",
    "gan_doi", "nhan", "nhan_2", "nguoi_gan", "ghi_chu",
]


def chon_mau(
    ds: list[CapNguon],
    so_cap: int,
    *,
    ty_le_xuyen_ngu: float = 0.3,
    ty_le_gan_doi: float = 0.3,
    seed: int = 7,
) -> tuple[list[CapNguon], set[str]]:
    """Ưu tiên: (1) cặp xuyên ngữ tới hạn mức; (2) mọi cặp cùng nhận định;
    (3) cặp cùng chủ đề theo cosine giảm dần. Trả (mẫu đã xáo, id cặp gán đôi)."""
    rng = random.Random(seed)
    da: dict[str, CapNguon] = {}
    xuyen = sorted((c for c in ds if c.xuyen_ngu), key=lambda c: (-(c.dac_trung.get("cos_max") or 0), c.cap_id))
    for c in xuyen[: int(so_cap * ty_le_xuyen_ngu)]:
        da[c.cap_id] = c
    for c in sorted((c for c in ds if c.nhom == "cung_nhan_dinh"), key=lambda c: c.cap_id):
        if len(da) >= so_cap:
            break
        da.setdefault(c.cap_id, c)
    for c in sorted((c for c in ds if c.nhom == "cung_chu_de"), key=lambda c: (-(c.dac_trung.get("cos_max") or 0), c.cap_id)):
        if len(da) >= so_cap:
            break
        da.setdefault(c.cap_id, c)
    mau = sorted(da.values(), key=lambda c: c.cap_id)
    rng.shuffle(mau)
    gan_doi = {c.cap_id for c in rng.sample(mau, int(round(len(mau) * ty_le_gan_doi)))} if mau else set()
    return mau, gan_doi


def xuat_tep(mau: list[CapNguon], gan_doi: set[str], csv_path: Path, dac_trung_path: Path) -> None:
    csv_path = Path(csv_path)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig: Excel trên Windows mở đúng tiếng Việt.
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COT_GAN_NHAN)
        w.writeheader()
        for c in mau:
            d = asdict(c)
            hang = {k: d[k] for k in COT_GAN_NHAN if k in d}
            hang.update({"gan_doi": int(c.cap_id in gan_doi), "nhan": "", "nhan_2": "", "nguoi_gan": "", "ghi_chu": ""})
            w.writerow(hang)
    Path(dac_trung_path).write_text(
        json.dumps(
            {c.cap_id: {k: v for k, v in asdict(c).items() if k not in ("dau_a", "dau_b")} for c in mau},
            ensure_ascii=False,
            indent=1,
        ),
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# Phương pháp: quyết định theo tham số
# ---------------------------------------------------------------------------


def _f(x) -> float:
    return -1.0 if x is None else float(x)


def du_doan(phuong_phap: str, d: dict, tham_so: dict) -> bool:
    if phuong_phap == "B0":
        return False
    if phuong_phap == "B0p":
        return True
    if phuong_phap == "B1":
        return d["b1_trung_url_hoac_bam"] >= 0.5
    if phuong_phap == "B2":
        return d["b2_minhash"] >= tham_so["t"]
    if phuong_phap == "B3":
        return _f(d["cos_max"]) >= tham_so["t"]
    if phuong_phap == "B5":
        return (
            d["w_tin_hieu_khac"] >= tham_so["theta"]
            or _f(d["cos_cung_ngon_ngu"]) >= tham_so["t_cung"]
            or _f(d["cos_xuyen_ngu"]) >= tham_so["t_xuyen"]
        )
    raise ValueError(phuong_phap)


LUOI = {
    "B0": [{}],
    "B0p": [{}],
    "B1": [{}],
    "B2": [{"t": round(t, 2)} for t in np.arange(0.05, 0.96, 0.05)],
    "B3": [{"t": round(t, 2)} for t in np.arange(0.50, 0.99, 0.01)],
    "B5": [
        {"theta": th, "t_cung": round(tc, 2), "t_xuyen": round(tx, 2)}
        for th in (0.5, 0.7, 0.9, 1.01)
        for tc in np.arange(0.70, 0.99, 0.02)
        for tx in np.arange(0.60, 0.97, 0.02)
    ],
}


def _prf(y: list[bool], p: list[bool]) -> dict:
    tp = sum(a and b for a, b in zip(y, p))
    fp = sum((not a) and b for a, b in zip(y, p))
    fn = sum(a and (not b) for a, b in zip(y, p))
    pr = tp / (tp + fp) if tp + fp else 0.0
    rc = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * pr * rc / (pr + rc) if pr + rc else 0.0
    tn = len(y) - tp - fp - fn
    # 13/11/2026: gợi ý trên phiếu phat_lai50 cho ~85% cặp phụ thuộc — F1 lớp
    # dương khi đó cao cả với dự đoán hằng "mọi cặp phụ thuộc". Báo thêm MCC,
    # balanced accuracy và F1 của lớp ĐỘC LẬP, không phụ thuộc tỷ lệ lớp.
    tnr = tn / (tn + fp) if tn + fp else 0.0
    mau = ((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn)) ** 0.5
    pr0 = tn / (tn + fn) if tn + fn else 0.0
    f1_0 = 2 * pr0 * tnr / (pr0 + tnr) if pr0 + tnr else 0.0
    return {"precision": pr, "recall": rc, "f1": f1, "n": len(y), "so_duong": int(sum(y)),
            "mcc": ((tp * tn - fp * fn) / mau) if mau else 0.0, "bal_acc": (rc + tnr) / 2, "f1_doc_lap": f1_0}


# ---------------------------------------------------------------------------
# Đánh giá
# ---------------------------------------------------------------------------


def la_phu_thuoc(nhan: str, nguong: str = "D2") -> bool:
    return NHAN_HOP_LE.index(nhan) >= NHAN_HOP_LE.index(nguong)


def tap_cua(truy_van: str, ty_le_dev: float = 0.4) -> str:
    """Chia THEO TRUY VẤN, tất định: cùng truy vấn luôn rơi cùng một tập."""
    h = int(hashlib.sha256(" ".join(truy_van.lower().split()).encode()).hexdigest(), 16)
    return "dev" if (h % 1000) / 1000 < ty_le_dev else "test"


def _hang_phieu(p: Path):
    """CSV cũ (cột nhan/nhan_2) hoặc phiếu Excel 13/11/2026 (trang TN2_cap_nguon:
    NHÃN NGƯỜI 1/2, tuỳ chọn NHÃN CHỐT). Với Excel, ``nhan`` = nhãn chốt nếu có,
    không thì nhãn người 1; ``nhan_2`` = người 2."""
    if Path(p).suffix.lower() in (".xlsx", ".xlsm"):
        from .doc_phieu import doc_trang

        for r in doc_trang(Path(p), "TN2_cap_nguon"):
            r["nhan_1_goc"] = r.get("nhan_nguoi_1", "")
            r["nhan"] = r.get("nhan_chot") or r.get("nhan_nguoi_1", "")
            r["nhan_2"] = r.get("nhan_nguoi_2", "")
            yield r
        return
    with open(p, encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def doc_nhan(csv_paths: Iterable[Path]) -> dict[str, dict]:
    ra: dict[str, dict] = {}
    for p in csv_paths:
        for r in _hang_phieu(Path(p)):
            r = {k: (v or "").strip() for k, v in r.items()}
            for cot in ("nhan", "nhan_2", "nhan_1_goc"):
                r[cot] = (r.get(cot) or "").upper()
                if r[cot] and r[cot] not in NHAN_HOP_LE:
                    raise ValueError(f"{p}: cặp {r['cap_id']} có {cot}={r[cot]!r}, phải là D0–D4")
            ra[r["cap_id"]] = r
    return ra


def kappa(a: list[str], b: list[str], *, trong_so: Optional[str] = None) -> Optional[float]:
    """Cohen κ; ``trong_so='bac_hai'`` = κ có trọng số bậc hai cho thang thứ tự D0–D4."""
    if not a:
        return None
    if trong_so == "bac_hai":
        nhan = list(NHAN_HOP_LE)
    else:
        nhan = sorted(set(a) | set(b))
    idx = {x: i for i, x in enumerate(nhan)}
    k = len(nhan)
    O = np.zeros((k, k))
    for x, y in zip(a, b):
        O[idx[x], idx[y]] += 1
    n = O.sum()
    E = np.outer(O.sum(1), O.sum(0)) / n
    if trong_so == "bac_hai":
        so = np.arange(k, dtype=float)
        W = (so[:, None] - so[None, :]) ** 2
    else:
        W = 1.0 - np.eye(k)
    mau = (W * E).sum()
    return None if mau == 0 else float(1 - (W * O).sum() / mau)


def _bootstrap_f1(y, p, lan=1000, seed=0) -> tuple[float, float]:
    if not y:
        return (0.0, 0.0)
    rng = np.random.default_rng(seed)
    y, p = np.asarray(y), np.asarray(p)
    f = []
    for _ in range(lan):
        i = rng.integers(0, len(y), len(y))
        f.append(_prf(list(y[i]), list(p[i]))["f1"])
    return float(np.percentile(f, 2.5)), float(np.percentile(f, 97.5))


def danh_gia(
    nhan: dict[str, dict],
    dac_trung: dict[str, dict],
    *,
    nguong_nhan: str = "D2",
    ty_le_dev: float = 0.4,
    chon_theo: str = "f1",
) -> dict:
    cap = []
    for cid, r in nhan.items():
        if not r.get("nhan") or cid not in dac_trung:
            continue
        d = dac_trung[cid]
        cap.append({
            "cap_id": cid,
            # Phiếu 13/11/2026 ghi sẵn tập theo data/eval/chia_tap.json (chia theo
            # câu hỏi, phân tầng lĩnh vực); phiếu cũ không có → chia theo băm.
            "tap": d.get("tap") or tap_cua(d["truy_van"], ty_le_dev),
            "xuyen_ngu": {d["ngon_ngu_a"], d["ngon_ngu_b"]} == {"vi", "en"},
            "y": la_phu_thuoc(r["nhan"], nguong_nhan),
            "dt": d["dac_trung"],
        })
    dev = [c for c in cap if c["tap"] == "dev"]
    test = [c for c in cap if c["tap"] == "test"]
    ket: dict = {
        "so_cap": len(cap),
        "dev": len(dev),
        "test": len(test),
        "so_truy_van_dev": len({dac_trung[c["cap_id"]]["truy_van"] for c in dev}),
        "so_truy_van_test": len({dac_trung[c["cap_id"]]["truy_van"] for c in test}),
        "nguong_nhan": nguong_nhan,
        "ty_le_duong_test": (sum(c["y"] for c in test) / len(test)) if test else None,
        "phuong_phap": {},
    }
    for pp, luoi in LUOI.items():
        tot, f_tot = luoi[0], -1.0
        for ts in luoi:
            f = _prf([c["y"] for c in dev], [du_doan(pp, c["dt"], ts) for c in dev])[chon_theo] if dev else 0.0
            if f > f_tot:
                tot, f_tot = ts, f
        hang = {"tham_so": {k: float(v) for k, v in tot.items()}, "f1_dev": f_tot, "chon_theo": chon_theo}
        for ten, nhom in (
            ("tong", test),
            ("cung_ngon_ngu", [c for c in test if not c["xuyen_ngu"]]),
            ("xuyen_ngu", [c for c in test if c["xuyen_ngu"]]),
        ):
            y = [c["y"] for c in nhom]
            p = [du_doan(pp, c["dt"], tot) for c in nhom]
            hang[ten] = _prf(y, p) | {"f1_ci95": _bootstrap_f1(y, p)}
        ket["phuong_phap"][pp] = hang
    # κ phải dùng nhãn GỐC của người 1 (trước thảo luận), không dùng nhãn chốt.
    hai = [(r.get("nhan_1_goc") or r["nhan"], r["nhan_2"]) for r in nhan.values()
           if (r.get("nhan_1_goc") or r.get("nhan")) and r.get("nhan_2")]
    ket["kappa"] = {
        "so_cap_gan_doi": len(hai),
        "nhi_phan": kappa(
            [str(la_phu_thuoc(a, nguong_nhan)) for a, _ in hai],
            [str(la_phu_thuoc(b, nguong_nhan)) for _, b in hai],
        ),
        "bac_hai_D0_D4": kappa([a for a, _ in hai], [b for _, b in hai], trong_so="bac_hai"),
    }
    # Mô hình gợi ý như "người gán thứ ba". So với NGƯỜI 2 mới có nghĩa: người 1
    # gán khi có thể xem gợi ý.
    goi = [(r["nhan_2"], r["goi_y_nhan"].upper()) for r in nhan.values()
           if r.get("nhan_2") and (r.get("goi_y_nhan") or "").upper() in NHAN_HOP_LE]
    ket["kappa_nguoi2_goi_y"] = {
        "so_cap": len(goi),
        "nhi_phan": kappa([str(la_phu_thuoc(a, nguong_nhan)) for a, _ in goi],
                          [str(la_phu_thuoc(b, nguong_nhan)) for _, b in goi]) if goi else None,
        "bac_hai_D0_D4": kappa([a for a, _ in goi], [b for _, b in goi], trong_so="bac_hai") if goi else None,
    }
    return ket


# ---------------------------------------------------------------------------
# B4 — Vendi: một ước lượng "số nguồn hữu hiệu" thay cho EEC
# ---------------------------------------------------------------------------


def vendi_score(embeddings) -> float:
    """exp(entropy của phổ trị riêng K/n), K = ma trận cosine (cắt về ≥ 0).

    n vector giống hệt nhau → 1; n vector trực giao → n. Khác EEC ở chỗ nó đo
    ĐA DẠNG NỘI DUNG, không đo nguồn gốc: hai bài độc lập viết cùng một ý cũng
    bị coi là "một" — đây chính là điểm luận văn cần đối chiếu.
    """
    X = np.asarray(embeddings, dtype=float)
    if X.ndim != 2 or len(X) == 0:
        return 0.0
    X = X / np.clip(np.linalg.norm(X, axis=1, keepdims=True), 1e-12, None)
    K = np.clip(X @ X.T, 0.0, None) / len(X)
    lam = np.clip(np.linalg.eigvalsh(K), 0.0, None)
    lam = lam[lam > 1e-12]
    lam = lam / lam.sum()
    return float(np.exp(-(lam * np.log(lam)).sum()))


def so_sanh_eec(
    run_paths: Iterable[Path], nhan: dict[str, dict], dac_trung: dict[str, dict], nguong_nhan: str = "D2"
) -> list[dict]:
    """Với nhận định mà MỌI cặp nguồn đã có nhãn: EEC 'thật' = số thành phần
    liên thông theo cặp phụ thuộc. So với số nguồn thô, Vendi, và EEC đã tính
    trong run (tham số lúc chạy)."""
    import networkx as nx

    nhan_cap: dict[tuple[str, str, str], bool] = {}
    for cid, r in nhan.items():
        if r.get("nhan") and cid in dac_trung:
            d = dac_trung[cid]
            nhan_cap[(d["run_id"], *sorted((d["sa"], d["sb"])))] = la_phu_thuoc(r["nhan"], nguong_nhan)
    ra = []
    for rp in run_paths:
        run = json.loads(Path(rp).read_text(encoding="utf-8"))
        rid, st = run.get("run_id") or Path(rp).stem, run["state"]
        eec_run = {m["claim_id"]: m.get("effective_evidence_count") for m in st.get("metrics", [])}
        theo: dict[str, dict[str, list]] = {}
        for e in st["evidence"]:
            if e.get("embedding"):
                theo.setdefault(e["claim_id"], {}).setdefault(e["source_id"], []).append(e["embedding"])
        for cid, d in theo.items():
            ids = sorted(d)
            if len(ids) < 2:
                continue
            cap = [(rid, a, b) for a, b in combinations(ids, 2)]
            if not all(c in nhan_cap for c in cap):
                continue
            g = nx.Graph()
            g.add_nodes_from(ids)
            g.add_edges_from((c[1], c[2]) for c in cap if nhan_cap[c])
            ra.append({
                "run_id": rid,
                "claim_id": cid,
                "eec_that": nx.number_connected_components(g),
                "so_nguon": len(ids),
                "vendi": vendi_score([np.mean(d[s], axis=0) for s in ids]),
                "eec_run": eec_run.get(cid),
            })
    return ra
