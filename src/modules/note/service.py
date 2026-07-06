from typing import Annotated

from fastapi import Depends

from src.sqlalchemy.service import SqlalchemyService, get_sqlalchemy_service


class NoteService:
    def __init__(
        self,
        sqlalchemy_service: Annotated[
            SqlalchemyService,
            Depends(get_sqlalchemy_service),
        ],
    ) -> None:
        self.sqlalchemy_service = sqlalchemy_service
