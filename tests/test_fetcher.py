"""robots.txt must be checked on every redirect hop, not only the first URL."""
import pytest
import requests

from price_matcher.fetcher import BlockedByRobots, Fetcher


class FakeResponse(requests.Response):
    def __init__(self, status, text="", location=None):
        super().__init__()
        self.status_code = status
        self._content = text.encode()
        self.encoding = "utf-8"
        if location:
            self.headers["Location"] = location


ROBOTS = {
    "https://allowed.test": "User-agent: *\nDisallow: /private/\n",
    "https://other.test": "User-agent: *\nDisallow: /\n",
}
PAGES = {
    "https://allowed.test/page": FakeResponse(200, "<html>ok</html>"),
    "https://allowed.test/jump-same": FakeResponse(302, location="/private/secret"),
    "https://allowed.test/jump-other": FakeResponse(301, location="https://other.test/data"),
    "https://allowed.test/jump-ok": FakeResponse(302, location="/page"),
}


def fake_get(url, **kwargs):
    for origin, body in ROBOTS.items():
        if url == origin + "/robots.txt":
            return FakeResponse(200, body)
    if url in PAGES:
        return PAGES[url]
    pytest.fail(f"fetched a URL that robots.txt forbids: {url}")


@pytest.fixture
def fetcher(monkeypatch):
    f = Fetcher(min_delay=0)
    monkeypatch.setattr(f.session, "get", fake_get)
    return f


def test_allowed_page(fetcher):
    assert fetcher.get("https://allowed.test/page") == ("https://allowed.test/page", "<html>ok</html>")


def test_redirect_to_allowed_page(fetcher):
    assert fetcher.get("https://allowed.test/jump-ok")[0] == "https://allowed.test/page"


def test_redirect_to_disallowed_path_same_host(fetcher):
    with pytest.raises(BlockedByRobots):
        fetcher.get("https://allowed.test/jump-same")


def test_redirect_to_disallowed_other_host(fetcher):
    with pytest.raises(BlockedByRobots):
        fetcher.get("https://allowed.test/jump-other")


def test_disallowed_start_url(fetcher):
    with pytest.raises(BlockedByRobots):
        fetcher.get("https://allowed.test/private/x")
