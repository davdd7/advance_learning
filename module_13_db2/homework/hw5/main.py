import sqlite3
import random
from typing import List

command_level = ['слабая', 'средняя', 'средняя', 'сильная']
command_name = [
    "Alpha Warriors", "Blazing Phoenix", "Cosmic Titans", "Delta Storm",
    "Eclipse Riders", "Frost Wolves", "Galactic Guardians", "Hydro Hawks",
    "Iron Legends", "Jupiter Strikers", "Kraken Force", "Lunar Falcons",
    "Mystic Dragons", "Neon Knights", "Omega Squad", "Phantom Hunters",
    "Quantum Leapers", "Raging Bulls", "Shadow Spartans", "Thunder Wolves",
    "Ultra Vikings", "Vortex Rebels", "Wild Falcons", "Xeno Warriors",
    "Yellow Jackets", "Zenith Rangers", "Aurora Strikers", "Black Panthers",
    "Crimson Tide", "Diamond Hawks", "Emerald Knights", "Firestorm Titans",
    "Golden Eagles", "Hurricane Force", "Infinity Wolves", "Jade Dragons",
    "Kingfisher Squad", "Lightning Strikes", "Midnight Wolves", "Nova Knights",
    "Ocean Riders", "Polar Bears", "Quicksilver Rebels", "Red Ravens",
    "Silver Sharks", "Tundra Warriors", "Ultraviolet Titans", "Venom Strikers",
    "White Tigers", "Yellowstone Wolves", "Zephyr Hawks", "Astro Knights",
    "Blue Phoenix", "Cobalt Titans", "Dark Wolves", "Eagle Force",
    "Frostbite Rebels", "Gladiator Strikers", "Halo Guardians", "Ice Wolves",
    "Jungle Hawks", "Kodiak Titans", "Lynx Warriors", "Mountain Strikers",
    "Nightfall Rebels"
]
rand_countries = [
    "Россия",
    "США",
    "Китай",
    "Германия",
    "Франция",
    "Великобритания",
    "Япония",
    "Индия",
    "Бразилия",
    "Канада",
    "Италия",
    "Испания",
    "Австралия",
    "Мексика",
    "Южная Корея",
    "Южная Африка"
]

insert_commands_to_commands = """
INSERT INTO 'uefa_commands' (command_number, command_name, command_country, command_level)
    VALUES (?, ?, ?, ?);

"""

insert_info_to_draw = """
INSERT INTO 'uefa_draw' (command_number, group_number)
    VALUES (?, ?);
"""

class SuperCommand:
    def __init__(self, command_number: int, command_name: str,
                 command_country: str, command_level: str):
        self.number = command_number
        self.name = command_name
        self.country = command_country
        self.level = command_level


def generate_test_data(
        cursor: sqlite3.Cursor,
        number_of_groups: int
) -> None:
    if 4 <= number_of_groups <= 16:
        com_list, dr_list = command_generator(number_of_groups)
        cursor.executemany(insert_commands_to_commands, com_list)
        cursor.executemany(insert_info_to_draw, dr_list)
    else:
        raise ValueError('You must input from 4 to 16 groups')


def command_generator(groups_number: int) -> tuple:
    group_list: List[tuple] = []
    draw_list: List[tuple] = []
    command_number = 0
    for i in range(groups_number):
        for j in command_level:
            command_number += 1
            data_com = (
                command_number,
                random.choice(command_name),
                random.choice(rand_countries),
                j

            )
            group_list.append(
                data_com
            )
            data_draw = (
                command_number,
                i + 1
            )
            draw_list.append(
                data_draw
            )

    return group_list, draw_list


if __name__ == '__main__':
    number_of_groups: int = int(input('Введите количество групп (от 4 до 16): '))
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        generate_test_data(cursor, number_of_groups)
        conn.commit()
