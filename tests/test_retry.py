import pytest

from vi_research_agent.llm.retry import with_retry


def test_with_retry_returns_on_first_success():
    calls = []

    def fn():
        calls.append(1)
        return "ok"

    assert with_retry(fn, sleep_fn=lambda s: None) == "ok"
    assert len(calls) == 1


def test_with_retry_retries_then_succeeds():
    calls = {"n": 0}

    def flaky():
        calls["n"] += 1
        if calls["n"] < 3:
            raise ConnectionError("temporary")
        return "recovered"

    sleeps = []
    result = with_retry(flaky, max_attempts=5, sleep_fn=sleeps.append)
    assert result == "recovered"
    assert calls["n"] == 3
    assert sleeps == [1.0, 2.0]  # backoff x2: 1s rồi 2s trước 2 lần thử lại đầu


def test_with_retry_raises_after_exhausting_attempts():
    def always_fails():
        raise ValueError("permanent")

    with pytest.raises(ValueError, match="permanent"):
        with_retry(always_fails, max_attempts=3, sleep_fn=lambda s: None)


def test_with_retry_only_catches_specified_exceptions():
    def raises_type_error():
        raise TypeError("not retryable here")

    with pytest.raises(TypeError):
        with_retry(
            raises_type_error,
            max_attempts=3,
            retry_on=(ConnectionError,),
            sleep_fn=lambda s: None,
        )



class _Loi429(Exception):
    def __init__(self, msg, headers=None):
        super().__init__(msg)
        self.response = type("R", (), {"headers": headers or {}})()


def test_doc_retry_delay_kieu_gemini():
    from vi_research_agent.llm.retry import thoi_gian_cho_server

    e = _Loi429('429 RESOURCE_EXHAUSTED ... "retryDelay": "54s" ... Please retry in 54.36s.')
    assert thoi_gian_cho_server(e) == 54.0
    assert thoi_gian_cho_server(_Loi429("x", headers={"retry-after": "7"})) == 7.0
    assert thoi_gian_cho_server(ConnectionError("mất mạng")) is None


def test_cho_dung_thoi_gian_server_yeu_cau():
    n = {"i": 0}

    def fn():
        n["i"] += 1
        if n["i"] == 1:
            raise _Loi429("Please retry in 54.36s.")
        return "ok"

    sleeps = []
    assert with_retry(fn, sleep_fn=sleeps.append) == "ok"
    assert sleeps == [pytest.approx(55.36)]


def test_yeu_cau_cho_qua_dai_thi_khong_thu_lai():
    n = {"i": 0}

    def fn():
        n["i"] += 1
        raise _Loi429('"retryDelay": "3600s"')

    sleeps = []
    with pytest.raises(_Loi429):
        with_retry(fn, sleep_fn=sleeps.append)
    assert n["i"] == 1 and sleeps == []
