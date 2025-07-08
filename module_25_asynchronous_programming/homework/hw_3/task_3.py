from bs4 import BeautifulSoup
import requests


URL = 'https://yandex.ru/pogoda/ru/saint-petersburg?lat=60.085972&lon=30.355007'

res = requests.get(URL)
bs = BeautifulSoup(res.text, 'lxml')

temp = bs.find('span', class_='AppFactTemperature_value__2qhsG')
print(temp.text)
