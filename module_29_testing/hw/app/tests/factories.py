import factory
from faker import Faker

import random

from module_29_testing.hw.app.db.models import db, Client, Parking

fake = Faker('ru_RU')


class ClientFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Client
        sqlalchemy_session = db.session

    name = factory.Faker('first_name')
    surname = factory.Faker('last_name')
    credit_card = factory.LazyAttribute(lambda x: f'карта: '
                                                  f'{fake.credit_card_full()[:4]}' if random.random() > 0.3 else None)
    car_number = factory.LazyAttribute(
        lambda x: f'номер: {fake.license_plate()}'
    )


class ParkingFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Parking
        sqlalchemy_session = db.session

    address = factory.LazyFunction(lambda: fake.address())
    opened = factory.LazyFunction(lambda: random.random() > 0.5)
    count_places = factory.LazyFunction(lambda: random.randint(5, 25))
    count_available_places = factory.LazyAttribute(lambda x: random.randint(0, x.count_places))