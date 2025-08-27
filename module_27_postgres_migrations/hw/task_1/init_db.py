from app import app
from models import db, initialize_data

with app.app_context():
    initialize_data()
    print('INITIALIZATION BD SUUCCCEEESSSSFFFUUULLLLYYYYY')