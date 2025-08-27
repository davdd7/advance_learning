"""
Сперва я сделал запуск команды:

docker run --name hw-postgres -e POSTGRES_PASSWORD=dbpassword -e POSTGRES_USER=dbuser -e
PGDATA=/var/lib/postgresql/data/pgdata -v ./db:/var/lib/postgresql/data -p 5432:5432 -it postgres

потом подключился в другом терминале
docker exec -it hw-postgres /bin/sh

psql -U dbuser
\c dbuser

"""
import threading

import requests

addresses = []
names = []
coffee = requests.get('https://dummyjson.com/products/search?q=coffee', timeout=5)
print(coffee.json()['products'])

for _ in coffee.json()['products']:
    for i in _['reviews']:
        email = i['reviewerEmail']
        if email not in addresses:
            addresses.append(email)
            names.append(i['reviewerName'])
        if len(addresses) == 10:
            break
    if len(addresses) == 10:
        break

print(addresses)
print(names)

