from datetime import date
from typing import Optional

from pydantic import BaseModel


class SearchCriteria(BaseModel):
    surname: Optional[str] = None
    name: Optional[str] = None
    patronymic: Optional[str] = None
    date_of_birth: Optional[date] = None
    document_type: Optional[str] = None
    document_series: Optional[str] = None
    document_number: Optional[str] = None
    document_issue_date: Optional[date] = None
    snils: Optional[str] = None
    gender: Optional[int] = None

    def has_any_filter(self):
        values = [
            self.surname,
            self.name,
            self.patronymic,
            self.date_of_birth,
            self.document_type,
            self.document_series,
            self.document_number,
            self.document_issue_date,
            self.snils,
            self.gender,
        ]
        return any(value is not None for value in values)
