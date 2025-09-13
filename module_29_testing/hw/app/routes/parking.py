from flask import Blueprint, jsonify, request
from module_29_testing.hw.app.db.models import db, Parking


parking_bp = Blueprint('parking', __name__)

@parking_bp.route('/parkings', methods=['POST'])
def create_parking():
    data = request.get_json()

    if not data or not data['address'] or not data['count_places'] or not data['count_available_places']:
        return jsonify({
            'error': 'no data'
        })

    address = data.get('address')
    opened = data.get('opened', True)
    count_places = data.get('count_places')
    count_available_places = data.get('count_available_places')

    if not address or not count_places or not count_available_places:
        return jsonify({
            'error': 'no data'
        })

    parking = Parking(address=address, opened=opened,
                      count_places=count_places, count_available_places=count_available_places)

    db.session.add(parking)
    db.session.commit()

    return jsonify({
        'status': 'ok',
        'result': parking.to_json()
    })