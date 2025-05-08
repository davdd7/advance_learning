from math import floor

from sqlalchemy import (
    create_engine, String, Date, DateTime,
    floor, Integer, case, func, Boolean
)
from sqlalchemy.orm import (
    sessionmaker, declarative_base, Mapped,
    mapped_column, validates
)
from datetime import date, datetime, timedelta
from sqlalchemy.ext.hybrid import hybrid_property

from sqlalchemy.orm.session import Session as session_type

from typing import Optional
import re


engine = create_engine("sqlite:///homework_20.db")
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    count: Mapped[int] = mapped_column(default=1)
    release_date: Mapped[date] = mapped_column(Date, format="%Y-%m-%d", nullable=False)
    author_id: Mapped[int] = mapped_column(nullable=False)


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    surname: Mapped[str] = mapped_column(String(20), nullable=False)


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    surname: Mapped[str] = mapped_column(String(20), nullable=False)
    phone: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    average_score: Mapped[float] = mapped_column(nullable=False)
    scholarship: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    @validates('phone')
    def validate_phone_number(self, key, phone): # noqa
        if not re.fullmatch(r'9\d{9}', phone):
            raise ValueError('Номер телефона должен содержать 10 цифр и начинаться с 9')
        return phone

    @classmethod
    def students_with_scholarship(cls, session): # noqa
        return session.query(cls).filter(cls.scholarship == True).all()

    @classmethod
    def get_average_students(cls, session: session_type, min_grade): # noqa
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
    book_id: Mapped[int] = mapped_column(nullable=False)
    student_id: Mapped[int] = mapped_column(nullable=False)
    date_of_issue: Mapped[datetime] = mapped_column(DateTime, default=datetime.now())
    date_of_return: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    @hybrid_property
    def count_date_with_book(self):
        return_date = self.date_of_return or datetime.now()
        days_delta: timedelta = return_date - self.date_of_issue
        return days_delta.days


    @count_date_with_book.expression
    def count_date_with_book(cls): # noqa
        return floor(
            case( # noqa
                (cls.date_of_return.is_not(None), # noqa
                 func.julianday(cls.date_of_return) - func.julianday(cls.date_of_issue)),
                else_=func.julianday('now') - func.julianday(cls.date_of_issue)
            )
        ).cast(Integer)
