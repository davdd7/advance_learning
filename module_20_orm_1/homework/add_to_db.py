import datetime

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
    student_id = 1

    # Получаем список айди авторов
    authors_ids = session.query(Book.author_id)\
        .join(ReceivingBooks)\
        .filter(ReceivingBooks.student_id == student_id)\
        .distinct()\
        .all()

    authors_ids = [a[0] for a in authors_ids]
    print(authors_ids)

    unread_books = session.query(Book)\
        .where(Book.author_id.in_(authors_ids))\
        .where(~Book.loans.any(student_id=student_id))

    # получить весь список книг у этого автора по айди
    # Получить те книги, которые не читал

    for b in unread_books:
        print(b)
