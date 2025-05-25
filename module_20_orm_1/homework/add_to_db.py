import datetime
from sqlalchemy import func, extract, desc
import csv
from io import TextIOWrapper

from models import Book, Author, Student, session, ReceivingBooks

# author = Author(name='Лев', surname='Толстой')
# book1 = Book(name='Война и мир', release_date=datetime.date(2025, 5, 9), author_id=1)
# book2 = Book(name='Анна Каренина', release_date=datetime.date(2025, 4, 24), author_id=1)
# student = Student(name='Иван', surname='Попов', phone='9998885566',
#                   email='some_em@il.net', average_score=4.21)
#
#
#
# session.add_all([author, book1, book2, student])
#
#
#
# session.commit()

# print((session.query(Book).filter(Book.id ==
if __name__ == '__main__':
    # student1 = session.query(Student).first()
    # book1 = session.query(Book).first()
    # student1.books.append(book1)
    # session.commit()
    # print(student1)
    # rec_book = session.query(Book).first()
    #
    # student = session.query(Student).filter(Student.id == rec_book.students[0].id).all()
    # print(student)
    # student_id = 1
    #
    # # Получаем список айди авторов
    # authors_ids = session.query(Book.author_id)\
    #     .join(ReceivingBooks)\
    #     .filter(ReceivingBooks.student_id == student_id)\
    #     .distinct()\
    #     .all()
    #
    # authors_ids = [a[0] for a in authors_ids]
    # print(authors_ids)
    #
    # unread_books = session.query(Book)\
    #     .where(Book.author_id.in_(authors_ids))\
    #     .where(~Book.loans.any(student_id=student_id))
    #
    # # получить весь список книг у этого автора по айди
    # # Получить те книги, которые не читал
    #
    # for b in unread_books:
    #     print(b)

# Получить среднее количество книг, которые студенты брали в этом месяце
#     """
#     Среднее количество должно быть по количеству книг
#
#     - найти записи о взятии книг с началом в этом месяце
#     - получить книги по каждому студенту, в количестве взятий
#     - получить среднее по ним. Попробовать агрегатную ф-ю avg или суммировать и делить на cnt
#     """
#     def check_date(some_date: datetime, year: int, month: int):
#         return some_date.year == year and some_date.month == month
#     # date_of_loan = session.query(ReceivingBooks.date_of_issue).first()
#     # print(check_date(date_of_loan[0], 2025, 5))
#
#     books_in_month = session.query(ReceivingBooks).\
#         where(ReceivingBooks.date_of_return.is_(None)).\
#         where(extract('year', ReceivingBooks.date_of_issue) == '2025').\
#         where(extract('month', ReceivingBooks.date_of_issue) == '5').\
#         all()
#
#     books_in_month_subquery = session.query(
#         ReceivingBooks.student_id, func.count(ReceivingBooks.id).label('book_count')
#     ).where(
#         extract('year', ReceivingBooks.date_of_issue) == 2025,
#         extract('month', ReceivingBooks.date_of_issue) == 5
#     ).group_by(
#         ReceivingBooks.student_id
#     ).subquery()
#
#     avg_books_loans = session.query(func.avg(books_in_month_subquery.c.book_count)).scalar()
#
#     print(avg_books_loans)


    # Самая популярная книга для студентов с баллом больше 4

    # - Получаем студентов с баллом больше 4
    # - Получаем количество взятий каждой книги, где совпадает id студента (группируем через подзапрос)
    # - Проверяем какая из них бралась чаще остальных

    # good_students = session.query(Student.id).where(Student.average_score >= 4).all()
    #
    # good_students_id = [st[0] for st in good_students]
    #
    # popular_book_id = session.query(
    #     ReceivingBooks.book_id,
    #     func.count(ReceivingBooks.id).label('count')
    # ).where(
    #     ReceivingBooks.student_id.in_(good_students_id)
    # ).group_by(
    #     ReceivingBooks.book_id
    # ).order_by(
    #     desc('count')
    # ).limit(1).first()
    #
    # popular_book = session.query(Book).where(Book.id == popular_book_id[0]).one_or_none()
    #
    # print(popular_book.to_json())


    # Найти ТОП-10 самых читающих студентов
    # Просмотреть по loans??

    # top_students = session.query(Student, func.count(ReceivingBooks.id).label('count')).\
    #     join(ReceivingBooks).\
    #     group_by(Student.id).\
    #     order_by(desc('count')).\
    #     limit(10).all()
    #
    # top_students_list = [st[0] for st in top_students]

    # Работа с файлом csv
    with open('new_file_somecsv.csv', encoding='utf-8-sig', newline='') as csv_fi:
        reader = csv.DictReader(csv_fi, delimiter=';')
        for row in reader:
            print(row)





