from flask import Blueprint, jsonify, request
from module_29_testing.hw.app.db.models import Client, db


client_bp  = Blueprint('client', __name__)

@client_bp.route('/clients', methods=['GET'])
def get_all_clients():
    res_list = []
    clients = Client.query.all()
    for client in clients:
        res_list.append(client.to_json())

    return jsonify({
        'status': 'OK',
        'result': res_list
    }), 200


@client_bp.route('/clients/<int:client_id>', methods=['GET'])
def get_client_by_id(client_id):
    client = Client.query.get(client_id)

    if not client:
        return jsonify({
            'status': 'OK',
            'result': f'Client with id {client_id} not found'
        }), 404

    return jsonify({
        'status': 'ok',
        'result': client.to_json()
    }), 200


@client_bp.route('/clients', methods=['POST'])
def create_client():
    data = request.get_json()

    if not data:
        return jsonify({
            'error': 'no data'
        }), 404

    name = data.get('name')
    surname = data.get('surname')
    credit_card = data.get('credit_card')
    car_number = data.get('car_number')
    parkings = data.get('parkings', [])

    if not name or not surname:
        return jsonify({
            'error': 'enter name and surname!'
        }), 404

    client = Client(name=name, surname=surname, credit_card=credit_card,
                    car_number=car_number, parkings=parkings)

    db.session.add(client)
    db.session.commit()

    return jsonify({
        'status': 'ok',
        'result': client.to_json()
    }), 201

