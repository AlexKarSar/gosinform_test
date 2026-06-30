from sqlalchemy.orm import Session

from app.dto.search_criteria import SearchCriteria
from app.entities.person import Person


class PeopleRepository:
    def __init__(self, db: Session):
        self.db = db

    def search(self, criteria: SearchCriteria):
        query = self.db.query(Person)

        if criteria.surname is not None:
            query = query.filter(Person.surname == criteria.surname)
        if criteria.name is not None:
            query = query.filter(Person.name == criteria.name)
        if criteria.patronymic is not None:
            query = query.filter(Person.patronymic == criteria.patronymic)
        if criteria.date_of_birth is not None:
            query = query.filter(Person.date_of_birth == criteria.date_of_birth)
        if criteria.gender is not None:
            query = query.filter(Person.gender == criteria.gender)
        if criteria.snils is not None:
            query = query.filter(Person.snils == criteria.snils)

        if criteria.document_type == "passport":
            if criteria.document_series is not None:
                query = query.filter(Person.passport_series == criteria.document_series)
            if criteria.document_number is not None:
                query = query.filter(Person.passport_number == criteria.document_number)
            if criteria.document_issue_date is not None:
                query = query.filter(Person.passport_issue_date == criteria.document_issue_date)

        if criteria.document_type == "birth_certificate":
            if criteria.document_series is not None:
                query = query.filter(Person.birth_certificate_series == criteria.document_series)
            if criteria.document_number is not None:
                query = query.filter(Person.birth_certificate_number == criteria.document_number)
            if criteria.document_issue_date is not None:
                query = query.filter(Person.birth_certificate_date == criteria.document_issue_date)

        return query.all()

    def find_by_id(self, id_ern: str):
        return self.db.query(Person).filter(Person.id_ern == id_ern).all()
