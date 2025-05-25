from datetime import datetime
import csv
from io import TextIOWrapper
import chardet

import logging

from flask import Flask, jsonify, request
from sqlalchemy import func, extract, desc

from models import Base, session, Book, ReceivingBooks, Student, engine, Author

logging.basicConfig(level='INFO')
logger = logging.getLogger(__name__)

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


@app.route('/books/average', methods=['GET'])
def average_books_loans_in_month():
    books_in_month_subquery = session.query(
        ReceivingBooks.student_id, func.count(ReceivingBooks.id).label('book_count')
    ).where(
        extract('year', ReceivingBooks.date_of_issue) == 2025,
        extract('month', ReceivingBooks.date_of_issue) == 5
    ).group_by(
        ReceivingBooks.student_id
    ).subquery()

    avg_books_loans = session.query(func.avg(books_in_month_subquery.c.book_count)).scalar()

    return {'avg_loans': avg_books_loans}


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


@app.route('/books/popular', methods=['GET'])
def most_popular_book():
    good_students = session.query(Student.id).where(Student.average_score >= 4).all()

    good_students_id = [st[0] for st in good_students]

    popular_book_id = session.query(
        ReceivingBooks.book_id,
        func.count(ReceivingBooks.id).label('count')
    ).where(
        ReceivingBooks.student_id.in_(good_students_id)
    ).group_by(
        ReceivingBooks.book_id
    ).order_by(
        desc('count')
    ).limit(1).first()

    popular_book = session.query(Book).where(Book.id == popular_book_id[0]).one_or_none()
    return popular_book.to_json(), 200


@app.route('/books/<int:student_id>/unread_books', methods=['GET'])
def authors_books_unread(student_id: int):
    """
    Возвращает список книг, которые студент не читал у тех авторов, чьи книги он уже читал
    @param student_id:
    @return:
    """
    unread_books_json = []

    authors_ids = session.query(Book.author_id) \
        .join(ReceivingBooks) \
        .filter(ReceivingBooks.student_id == student_id) \
        .distinct() \
        .all()

    authors_ids = [a[0] for a in authors_ids]
    print(authors_ids)

    unread_books = session.query(Book) \
        .where(Book.author_id.in_(authors_ids)) \
        .where(~Book.loans.any(student_id=student_id))

    for ub in unread_books:
        unread_books_json.append(ub.to_json())

    return jsonify(unread_books=unread_books_json), 200

@app.route('/students/top', methods=['GET'])
def get_top_students():
    top_students = session.query(Student, func.count(ReceivingBooks.id).label('count')). \
        join(ReceivingBooks). \
        group_by(Student.id). \
        order_by(desc('count')). \
        limit(10).all()

    top_students_list = [st[0].to_json() for st in top_students]

    return jsonify(top_students=top_students_list), 200


@app.route('/students/upload', methods=['POST'])
def upload_students_from_csv():

    if 'file' not in request.files:
        return {'error': 'not some_file'}

    file = request.files['file']

    # raw = file.read()
    # encoding = chardet.detect(raw)['encoding']
    # content = raw.decode(encoding)
    # print(content)

    csv_file = TextIOWrapper(file.stream, encoding='utf-8-sig')

    reader = csv.DictReader(csv_file, delimiter=';')

    def correct_float_data(float_data:str):
        if ',' in float_data:
            float_data = float_data.replace(',', '.')
        return float(float_data)

    def check_bool(bool_str: str):
        if bool_str == '':
            return False
        return True

    students_list_fi = []
    for row in reader:
        students_list_fi.append({
            'name': row['name'],
            'surname': row['surname'],
            'phone': row['phone'],
            'email': row['email'],
            'average_score': correct_float_data(row['average_score']),
            'scholarship': check_bool(row['scholarship'])
        })
    return students_list_fi
    # session.bulk_insert_mappings(Student, students_list_fi)
    # session.commit()



if __name__ == '__main__':
    app.run(debug=True)
