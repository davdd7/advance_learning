from flask import Flask, request, jsonify
import os

from models import initialize_data, db, User, Coffee

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_size' : 10,
    'max_overflow' : 20,
    'pool_timeout' : 30,
    'pool_recycle' : 1800,
    'pool_pre_ping' : True
}

db.init_app(app)

@app.route('/hello')
def hello_world():
    return 'Hello world!'


@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    if not data:
        return {
            'error' : 'no data'
        }
    coffee_title = 'not coffee'

    name = data['name']
    has_sale = data['has_sale']
    address = data['address']
    coffee_id = data['coffee_id']

    if coffee_id is not None:
        coffee = Coffee.query.get(coffee_id)

        if coffee:

            coffee_title = coffee.title

    user = User(name=name, has_sale=has_sale, address=address, coffee_id=coffee_id)


    db.session.add(user)
    db.session.commit()


    return jsonify({
        'name': name,
        'coffee_prefer': coffee_title
    })


@app.route('/users/country', methods=['GET'])
def search_by_country():
    search_terms = request.args.get('q', '').strip()

    if not search_terms:
        return jsonify({
            'error': 'not query params',
            'result': [user.to_json() for user in User.query.limit(5).all()]
        })

    return jsonify({
        'status': 'OK',
        'res': [user.to_json() for user in User.get_users_by_country(search_terms)]
    })


@app.route('/coffee/search', methods=['GET'])
def search_coffee():
    search_terms = request.args.get('q', '').strip()

    if not search_terms:
        return {
            'error': 'пустой поисковый запрос'
        }

    coffee = Coffee.full_search(search_terms).limit(20).all()

    res = [{
        'id': co.id,
        'title': co.title,
        'category': co.category,
        'description': co.description,
        'reviews': co.reviews
    } for co in coffee]

    return jsonify({
        'count': len(res),
        'result': res
    })


@app.route('/coffee/reviews', methods=['GET'])
def get_unique_reviews():
    reviews = []

    coffee = Coffee.query.all()

    if not coffee:
        return jsonify({
            'error': 'no coffee in DB'
        })

    for co in coffee:
        for some_r in co.reviews:
            if some_r not in reviews:
                reviews.append(some_r)

    return jsonify({
        'status': 'OK',
        'result': reviews
    })


if __name__ == '__main__':
    with app.app_context():
        initialize_data()
    app.run()