from datetime import datetime

from flask import Flask, jsonify, request
from sqlalchemy import func

from models import Base, session, Book, ReceivingBooks, Student, engine

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

@app.before_request
def app_before_request_func():

    Base.metadata.create_all(bind=engine)


@app.route('/books', methods=['GET'])
def get_all_books():
    books = session.query(Book).all()
    books_list = []
    for book in books:
        books_list.append(book.to_json())
    return jsonify(books_list=books_list), 200


@app.route('/debtors', methods=['GET'])
def get_all_students_debtors():
    student_id_with_debs = (session.query(ReceivingBooks.student_id).
                            filter(ReceivingBooks.count_date_with_book > 14).
                            all())
    students_with_debtors = list()
    for student_id in student_id_with_debs:
        if student_id:
            stud_with_deb = session.query(Student).filter(Student.id == student_id).one_or_none()
            students_with_debtors.append(stud_with_deb.to_json())

    return jsonify(students_with_debt=students_with_debtors), 200


@app.route('/books/issue', methods=['POST'])
def issue_a_book():
    data = request.get_json()
    student_id = data['student_id']
    book_id = data['book_id']

    student = session.query(Student).filter(Student.id == student_id).one_or_none()
    book = session.query(Book).filter(Book.id == book_id).one_or_none()
    if not student:
        return {'error': 'student with id {} not found'.format(student_id)}, 404

    if not book:
        return {'error': 'book with id {} ot found'.format(book_id)}, 404
    book.count -= 1
    receiving_book = ReceivingBooks(book_id=book_id, student_id=student_id)

    session.add(receiving_book)
    session.commit()
    return {"status": "OK"}


@app.route('/books/return', methods=['POST'])
def return_a_book():
    data = request.get_json()
    student_id = data['student_id']
    book_id = data['book_id']

    received_book = session.query(ReceivingBooks).filter(
        ReceivingBooks.student_id == student_id,
        ReceivingBooks.book_id == book_id,
        ReceivingBooks.date_of_return.is_(None)
    ).limit(1).first()

    if not received_book:
        return {'error': 'Received book with stud {} and book '
                         '{} combination not found'.format(student_id, book_id)}

    received_book.date_of_return = datetime.now()
    book = session.query(Book).filter(Book.id == book_id).one_or_none()

    book.count += 1

    session.commit()
    return {'status': 'OK'}


@app.route('/books/search/<string:query>', methods=['GET'])
def find_books_with_title(query):
    if not query:
        return {'error': 'empty query'}
    books = session.query(Book).filter(
        Book.name.ilike(f'%{query.strip()}%')
    ).all()
    books_list = []
    for book in books:
        books_list.append(book.to_json())
    return jsonify(founded_books=books_list), 200


# Количество оставшихся книг у автора
@app.route('/books/<int:author_id>', methods=['GET'])
def count_books_of_author(author_id):
    books_count = session.query(func.sum(Book.count)).filter(Book.author_id == author_id).scalar()

    return {'books_count': books_count}

if __name__ == '__main__':
    app.run(debug=True)
