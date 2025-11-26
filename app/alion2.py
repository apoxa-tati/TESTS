import asyncio
import time
from typing import List

import aiohttp  # async HTTP
import requests  # sync HTTP


URLS = [
    "https://example.com",
    "https://python.org",
    "https://github.com",
    "https://httpbin.org/get",
]


# --------------------------
# AIOHTTP VERSION (async)
# --------------------------
async def fetch_aiohttp(url: str) -> str:
    async with aiohttp.ClientSession() as session:
        async with session.get(url, timeout=15) as resp:
            resp.raise_for_status()
            return await resp.text()


async def run_aiohttp(urls: List[str]):
    tasks = [asyncio.create_task(fetch_aiohttp(url)) for url in urls]
    return await asyncio.gather(*tasks)


# --------------------------
# REQUESTS VERSION (sync)
# --------------------------
def fetch_requests(url: str) -> str:
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    return resp.text


def run_requests(urls: List[str]):
    return [fetch_requests(url) for url in urls]


# --------------------------
# MAIN
# --------------------------
async def main():
    print("Running aiohttp...")
    t0 = time.perf_counter()
    await run_aiohttp(URLS)
    t_async = time.perf_counter() - t0

    print("Running requests...")
    t1 = time.perf_counter()
    run_requests(URLS)
    t_sync = time.perf_counter() - t1

    print()
    print("=== RESULTS ===")
    print(f"aiohttp (async): {t_async:.3f} sec")
    print(f"requests (sync): {t_sync:.3f} sec")


if __name__ == "__main__":
    asyncio.run(main())
