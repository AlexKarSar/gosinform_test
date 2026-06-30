from datetime import date
from typing import List, Optional

from pydantic import BaseModel


class PassportDto(BaseModel):
    series: Optional[int] = None
    number: Optional[str] = None
    issue_date: Optional[date] = None


class BirthCertificateDto(BaseModel):
    series: Optional[str] = None
    number: Optional[str] = None
    issue_date: Optional[date] = None


class PersonDto(BaseModel):
    id_ern: Optional[str] = None
    surname: Optional[str] = None
    name: Optional[str] = None
    patronymic: Optional[str] = None
    date_of_birth: Optional[date] = None
    gender: Optional[int] = None
    passport: Optional[PassportDto] = None
    birth_certificate: Optional[BirthCertificateDto] = None
    snils: Optional[str] = None


class PeopleResponse(BaseModel):
    peoples: List[PersonDto]

    model_config = {
        "json_schema_extra": {
            "example": {
                "peoples": [
                    {
                        "id_ern": "1234567890",
                        "surname": "Иванов",
                        "name": "Иван",
                        "patronymic": "Иванович",
                        "date_of_birth": "2000-01-01",
                        "gender": 1,
                        "passport": {
                            "series": 1234,
                            "number": "012345",
                            "issue_date": "2014-01-01",
                        },
                        "birth_certificate": {
                            "series": "1-ЖК",
                            "number": "123456",
                            "issue_date": "2000-01-02",
                        },
                        "snils": "12345678912",
                    }
                ]
            }
        }
    }
