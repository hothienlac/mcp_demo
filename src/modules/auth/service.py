from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.environment import environment
from src.modules.auth.schema import LoginRequest, LoginResponse, TokenPayload

http_bearer = HTTPBearer()


class AuthService:
    def jwt_encode(self, payload: TokenPayload) -> str:
        payload_dict = payload.model_dump()
        payload_dict["exp"] = datetime.now(UTC) + timedelta(
            minutes=environment.jwt_expiration_minutes
        )
        return jwt.encode(payload_dict, environment.jwt_secret, algorithm="HS256")

    def jwt_decode(self, token: str) -> TokenPayload:
        try:
            payload_dict = jwt.decode(token, environment.jwt_secret, algorithms=["HS256"])
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid or expired token")
        return TokenPayload(sub=payload_dict["sub"])

    def login(self, payload: LoginRequest) -> LoginResponse:
        if payload.username == environment.username and payload.password == environment.password:
            token_payload = TokenPayload(sub=payload.username)
            access_token = self.jwt_encode(token_payload)
            return LoginResponse(access_token=access_token)
        raise HTTPException(status_code=401, detail="Invalid username or password")


def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(http_bearer)],
    auth_service: Annotated[AuthService, Depends()],
) -> TokenPayload:
    return auth_service.jwt_decode(credentials.credentials)
