from flask import Flask, jsonify, request, abort
from datetime import datetime


ROOM_ID_COUNT = 0
BOOKING_ID_COUNT = 0

def create_room_id():
    global ROOM_ID_COUNT
    ROOM_ID_COUNT += 1
    return ROOM_ID_COUNT


def create_booking_id():
    global BOOKING_ID_COUNT
    BOOKING_ID_COUNT += 1
    return BOOKING_ID_COUNT


bookings = []   # Забронированные комнаты
rooms = []  # Количество комнат

app = Flask(__name__)

@app.route('/add-room', methods=['POST'])
def add_room():
    """
    Посылает запрос на сервер о добавлении помещения. Формат POST запроса:
    "{\n    \"floor\": 1,\n    \"beds\": 1,\n    \"guestNum\": 2,\n    \"price\": 1000\n}"

    Здесь должен отлавливаться запрос (фласком) и добавляться итем с помещением в базу данных (список)

    @return:
    """

    data = request.get_json()


    new_room = {
        'roomId': create_room_id(),
        'floor': data['floor'],
        'beds': data['beds'],
        'guestNum': data['guestNum'],
        'price': data['price']

    }

    rooms.append(new_room)

    return jsonify(new_room)


@app.route('/room', methods=['GET'])
def get_room():
    """
    получает от сервера информацию по комнатам на определенные даты и по количеству гостей
    пример запроса:
    {{url}}/room?checkIn={{checkInDate}}&checkOut={{checkOutDate}}&guestsNum=2

    Данные, которые выдаются:
    \"required\": [roomId, floor, guestNum, beds, price   ],",

    @return:
    """
    # Получаем все аргументы
    check_in_date = request.args.get('checkIn', default=None)
    check_out_date = request.args.get('checkOut', default=None)
    guests_num = int(request.args.get('guestsNum', 1))
    # получаем список комнат, отфильтрованных по количеству гостей
    filtered_rooms = [room for room in rooms if room['guestNum'] >= guests_num]

    # проверяем не занятые номера

    if check_in_date and check_out_date:
        check_in = datetime.strptime(check_in_date, '%Y%m%d')
        check_out = datetime.strptime(check_out_date, '%Y%m%d')

        # Ищем свободные комнаты
        available_rooms = []
        for room in filtered_rooms:
            is_available = True

            for booking_room in bookings:
                if booking_room['roomId'] == room['roomId']:
                    booking_check_in_date = datetime.strptime(booking_room['bookingDates']['checkIn'],
                                                              '%Y%m%d')
                    booking_check_out_date = datetime.strptime(booking_room['bookingDates']['checkOut'],
                                                               '%Y%m%d')

                    if ((booking_check_in_date <= check_in <=booking_check_out_date) or
                            (booking_check_in_date <= check_out <= booking_check_out_date)):
                        is_available = False
                        break

            if is_available:
                available_rooms.append(room)

        filtered_rooms = available_rooms

        return jsonify({'rooms': filtered_rooms}), 200
    return jsonify({'rooms': filtered_rooms}), 200


@app.route('/booking', methods=['POST'])
def create_booking():
    """
    Бронирование номера. Формат бронирования:
    {
  "bookingDates": {
    "checkIn": {{checkInDate}},
    "checkOut": {{checkOutDate}}
  },
  "firstName": "John",
  "lastName": "Smith",
  "roomId": {{roomId}}
}

    @return:
    """

    data = request.get_json()

    print(data)

    if (not data or ('bookingDates' not in data) or
        ('firstName' not in data) or ('lastName' not in data) or ('roomId' not in data)):
        abort(400, description='Необходимо заполнить поля: '
                               'bookingDates, firstName, lastName, roomId')

    room_id = data['roomId']
    check_in = data['bookingDates']['checkIn']
    check_out = data['bookingDates']['checkOut']

    room = next((room for room in rooms if room['roomId'] == room_id), None)
    if not room:
        abort(404, description='Комната не найдена!')



    for booking in bookings:
        if booking['roomId'] == room_id:
            booking_check_in = datetime.strptime(booking['bookingDates']['checkIn'],
                                                 '%Y%m%d')
            booking_check_out = datetime.strptime(booking['bookingDates']['checkOut'],
                                                 '%Y%m%d')

            if ((booking_check_in <= datetime.strptime(check_in, '%Y%m%d') <= booking_check_out) or
                (booking_check_in <= datetime.strptime(check_out, '%Y%m%d') <= booking_check_out)):

                abort(409, description='Комната на эти даты занята')

    new_booking = {
        'bookingId': create_booking_id(),
        'roomId': room_id,
        'firstName': data['firstName'],
        'lastName': data['lastName'],
        'bookingDates': {
            'checkIn': check_in,
            'checkOut': check_out,
        }
    }

    bookings.append(new_booking)
    return jsonify(new_booking), 200


if __name__ == '__main__':
    app.run(debug=True)