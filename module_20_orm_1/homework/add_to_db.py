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

# print((session.query(Book).filter(Book.id == 1).one_or_none()))
print(session.query(ReceivingBooks).filter(ReceivingBooks.id == 1).one_or_none())