from typing import Annotated

from fastapi import APIRouter, Depends

from src.modules.auth.schema import LoginRequest, LoginResponse
from src.modules.auth.service import AuthService

router = APIRouter(tags=["Auth"])


@router.post(
    "/login",
    summary="User Login",
    description="Authenticate a user and return an access token.",
)
def login(
    payload: LoginRequest,
    auth_service: Annotated[AuthService, Depends()],
) -> LoginResponse:
    return auth_service.login(payload)
