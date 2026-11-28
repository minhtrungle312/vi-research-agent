"""Cổng truy cập: robots.txt (RFC 9309) và giãn nhịp theo máy chủ."""
from vi_research_agent.search.cong_truy_cap import TEN_AGENT, CongTruyCap


class _DongHo:
    def __init__(self):
        self.t = 100.0
        self.da_ngu: list[float] = []

    def __call__(self):
        return self.t

    def ngu(self, s):
        self.da_ngu.append(round(s, 3))
        self.t += s


def _cong(robots: dict, **kw):
    dh = _DongHo()
    goi: list[str] = []

    def tai(url):
        goi.append(url)
        return robots.get(url)

    return CongTruyCap(tai_robots=tai, dong_ho=dh, ngu=dh.ngu, **kw), dh, goi


def test_robots_cam_duong_dan_va_cho_phep_phan_con_lai():
    c, _, _ = _cong({"https://a.vn/robots.txt": (200, "User-agent: *\nDisallow: /rieng/\n")})
    assert c.cho_phep("https://a.vn/tin/1")
    assert not c.cho_phep("https://a.vn/rieng/2")
    assert c.bi_chan[-1][1] == "robots.txt không cho phép"


def test_luat_rieng_cho_agent_duoc_ap_dung():
    txt = f"User-agent: {TEN_AGENT}\nDisallow: /\n\nUser-agent: *\nAllow: /\n"
    c, _, _ = _cong({"https://a.vn/robots.txt": (200, txt)})
    assert not c.cho_phep("https://a.vn/tin/1")


def test_robots_404_la_duoc_phep_5xx_hoac_mat_ket_noi_la_cam():
    c, _, _ = _cong({"https://a.vn/robots.txt": (404, ""), "https://b.vn/robots.txt": (503, "")})
    assert c.cho_phep("https://a.vn/x")
    assert not c.cho_phep("https://b.vn/x")
    assert not c.cho_phep("https://khong-ton-tai.vn/x")  # tai() trả None


def test_robots_chi_tai_mot_lan_moi_may_chu():
    c, _, goi = _cong({"https://a.vn/robots.txt": (200, "")})
    for i in range(5):
        c.cho_phep(f"https://a.vn/{i}")
    assert goi == ["https://a.vn/robots.txt"]


def test_gian_nhip_theo_may_chu_va_crawl_delay():
    c, dh, _ = _cong(
        {
            "https://a.vn/robots.txt": (200, "User-agent: *\nCrawl-delay: 5\n"),
            "https://b.vn/robots.txt": (404, ""),
        },
        gian_cach_giay=1.0,
    )
    for u in ["https://a.vn/1", "https://a.vn/2", "https://b.vn/1", "https://b.vn/2"]:
        assert c.cho_phep(u)
        c.cho_luot(u)
    # a.vn: chờ 5s (Crawl-delay > 1s); b.vn: chờ 1s; lần đầu mỗi máy chủ không chờ.
    assert dh.da_ngu == [5.0, 1.0]


def test_crawl_delay_vuot_tran_thi_bo_qua_chu_khong_treo():
    c, _, _ = _cong({"https://a.vn/robots.txt": (200, "User-agent: *\nCrawl-delay: 3600\n")})
    assert not c.cho_phep("https://a.vn/1")
    assert "Crawl-delay" in c.bi_chan[-1][1]


def test_tat_robots_thi_khong_tai_robots():
    c, _, goi = _cong({}, ton_trong_robots=False)
    assert c.cho_phep("https://a.vn/1") and goi == []
