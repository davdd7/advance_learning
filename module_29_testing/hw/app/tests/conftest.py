import pytest

from module_29_testing.hw.app.flask import create_app
from module_29_testing.hw.app.db.models import db, Client, Parking, ClientParking

import datetime



@pytest.fixture(scope='session')
def app():
    import tempfile
    tmp_dir = tempfile.mkdtemp()


    _app = create_app(
        {
            "TESTING": True,
            "INSTANCE_PATH": tmp_dir,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "SQLALCHEMY_TRACK_MODIFICATIONS": False,
            "WTF_CSRF_ENABLED": False
        }
    )

    with _app.app_context():
        db.create_all()
        client = Client(
            name='Иван',
            surname='Иванов',
            credit_card='карта МИР1',
            car_number='X156XB98'
        )
        parking = Parking(
            address='Адрес1',
            opened=True,
            count_places=20,
            count_available_places=5
        )
        db.session.add_all((client, parking))
        client_parking = ClientParking(
            client_id=1,
            parking_id=1,
            time_in=datetime.datetime.now() - datetime.timedelta(hours=2),
            time_out=datetime.datetime.now() - datetime.timedelta(hours=1),
        )
        db.session.add(client_parking)
        db.session.commit()
        yield _app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    yield app.test_client()


@pytest.fixture
def db_session(app):
    with app.app_context():
        yield db.session
        db.session.rollback()

@pytest.fixture
def client_create(db_session):
    def create_client(credit_card='credit card'):
        client = Client(name='No', surname='Name', credit_card=credit_card, car_number='New Number')
        db_session.add(client)
        db_session.commit()
        return client
    return create_client


@pytest.fixture
def park_create(db_session):
    def create_park(opened=True, count_available_places=5):
        parking = Parking(address='no address', opened=opened, count_places=10,
                          count_available_places=count_available_places)
        db_session.add(parking)
        db_session.commit()
        return parking
    return create_park








