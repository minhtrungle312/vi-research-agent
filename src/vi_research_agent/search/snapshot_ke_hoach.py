"""Đóng băng QUỸ ĐẠO TRUY VẤN cùng với snapshot nguồn.

Vì sao cần (đo 07/11/2026): snapshot nguồn khoá theo NGUYÊN VĂN truy vấn,
nhưng truy vấn do mô hình sinh — kế hoạch ở bước 1 và truy vấn viết lại ở các
vòng sau. Phát lại câu CBAM (run ``20261107T071942Z-a28fb943``) chỉ trúng 5/22
truy vấn so với lần ghi ``b5f50f26``: 17 truy vấn có chữ khác đi một chút nên
trả rỗng, báo cáo còn 34/113 nguồn. Phát lại như thế không đóng băng được gì.

Lưu trong ``<thu_muc snapshot>/ke_hoach/<khoá câu hỏi>.json``:

* ``plan`` — ``ResearchPlan`` của bước 1;
* ``vong`` — ``{"2": [SubQuery...], "3": [...]}``: truy vấn viết lại cho từng
  vòng, giữ nguyên ``id`` nhánh.

Chế độ đi theo ``snapshot.che_do``:

* ``ghi``      — ghi kế hoạch + truy vấn từng vòng (ghi đè lần ghi trước);
* ``phat_lai`` — dùng lại; vòng nào chưa có trong snapshot (lần phát lại chạy
  nhiều vòng hơn lần ghi) thì để mô hình sinh như thường — các truy vấn đó sẽ
  trượt snapshot nguồn và được đếm, không lặng lẽ gọi mạng;
* ``tat``      — không làm gì.

Giới hạn cần ghi trong luận văn: phát lại tái hiện ĐÚNG quỹ đạo truy vấn của
lần ghi. Chiến lược dừng nào muốn tìm bằng truy vấn khác (TN4) thì truy vấn đó
không có trong snapshot — muốn so công bằng, mỗi chiến lược cần lần ghi riêng,
hoặc so trên cùng quỹ đạo và chỉ khác điểm dừng.
"""
from __future__ import annotations

import hashlib
import json
import unicodedata
from pathlib import Path
from typing import Optional

from ..models.schemas import ResearchPlan, SubQuery


def khoa_cau_hoi(cau_hoi: str) -> str:
    chuan = " ".join(unicodedata.normalize("NFC", cau_hoi or "").split()).lower()
    return hashlib.sha256(chuan.encode("utf-8")).hexdigest()[:24]


class SoKeHoach:
    def __init__(self, thu_muc: Path | str, che_do: str) -> None:
        self.che_do = che_do
        self.thu_muc = Path(thu_muc) / "ke_hoach"
        self.da_dung_ke_hoach = False
        """True nếu kế hoạch của lần chạy này lấy từ snapshot (không gọi mô hình)."""
        self.vong_tu_snapshot: list[int] = []

    def _tep(self, cau_hoi: str) -> Path:
        return self.thu_muc / f"{khoa_cau_hoi(cau_hoi)}.json"

    def _doc(self, cau_hoi: str) -> Optional[dict]:
        p = self._tep(cau_hoi)
        if not p.exists():
            return None
        return json.loads(p.read_text(encoding="utf-8"))

    def _ghi(self, cau_hoi: str, du_lieu: dict) -> None:
        self.thu_muc.mkdir(parents=True, exist_ok=True)
        tam = self._tep(cau_hoi).with_suffix(".tmp")
        tam.write_text(json.dumps(du_lieu, ensure_ascii=False, indent=2), encoding="utf-8")
        tam.replace(self._tep(cau_hoi))

    # --- kế hoạch (bước 1) -------------------------------------------------
    def ke_hoach(self, cau_hoi: str) -> Optional[ResearchPlan]:
        if self.che_do != "phat_lai":
            return None
        d = self._doc(cau_hoi)
        if not d or not d.get("plan"):
            return None
        self.da_dung_ke_hoach = True
        return ResearchPlan.model_validate(d["plan"])

    def luu_ke_hoach(self, cau_hoi: str, plan: ResearchPlan) -> None:
        if self.che_do != "ghi":
            return
        # Lần ghi mới bắt đầu lại quỹ đạo: bỏ truy vấn vòng của lần ghi trước.
        self._ghi(cau_hoi, {"query": cau_hoi, "plan": plan.model_dump(mode="json"), "vong": {}})

    # --- truy vấn viết lại (vòng ≥ 2) -------------------------------------
    def truy_van_vong(self, cau_hoi: str, vong: int) -> Optional[list[SubQuery]]:
        if self.che_do != "phat_lai":
            return None
        d = self._doc(cau_hoi) or {}
        ds = (d.get("vong") or {}).get(str(vong))
        if not ds:
            return None
        self.vong_tu_snapshot.append(vong)
        return [SubQuery.model_validate(x) for x in ds]

    def luu_truy_van_vong(self, cau_hoi: str, vong: int, truy_van: list[SubQuery]) -> None:
        if self.che_do != "ghi":
            return
        d = self._doc(cau_hoi) or {"query": cau_hoi, "plan": None, "vong": {}}
        d.setdefault("vong", {})[str(vong)] = [q.model_dump(mode="json") for q in truy_van]
        self._ghi(cau_hoi, d)
