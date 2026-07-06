from datetime import UTC, datetime

import jwt
from fastapi import HTTPException

from src.environment import environment
from src.modules.auth.schema import LoginRequest, LoginResponse, TokenPayload


class AuthService:
    def jwt_encode(self, payload: TokenPayload) -> str:
        payload_dict = payload.model_dump()
        payload_dict["exp"] = datetime.now(UTC) + datetime.timedelta(
            minutes=environment.jwt_expiration_minutes
        )
        return jwt.encode(payload_dict, environment.jwt_secret, algorithm="HS256")

    def login(self, payload: LoginRequest) -> LoginResponse:
        if payload.username == environment.username and payload.password == environment.password:
            token_payload = TokenPayload(sub=payload.username)
            access_token = self.jwt_encode(token_payload)
            return LoginResponse(access_token=access_token)
        raise HTTPException(status_code=401, detail="Invalid username or password")
