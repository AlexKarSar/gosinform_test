from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query

from app.dependencies import get_auth_service, get_people_service
from app.dto.person_dto import PeopleResponse
from app.dto.search_criteria import SearchCriteria
from app.services.auth_service import AuthService
from app.services.people_service import PeopleService

router = APIRouter()


@router.get(
    "/search",
    response_model=PeopleResponse,
    summary="Поиск людей в Реестре населения",
    description="Осуществляет поиск людей по указанным параметрам. "
    "Необходимо передать корректный маркер доступа и хотя бы один фильтр.",
)
def search(
    access_token: Optional[str] = Query(
        None, description="Маркер доступа", openapi_examples={"Пример": {"value": "12345"}}
    ),
    surname: Optional[str] = Query(
        None, description="Фамилия", openapi_examples={"Пример": {"value": "Иванов"}}
    ),
    name: Optional[str] = Query(
        None, description="Имя", openapi_examples={"Пример": {"value": "Иван"}}
    ),
    patronymic: Optional[str] = Query(
        None, description="Отчество", openapi_examples={"Пример": {"value": "Иванович"}}
    ),
    date_of_birth: Optional[date] = Query(
        None,
        description="Дата рождения в формате ГГГГ-ММ-ДД",
        openapi_examples={"Пример": {"value": "2000-01-01"}},
    ),
    document_type: Optional[str] = Query(
        None,
        description="Тип документа: passport или birth_certificate",
        openapi_examples={"Пример": {"value": "passport"}},
    ),
    document_series: Optional[str] = Query(
        None, description="Серия документа", openapi_examples={"Пример": {"value": "1234"}}
    ),
    document_number: Optional[str] = Query(
        None, description="Номер документа", openapi_examples={"Пример": {"value": "012345"}}
    ),
    document_issue_date: Optional[date] = Query(
        None,
        description="Дата выдачи документа в формате ГГГГ-ММ-ДД",
        openapi_examples={"Пример": {"value": "2014-01-01"}},
    ),
    snils: Optional[str] = Query(
        None,
        description="СНИЛС без пробелов и разделителей",
        openapi_examples={"Пример": {"value": "12345678912"}},
    ),
    gender: Optional[int] = Query(
        None, description="Пол: 1 — мужской, 2 — женский", openapi_examples={"Пример": {"value": 1}}
    ),
    auth_service: AuthService = Depends(get_auth_service),
    people_service: PeopleService = Depends(get_people_service),
):
    auth_service.check_access(access_token)

    criteria = SearchCriteria(
        surname=surname,
        name=name,
        patronymic=patronymic,
        date_of_birth=date_of_birth,
        document_type=document_type,
        document_series=document_series,
        document_number=document_number,
        document_issue_date=document_issue_date,
        snils=snils,
        gender=gender,
    )

    if not criteria.has_any_filter():
        raise HTTPException(status_code=400, detail="Не передан ни один фильтр")

    people = people_service.search(criteria)
    return PeopleResponse(peoples=people)


@router.get(
    "/get_by_id",
    response_model=PeopleResponse,
    summary="Получение человека по идентификатору в РН",
    description="Возвращает информацию о человеке по уникальному идентификатору в РН.",
)
def get_by_id(
    access_token: Optional[str] = Query(
        None, description="Маркер доступа", openapi_examples={"Пример": {"value": "12345"}}
    ),
    id_ern: Optional[str] = Query(
        None,
        description="Идентификатор человека в РН",
        openapi_examples={"Пример": {"value": "1234567890"}},
    ),
    auth_service: AuthService = Depends(get_auth_service),
    people_service: PeopleService = Depends(get_people_service),
):
    auth_service.check_access(access_token)

    if id_ern is None or id_ern == "":
        raise HTTPException(status_code=400, detail="Не передан параметр id_ern")

    people = people_service.get_by_id(id_ern)
    return PeopleResponse(peoples=people)
