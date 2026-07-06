from typing import Annotated
from uuid import UUID

from fastapi import Depends, HTTPException, status
from sqlalchemy import select

from src.modules.note.model import NoteModel
from src.modules.note.schema import CreateNoteRequest, UpdateNoteRequest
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

    def list_notes(self) -> list[NoteModel]:
        return list(self.sqlalchemy_service.session.scalars(select(NoteModel)).all())

    def get_note(self, note_id: UUID) -> NoteModel:
        note = self.sqlalchemy_service.session.get(NoteModel, note_id)
        if note is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
        return note

    def create_note(self, payload: CreateNoteRequest) -> NoteModel:
        note = NoteModel(note_title=payload.title, note_content=payload.content)
        self.sqlalchemy_service.add_and_refresh(note)
        return note

    def update_note(self, note_id: UUID, payload: UpdateNoteRequest) -> NoteModel:
        note = self.get_note(note_id)
        note.note_title = payload.title
        note.note_content = payload.content
        self.sqlalchemy_service.flush_and_refresh(note)
        return note

    def delete_note(self, note_id: UUID) -> None:
        note = self.get_note(note_id)
        self.sqlalchemy_service.session.delete(note)
        self.sqlalchemy_service.session.flush()
