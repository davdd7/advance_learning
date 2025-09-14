import pytest

from module_29_testing.hw.app.db.models import Client, Parking, ClientParking

@pytest.mark.parametrize("route", ["/clients", "/clients/1"])
def test_status(client, route):
    res = client.get(route)
    assert res.status_code == 200


def test_client_create(client):
    data = {
        'name': 'Боб',
        'surname': 'Иванов',
        'credit_card': 'карта 1',
        'car_number': 'cucumber'
    }

    req = client.post('/clients', json=data)
    assert req.get_json()['status'] == 'ok'


def test_parking_create(client):
    data = {
        'address': 'some_address',
        'opened': True,
        'count_places': 15,
        'count_available_places': 6
    }

    req = client.post('/parkings', json=data)
    assert req.get_json()['status'] == 'ok'

@pytest.mark.parking
def test_parking_entrance(client, db_session):
    new_client = Client(name='John', surname='Сидоров', credit_card='АБВГД', car_number='велосипед')
    db_session.add(new_client)
    db_session.commit()
    data = {
        'client_id': 2,
        'parking_id': 1
    }

    req = client.post('/client_parkings', json=data)

    parking = db_session.get(Parking, 1)

    assert req.status_code == 201
    assert parking.count_available_places == 4

@pytest.mark.parking
def test_leave_parking(client, db_session):
    data = {
        'client_id': 1,
        'parking_id': 1
    }
    places_bef_req = db_session.get(Parking, 1).count_available_places
    req = client.delete('/client_parkings', json=data)
    parking = db_session.get(Parking, 1)

    assert req.status_code == 200
    assert parking.count_available_places == places_bef_req + 1


def test_credit_card(client, client_create):
    client_p = client_create(credit_card=None)
    req = client.delete('/client_parkings', json={'client_id':client_p.id, 'parking_id': 1})
    assert req.get_json().get('error')

def test_opened_parking(client, park_create, client_create):
    client_op = client_create()
    park_closed = park_create(opened=False)
    park_full = park_create(count_available_places=0)

    req_c = client.post('/client_parkings', json={'client_id':client_op.id, 'parking_id':park_closed.id})
    req_f = client.post('/client_parkings', json={'client_id':client_op.id, 'parking_id':park_full.id})

    assert req_c.get_json().get('error') == 'парковочка закрыта'
    assert req_f.get_json().get('error') == 'no available places! Please select another parking'






