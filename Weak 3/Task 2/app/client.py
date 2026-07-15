import asyncio
import time
from urllib.robotparser import RobotFileParser

import httpx

from .config import settings


class PoliteClient:
    def __init__(self) -> None:
        self._last_request: float = 0.0
        self._rp: RobotFileParser | None = None
        self._headers = {"User-Agent": settings.user_agent}
        self._client = httpx.AsyncClient(headers=self._headers, follow_redirects=True, timeout=30)

    async def _load_robots(self) -> None:
        rp = RobotFileParser()
        rp.set_url(f"{settings.base_url}/robots.txt")
        try:
            resp = await self._client.get(f"{settings.base_url}/robots.txt")
            rp.parse(resp.text.splitlines())
        except Exception:
            rp.allow_all = True
        self._rp = rp

    async def fetch(self, url: str) -> str | None:
        if self._rp is None:
            await self._load_robots()

        assert self._rp is not None
        if not self._rp.can_fetch(settings.user_agent, url):
            return None

        elapsed = time.monotonic() - self._last_request
        if elapsed < settings.request_delay:
            await asyncio.sleep(settings.request_delay - elapsed)

        resp = await self._client.get(url)
        resp.raise_for_status()
        self._last_request = time.monotonic()
        return resp.text

    async def close(self) -> None:
        await self._client.aclose()
