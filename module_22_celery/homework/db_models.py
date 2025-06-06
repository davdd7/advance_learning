from sqlalchemy import create_engine, String
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column

engine = create_engine('sqlite:///homework_22.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()

class Base(DeclarativeBase):
    pass

class Receiver(Base):
    __tablename__ = 'receivers'

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(50), nullable=False)
    subscribe: Mapped[bool] = mapped_column(default=False)

    def __repr__(self):
        return self.email

