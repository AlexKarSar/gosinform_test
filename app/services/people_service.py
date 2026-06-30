from abc import ABC, abstractmethod
from typing import List

from app.dto.person_dto import PersonDto
from app.dto.search_criteria import SearchCriteria


class PeopleService(ABC):
    @abstractmethod
    def search(self, criteria: SearchCriteria) -> List[PersonDto]:
        ...

    @abstractmethod
    def get_by_id(self, id_ern: str) -> List[PersonDto]:
        ...
