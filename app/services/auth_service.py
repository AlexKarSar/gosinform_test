from abc import ABC, abstractmethod
from typing import Optional


class AuthService(ABC):
    @abstractmethod
    def check_access(self, access_token: Optional[str]) -> None:
        ...
