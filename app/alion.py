import asyncio

import aiohttp  # популярная async http lib


async def fetch(url: str) -> str:
    # асинхронный GET, не блокирует
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            return await resp.text()


async def main():
    urls = ["https://example.com", "https://python.org", "https://github.com"]

    # запускаем параллельно
    tasks = [asyncio.create_task(fetch(url)) for url in urls]

    results = await asyncio.gather(*tasks)
    print(results)


# стандартный способ запустить event loop
if __name__ == "__main__":
    asyncio.run(main())
