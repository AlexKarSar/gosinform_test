from sqlalchemy import Boolean, Column, Date, DateTime, Integer, String

from app.database import Base


class Person(Base):
    __tablename__ = "lin_table_people"
    __table_args__ = {"schema": "analytical"}

    id_ern = Column(String, primary_key=True)
    surname = Column(String)
    name = Column(String)
    patronymic = Column(String)
    gender = Column(Integer)
    date_of_birth = Column(Date)
    birth_place = Column(String)
    snils = Column(String)
    passport_series = Column(String)
    passport_number = Column(String)
    passport_issue_date = Column(Date)
    birth_certificate_series = Column(String)
    birth_certificate_number = Column(String)
    birth_certificate_date = Column(Date)
    is_dead = Column(Boolean)
    citizenship = Column(String)
    date_insert = Column(DateTime)
    date_update = Column(DateTime)
