from typing import List

from flask import Flask, request, abort, Response, jsonify

from working_with_db import (create_tables, create_room, find_rooms_with_guest_num,
                             check_booking_room, create_booking)
from another_functions import available_rooms


app = Flask(__name__)

@app.route('/add-room', methods=['POST'])
def add_room() -> Response:
    """
    Посылает запрос на сервер о добавлении помещения. Формат POST запроса:
    "{\n    \"floor\": 1,\n    \"beds\": 1,\n    \"guestNum\": 2,\n    \"price\": 1000\n}"

    Здесь должен отлавливаться запрос (фласком) и добавляться итем с помещением в базу данных (список)

    @return:
    Response: Пустой со статусом 200
    """

    data = request.json

    if (not data or ('floor' not in data) or
            ('beds' not in data) or ('guestNum' not in data) or
            ('price' not in data)):
        abort(400, description='Необходимо заполнить поля')

    floor = int(data['floor'])
    beds = int(data['beds'])
    guest_num = int(data['guestNum'])
    price = int(data['price'])

    create_room(floor, beds, guest_num, price)

    return Response(status=200)


@app.route('/room', methods=['GET'])
def get_room() -> tuple[Response, int]:
    """
    Возвращает комнаты. Если указаны даты и количество гостей -
    то фильтрует по нужным датам и количеству

    пример запроса:
    {{url}}/room?checkIn={{checkInDate}}&checkOut={{checkOutDate}}&guestsNum=2

    Данные, которые выдаются:
    \"required\": [roomId, floor, guestNum, beds, price   ],",
    @return:
    tuple[Response, int] - кортеж из JSON объекта и кода ответа
    """
    check_in_date = request.args.get('checkIn', default=None)
    check_out_date = request.args.get('checkOut', default=None)
    guest_num_request = int(request.args.get('guestNum', default=1))

    filtered_rooms: List[dict] = find_rooms_with_guest_num(guest_num_request)

    if check_in_date and check_out_date:
        available_rooms_list = available_rooms(check_in_date, check_out_date, filtered_rooms)

        return jsonify({'rooms': available_rooms_list}), 200

    return jsonify({'rooms': filtered_rooms}), 200


@app.route('/booking', methods=['POST'])
def booking() -> Response:
    """
    Создание бронирования
    @return:
    ответ кода 200
    """
    data = request.json

    if (not data or ('firstName' not in data) or
            ('lastName' not in data) or ('roomId' not in data) or
            ('bookingDates' not in data)):
        abort(400, description='Необходимо заполнить поля')

    room_id = data['roomId']
    first_name = data['firstName']
    last_name = data['lastName']
    check_in = str(data['bookingDates']['checkIn'])
    check_out = str(data['bookingDates']['checkOut'])

    if not check_booking_room(check_in, check_out, room_id):
        abort(409, description='Комната занята на эти даты')

    create_booking(room_id, first_name, last_name, check_in, check_out)
    return Response(status=200)


if __name__ == '__main__':
    create_tables()
    app.run(debug=True)