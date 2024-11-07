"""
Напишите код, который выводит сам себя.
Обратите внимание, что скрипт может быть расположен в любом месте.
"""
import os

result = 0
for n in range(1, 11):
    result += n ** 2

with open(os.path.abspath(__file__), 'r') as file:
    print(file.read())
