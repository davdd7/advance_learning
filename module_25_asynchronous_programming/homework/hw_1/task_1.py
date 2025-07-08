import asyncio
from pathlib import Path
import time

import aiohttp

from contextlib import asynccontextmanager


URL = "https://cataas.com/cat"
FILE_PATH = Path(__file__).parent / 'cats'
FILE_PATH.mkdir(exist_ok=True, parents=True)
FILE_PATH = FILE_PATH.absolute()

async def get_cat(client: aiohttp.ClientSession, idx):
    """Функция для получения одного кота"""
    async with client.get(URL) as response:
        result = await response.read()
        path_to_write = "{}/{}.png".format(FILE_PATH, idx)
        async with write_and_save_to_disk_contextmanager(path_to_write, result):
            pass


@asynccontextmanager
async def write_and_save_to_disk_contextmanager(fp, data):
    # with open(fp, 'wb') as fi:
    #     yield fi
    def sync_write():
        with open(fp, 'wb') as f:
            f.write(data)

    await asyncio.to_thread(sync_write)
    yield fp


async def get_all_cats():
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        tasks = [get_cat(client, i) for i in range(100)]
        await asyncio.gather(*tasks)

def main():
    start = time.time()
    asyncio.run(get_all_cats())
    print('Время на асинхронном контекстном менеджере: {:.4}'.format(time.time() - start))


if __name__ == "__main__":
    main()

