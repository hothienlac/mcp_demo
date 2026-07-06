from collections.abc import Generator
from types import TracebackType
from uuid import UUID, uuid4

from loguru import logger
from sqlalchemy.orm import Session

from sqlalchemy import create_engine

from .base_model import SqlAlchemyBaseModel

database_url = "sqlite:///./app.db"

engine = create_engine(
    database_url,
    connect_args={"check_same_thread": False},
    echo=False,
)


class SqlalchemyService:
    def __init__(self) -> None:
        self.session_id: UUID = uuid4()
        self.__session: Session | None = None

    @property
    def session(self) -> Session:
        # Lazy singleton pattern for session
        if self.__session:
            return self.__session
        logger.debug(f"Creating a new database session: {self.session_id}")
        self.__session = Session(engine, expire_on_commit=False)
        return self.__session

    def flush_and_refresh(self, instance: SqlAlchemyBaseModel) -> None:
        self.session.flush()
        self.session.refresh(instance)

    def add_and_refresh(self, instance: SqlAlchemyBaseModel) -> None:
        self.session.add(instance)
        self.flush_and_refresh(instance)

    def __enter__(self) -> "SqlalchemyService":
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        if self.__session:
            logger.debug(f"Closing database session: {self.session_id}")
            try:
                if exc_type is not None:
                    self.session.rollback()
                    logger.error(
                        f"Session {self.session_id} rollback due to exception "
                        f"inside context manager: {exc_value}"
                    )
                else:
                    self.session.commit()
                    logger.debug(f"Session {self.session_id} committed successfully.")
            except Exception as e:
                self.session.rollback()
                logger.error(f"Session {self.session_id} rollback due to error: {e}")
            finally:
                self.session.close()
            self.__session = None


def get_sqlalchemy_service() -> Generator[SqlalchemyService, None, None]:
    with SqlalchemyService() as sqlalchemy_service:
        yield sqlalchemy_service
