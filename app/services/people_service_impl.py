from typing import List

from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError

from app.dto.person_dto import BirthCertificateDto, PassportDto, PersonDto
from app.dto.search_criteria import SearchCriteria
from app.entities.person import Person
from app.repositories.people_repository import PeopleRepository
from app.services.people_service import PeopleService


class PeopleServiceImpl(PeopleService):
    def __init__(self, repository: PeopleRepository):
        self.repository = repository

    def search(self, criteria: SearchCriteria) -> List[PersonDto]:
        try:
            people = self.repository.search(criteria)
        except SQLAlchemyError:
            raise HTTPException(status_code=503, detail="База данных недоступна")
        return [self.to_dto(person) for person in people]

    def get_by_id(self, id_ern: str) -> List[PersonDto]:
        try:
            people = self.repository.find_by_id(id_ern)
        except SQLAlchemyError:
            raise HTTPException(status_code=503, detail="База данных недоступна")
        return [self.to_dto(person) for person in people]

    def to_dto(self, person: Person) -> PersonDto:
        passport = PassportDto(
            series=person.passport_series,
            number=person.passport_number,
            issue_date=person.passport_issue_date,
        )
        birth_certificate = BirthCertificateDto(
            series=person.birth_certificate_series,
            number=person.birth_certificate_number,
            issue_date=person.birth_certificate_date,
        )
        return PersonDto(
            id_ern=person.id_ern,
            surname=person.surname,
            name=person.name,
            patronymic=person.patronymic,
            date_of_birth=person.date_of_birth,
            gender=person.gender,
            passport=passport,
            birth_certificate=birth_certificate,
            snils=person.snils,
        )
