from typing import Optional

from fastapi import HTTPException

from app.config import settings
from app.services.auth_service import AuthService


class AuthServiceImpl(AuthService):
    def check_access(self, access_token: Optional[str]) -> None:
        if access_token is None or access_token == "":
            raise HTTPException(status_code=401, detail="Маркер доступа не передан")
        if access_token != settings.ACCESS_TOKEN:
            raise HTTPException(status_code=403, detail="Маркер доступа не является корректным")
