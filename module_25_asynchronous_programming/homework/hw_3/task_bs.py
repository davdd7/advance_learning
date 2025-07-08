import asyncio, aiohttp, aiofiles
from bs4 import BeautifulSoup

URL = 'https://yandex.ru/pogoda/ru/saint-petersburg?lat=60.085972&lon=30.355007'
async def write_links_to_file(some_link: str):
    async with aiofiles.open('links.txt', 'a') as fi:
        await fi.write(some_link + '\n')

async def get_url(client: aiohttp.ClientSession, url: str, count, recursion_count):
    async with client.get(url) as response:
        res = await response.read()
        xml_file = BeautifulSoup(res, 'lxml')
        links = xml_file.find_all('a')
        for link in links:
            https_link = link.get('href')
            if https_link.startswith('http'):
                await write_links_to_file(https_link)
                if count < recursion_count:
                    count += 1
                    await get_url(client=client, url=url, count=count,
                                  recursion_count=recursion_count)



async def get_xml_from_page(url:str, recursion_count: int = 3):
    count = 0
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        await get_url(client, url, count, recursion_count)


if __name__ == '__main__':
    asyncio.run(get_xml_from_page(URL, recursion_count=4))





#Функция, которая принимает URL и получает список ссылок

#Функция, которая