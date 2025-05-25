from sqlalchemy import (
    create_engine, String, Date, DateTime,
    Integer, case, func, Boolean, ForeignKey
)
from sqlalchemy.orm import (
    sessionmaker, DeclarativeBase, Mapped,
    mapped_column, validates, relationship
)
from datetime import date, datetime, timedelta
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.ext.associationproxy import association_proxy,AssociationProxy

from sqlalchemy.orm.session import Session as SessionType


from typing import Optional, Union
import re


class Base(DeclarativeBase):
    pass

engine = create_engine("sqlite:///homework_20.db", echo=True)
Session = sessionmaker(bind=engine)
session = Session()

class Book(Base):
    __tablename__ = "books"

    # Основные поля таблицы книг
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    count: Mapped[int] = mapped_column(default=1)
    release_date: Mapped[date] = mapped_column(Date, nullable=False)

    # Связь таблицы книг с таблицей авторов (1 автор много книг)
    author_id: Mapped[int] = mapped_column(ForeignKey('authors.id', ondelete='CASCADE'))
    author: Mapped['Author'] = relationship(back_populates='books', lazy='select') #оно по умолчанию

    #связь с взятыми книгами
    # Формирует список забронированных книг
    loans: Mapped[list['ReceivingBooks']] = relationship(back_populates='book',
                                                         lazy='select',
                                                         cascade='all, delete-orphan') # тоже лези по-умолчанию

    # Список студентов проксируется через ассоциативную таблицу
    students: AssociationProxy[list['Student']] = association_proxy(
        'loans', # то что ищем тут по классу - а именно взятые книги
        'student', # к чему парсируем из промежуточной ассоциативной таблицы
        creator=lambda student: ReceivingBooks(student=student) #type: ignore
    )


    def to_json(self):
        return {b.name: getattr(self, b.name) for b in self.__table__.columns} #type: ignore

    def __repr__(self):
        repr_str = ''
        for key, val in self.to_json().items():
            repr_str += f'{key} : {val} \n'
        return repr_str


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    surname: Mapped[str] = mapped_column(String(20), nullable=False)

    books: Mapped[list['Book']] = relationship(back_populates='author', lazy='select') # тоже по-умолчанию


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    surname: Mapped[str] = mapped_column(String(20), nullable=False)
    phone: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    average_score: Mapped[float] = mapped_column(nullable=False)
    scholarship: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    # список
    loans: Mapped[list['ReceivingBooks']] = relationship(back_populates='student',
                                                         lazy='select',
                                                         cascade='all, delete-orphan') # по умолчанию. 1 запрос

    books: AssociationProxy[list['Book']] = association_proxy(
        'loans',
        'students',
        creator=lambda book: ReceivingBooks(book=book) #type: ignore
    )

    def to_json(self):
        return {s.name: getattr(self, s.name) for s in self.__table__.columns} # type: ignore


    @validates('email')
    def validate_email(self, key, email):
        if not email:
            raise ValueError("Email cannot be empty")

        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            raise ValueError("Invalid email format. Example: user@example.com")

        return email.lower()


    @validates('phone')
    def validate_phone_number(self, key, phone): # noqa
        if not re.fullmatch(r'9\d{9}', phone):
            raise ValueError('Номер телефона должен содержать 10 цифр и начинаться с 9')
        return phone

    @classmethod
    def students_with_scholarship(cls, session): # noqa
        return session.query(cls).filter(cls.scholarship == True).all()

    @classmethod
    def get_average_students(cls, session: SessionType, min_grade): # noqa
        return session.query(cls).filter(cls.average_score >= min_grade).all()

    def __repr__(self):
        return (f"Student. id {self.id}, "
                f"name {self.name}, "
                f"surname {self.surname}, "
                f"phone {self.phone}, "
                f"email {self.email}, "
                f"average_score {self.average_score}, "
                f"scholarship {self.scholarship}")


class ReceivingBooks(Base):
    __tablename__ = "receiving_books"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Связь по внешнему ключу
    book_id: Mapped[int] = mapped_column(ForeignKey('books.id', ondelete='CASCADE'))
    student_id: Mapped[int] = mapped_column(ForeignKey('students.id', ondelete='CASCADE'))

    #Двунаправленная связь
    book: Mapped['Book'] = relationship(back_populates='loans', lazy='joined') #lazy-joined - и книги и студенты должны выгружаться из БД
    student: Mapped['Student'] = relationship(back_populates='loans', lazy='joined')
    # Другие параметры таблицы
    date_of_issue: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    date_of_return: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    @hybrid_property
    def count_date_with_book(self):
        return_date = self.date_of_return or datetime.now()
        days_delta: timedelta = return_date - self.date_of_issue
        return days_delta.days


    @count_date_with_book.expression
    def count_date_with_book(cls): # noqa
        return func.floor(
            case( # noqa
                (cls.date_of_return.is_not(None), # noqa
                 func.julianday(cls.date_of_return) - func.julianday(cls.date_of_issue)),
                else_=func.julianday('now') - func.julianday(cls.date_of_issue)
            )
        ).cast(Integer)

    def __repr__(self):
        return (f'id: {self.id}\n'
                f'book_id: {self.book_id}\n'
                f'student_id: {self.student_id}\n'
                f'date_of_issue: {self.date_of_issue}\n'
                f'date_of_return: {self.date_of_return}')


if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)

    author1 = Author(
        name='Лев',
        surname='Толстой'
    )

    author2 = Author(
        name='Александр',
        surname='Пушкин'
    )

    book1 = Book(
        name='Война и мир',
        count=5,
        author=author1,
        release_date=date(1867, 1, 1)
    )
    book2 = Book(
        name='Анна Каренина',
        count=3,
        author=author1,
        release_date=date(1878, 1, 1)
    )

    book3 = Book(
        name='Дубровский',
        count=4,
        author=author2,
        release_date=date(1841, 1, 1)
    )
    book4 = Book(
        name='Пиковая дама',
        count=3,
        author=author2,
        release_date=date(1834, 1, 1)
    )

    student1 = Student(
        name='Иван',
        surname='Попов',
        phone='9998567456',
        email='ip@example.ru',
        average_score=3.89
    )
    student2 = Student(
        name='Петя',
        surname='Маслов',
        phone='9937418912',
        email='pm@example.ru',
        average_score=4.12
    )
    student3 = Student(
        name='Коля',
        surname='Семенов',
        phone='9826455131',
        email='ks@example.ru',
        average_score=3.89
    )

    session.add_all(
        [author1, author2, student1, student2, student3, book1, book2, book3, book4]
    )

    session.commit()