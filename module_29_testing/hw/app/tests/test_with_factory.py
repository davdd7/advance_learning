from sqlalchemy import select

from module_29_testing.hw.app.tests.factories import ClientFactory, ParkingFactory
from module_29_testing.hw.app.db.models import Parking


def test_create_client_with_factory(client):
    new_client = ClientFactory.build()
    data = {
        'name': new_client.name,
        'surname': new_client.surname,
        'credit_card': new_client.credit_card,
        'car_number': new_client.car_number
    }

    res = client.post('/clients', json=data)

    assert res.get_json()['result']['name'] == new_client.name


def test_create_parking_with_factory(client, db_session):
    new_park = ParkingFactory.build()
    data = {
        'address': new_park.address,
        'opened': new_park.opened,
        'count_places': new_park.count_places,
        'count_available_places': new_park.count_available_places
    }

    res = client.post('/parkings', json=data)

    park_db = db_session.scalar(select(Parking).where(Parking.address.ilike(new_park.address)))

    assert res.get_json()['result'] == park_db.to_json()