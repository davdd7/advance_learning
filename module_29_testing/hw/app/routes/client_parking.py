from datetime import datetime

from flask import Blueprint, request, jsonify
from sqlalchemy import select

from module_29_testing.hw.app.db.models import Client, Parking, ClientParking, db


client_parking_bp = Blueprint('client_parking', __name__)

@client_parking_bp.route('/client_parkings', methods=['POST'])
def parking_entrance():
    data = request.get_json()

    if not data:
        return jsonify({
            'error': 'no data'
        }), 404

    client_id = data.get('client_id')
    parking_id = data.get('parking_id')

    if not client_id or not db.session.get(Client, client_id):
        return jsonify({
            'error': f'Client not found'
        })

    if not parking_id:
        return jsonify({
            'error': f'No parking id'
        })

    parking = db.session.get(Parking, parking_id)

    if not parking:
        return jsonify({
            'error': 'Parking not found'
        })

    if not parking.opened:
        return jsonify({
            'error': 'парковочка закрыта'
        })

    if not parking.count_available_places or parking.count_available_places < 1:
        return jsonify({
            'error': 'no available places! Please select another parking'
        })

    time_in = datetime.now()

    client_parking = ClientParking(client_id=client_id, parking_id=parking_id, time_in=time_in)

    parking.count_available_places -= 1

    db.session.add(client_parking)
    db.session.commit()

    return jsonify({
        'status': 'ok',
        'result': 'entrance created'
    }), 201


@client_parking_bp.route('/client_parkings', methods=['DELETE'])
def leave_parking():
    data = request.get_json()

    if not data:
        return jsonify({
            'error': 'please insert data'
        })

    client_id = data.get('client_id')
    parking_id = data.get('parking_id')

    client_parking = ClientParking.query.filter_by(
        client_id=client_id,
        parking_id=parking_id
    ).first()

    if not client_parking:
        return jsonify({
            'error': 'no data with this client and parking'
        })

    client = db.session.get(Client, client_id)


    if not client.credit_card:
        return jsonify({
            'error': 'У Вас не привязана карта! По заданию не реализован UPDATE метод, сорри, сиди тут!'
        })


    parking = db.session.get(Parking, parking_id)

    parking.count_available_places += 1

    client_parking.time_out = datetime.now()

    db.session.commit()

    return jsonify({
        'status': 'ok'
    }), 200



