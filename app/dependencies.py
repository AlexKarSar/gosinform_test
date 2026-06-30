from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.people_repository import PeopleRepository
from app.services.auth_service import AuthService
from app.services.auth_service_impl import AuthServiceImpl
from app.services.people_service import PeopleService
from app.services.people_service_impl import PeopleServiceImpl


def get_people_repository(db: Session = Depends(get_db)) -> PeopleRepository:
    return PeopleRepository(db)


def get_people_service(
    repository: PeopleRepository = Depends(get_people_repository),
) -> PeopleService:
    return PeopleServiceImpl(repository)


def get_auth_service() -> AuthService:
    return AuthServiceImpl()
