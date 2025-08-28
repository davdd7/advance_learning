from flask import jsonify
from flask_sqlalchemy import SQLAlchemy
import requests
import random
from sqlalchemy.dialects.postgresql import TSVECTOR
from sqlalchemy import func, cast, String

db = SQLAlchemy()

class Coffee(db.Model):
    __tablename__ = 'coffee'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(200))
    description = db.Column(db.String(200))
    reviews = db.Column(db.JSON, default=list)

    ts_vector = db.Column(TSVECTOR,
                              db.Computed("to_tsvector('russian', coalesce(title, ''))",
                                          persisted=True))

    __table_args__ = (
        db.Index(
            'ix_coffee_title',
            'ts_vector',
            postgresql_using='gin'
        ),
    )

    @classmethod
    def full_search(cls, pat: str):

        if not pat.strip():
            return cls.query.limit(10)

        ts_query = ' & '.join([f'{word}:*' for word in pat.split() if word])

        ts_query_obj = func.to_tsquery('russian', ts_query)

        return cls.query.filter(
            cls.ts_vector.op('@@')(ts_query_obj)
        ).order_by(
            func.ts_rank(cls.ts_vector, ts_query_obj).desc()
        )

    def __repr__(self):
        return f"Coffee {self.title}"


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    has_sale = db.Column(db.Boolean)
    address = db.Column(db.JSON)
    coffee_id = db.Column(db.Integer, db.ForeignKey('coffee.id'))

    surname = db.Column(db.String(20))

    patronomic = db.Column(db.String(20))

    coffee = db.relationship('Coffee', backref=db.backref('users', lazy=True))

    def to_json(self):
        return {
            'id': self.id,
            'name': self.name,
            'has_sale': self.has_sale,
            'address': self.address,
            'coffee_id': self.coffee_id
        }

    @classmethod
    def get_users_by_country(cls, country_name):
        return cls.query.filter(
            func.lower(cast(cls.address['country'], String)).ilike(f'%{country_name.lower()}%')
        ).all()


def get_coffee_from_api():
    resp = requests.get('https://dummyjson.com/products/search?q=coffee', timeout=5)

    json_resp = resp.json()['products'][0]

    title = json_resp['title']
    category = json_resp['category']
    description = json_resp['description']
    reviews = [i['comment'] for i in json_resp['reviews']]

    return {
        'title': title,
        'category': category,
        'description': description,
        'reviews': reviews
    }


def get_user_from_api(u_id):
    resp = requests.get(f'https://dummyjson.com/users/{u_id}', timeout=5)

    json_user_resp = resp.json()

    name = json_user_resp['firstName'] + " " + json_user_resp['lastName']
    has_sale = random.choice([True, False])
    address = json_user_resp['address']
    coffee_id = random.choice([1, None])

    return {
        'name': name,
        'has_sale': has_sale,
        'address': address,
        'coffee_id': coffee_id
    }

def initialize_data():
    from app import app
    with app.app_context():
        db.drop_all()
        db.create_all()

        coffee = Coffee(**get_coffee_from_api())
        db.session.add(coffee)
        users = []
        for i in range(1, 11):
            users.append(User(**get_user_from_api(i)))
        db.session.add_all(users)

        db.session.commit()


if __name__ == '__main__':
    pass