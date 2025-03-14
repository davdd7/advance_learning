from typing import List
from working_with_db import check_booking_room


def available_rooms(check_in_date: str, check_out_date:str, rooms: List[dict]) -> List[dict]:
    """
    проверяет список комнат на занятые. Возвращает список свободных комнат.
    @param check_in_date:
    @param check_out_date:
    @param rooms:
    @return:
    Возвращает список свободных комнат
    """
    available_rooms_list = []


    for room in rooms:
        room_id = room['roomId']
        if check_booking_room(check_in_date, check_out_date, room_id):
            available_rooms_list.append(room)


    return available_rooms_list
