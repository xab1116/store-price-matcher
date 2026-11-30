"""Polite HTTP fetcher.

- Honest User-Agent, one request at a time, a minimum delay per host
  (or the site's Crawl-delay if it is longer).
- robots.txt is checked for EVERY URL, including each hop of a redirect
  chain. Redirects are followed by hand so a page that is allowed cannot
  silently redirect to one that is disallowed. (This is the bug described
  in GHSA-3jqg-r5pp-rmp2 for mcp-server-fetch: robots.txt was checked once,
  then redirects were followed without checking again.)
- Optional on-disk cache so re-runs during development don't hit the store.
"""
from __future__ import annotations

import hashlib
import time
from pathlib import Path
from urllib import robotparser
from urllib.parse import urljoin, urlsplit

import requests

USER_AGENT = "store-price-matcher/0.1"
MAX_REDIRECTS = 5
DISALLOW_ALL = ["User-agent: *", "Disallow: /"]


class BlockedByRobots(Exception):
    pass


class Fetcher:
    def __init__(self, min_delay: float = 1.0, cache_dir: str | Path | None = None, timeout: int = 20):
        self.min_delay = min_delay
        self.timeout = timeout
        self.cache_dir = Path(cache_dir) if cache_dir else None
        if self.cache_dir:
            self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.session = requests.Session()
        self.session.headers["User-Agent"] = USER_AGENT
        self._robots: dict[str, robotparser.RobotFileParser] = {}
        self._last: dict[str, float] = {}
        self.requests_made = 0
        self.cache_hits = 0
        self.bytes_downloaded = 0

    # robots.txt -------------------------------------------------------
    def _origin(self, url: str) -> str:
        p = urlsplit(url)
        return f"{p.scheme}://{p.netloc}"

    def _robots_for(self, url: str) -> robotparser.RobotFileParser:
        origin = self._origin(url)
        if origin not in self._robots:
            rp = robotparser.RobotFileParser()
            try:
                r = self.session.get(origin + "/robots.txt", timeout=self.timeout)
                self.requests_made += 1
                self.bytes_downloaded += len(r.content)
                if r.status_code >= 500:
                    rp.parse(DISALLOW_ALL)  # server error: be safe, fetch nothing
                elif r.status_code >= 400:
                    rp.parse([])  # no robots.txt: everything allowed
                else:
                    rp.parse(r.text.splitlines())
            except requests.RequestException:
                rp.parse(DISALLOW_ALL)
            self._robots[origin] = rp
        return self._robots[origin]

    def allowed(self, url: str) -> bool:
        return self._robots_for(url).can_fetch(USER_AGENT, url)

    def _wait(self, url: str) -> None:
        origin = self._origin(url)
        delay = max(self.min_delay, float(self._robots_for(url).crawl_delay(USER_AGENT) or 0))
        wait = self._last.get(origin, 0) + delay - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        self._last[origin] = time.monotonic()

    # fetching ---------------------------------------------------------
    def get(self, url: str, retries: int = 2) -> tuple[str, str]:
        """Return (final_url, html). Raises BlockedByRobots or requests errors."""
        if self.cache_dir:
            f = self.cache_dir / (hashlib.sha256(url.encode()).hexdigest() + ".html")
            if f.exists():
                self.cache_hits += 1
                final, _, body = f.read_text(encoding="utf-8").partition("\n")
                return final, body

        current = url
        for _ in range(MAX_REDIRECTS + 1):
            if not self.allowed(current):
                raise BlockedByRobots(current)
            resp = self._request(current, retries)
            if resp.is_redirect or resp.is_permanent_redirect:
                current = urljoin(current, resp.headers["Location"])
                continue  # loop checks robots.txt for the new hop
            resp.raise_for_status()
            resp.encoding = resp.encoding or "utf-8"
            if self.cache_dir:
                f.write_text(current + "\n" + resp.text, encoding="utf-8")
            return current, resp.text
        raise requests.TooManyRedirects(url)

    def _request(self, url: str, retries: int) -> requests.Response:
        for attempt in range(retries + 1):
            self._wait(url)
            try:
                self.requests_made += 1
                r = self.session.get(url, timeout=self.timeout, allow_redirects=False)
                self.bytes_downloaded += len(r.content)
                if r.status_code in (429, 500, 502, 503, 504) and attempt < retries:
                    time.sleep(5 * (attempt + 1))
                    continue
                return r
            except requests.RequestException:
                if attempt == retries:
                    raise
                time.sleep(5 * (attempt + 1))
        raise RuntimeError("unreachable")
