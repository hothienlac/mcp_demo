from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status

from src.modules.auth.service import get_current_user
from src.modules.note.model import NoteModel
from src.modules.note.schema import (
    CreateNoteRequest,
    CreateNoteResponse,
    DeleteNoteResponse,
    Note,
    Notes,
    UpdateNoteRequest,
    UpdateNoteResponse,
)
from src.modules.note.service import NoteService

router = APIRouter(tags=["Note"], dependencies=[Depends(get_current_user)])


def _to_note(note: NoteModel) -> Note:
    return Note(id=str(note.note_id), title=note.note_title, content=note.note_content)


@router.get(
    "/",
    summary="Get Notes",
    description="Returns a list of notes.",
    operation_id="list_notes",
)
def get_notes(
    note_service: Annotated[NoteService, Depends()],
) -> Notes:
    notes = note_service.list_notes()
    return Notes(notes=[_to_note(note) for note in notes])


@router.get(
    "/{note_id}",
    summary="Get Note",
    description="Returns a single note by id.",
    operation_id="get_note",
)
def get_note(
    note_id: UUID,
    note_service: Annotated[NoteService, Depends()],
) -> Note:
    note = note_service.get_note(note_id)
    return _to_note(note)


@router.post(
    "/",
    summary="Create Note",
    description="Creates a new note.",
    status_code=status.HTTP_201_CREATED,
    operation_id="create_note",
)
def create_note(
    payload: CreateNoteRequest,
    note_service: Annotated[NoteService, Depends()],
) -> CreateNoteResponse:
    note = note_service.create_note(payload)
    return CreateNoteResponse(id=str(note.note_id), title=note.note_title, content=note.note_content)


@router.put(
    "/{note_id}",
    summary="Update Note",
    description="Updates an existing note.",
    operation_id="update_note",
)
def update_note(
    note_id: UUID,
    payload: UpdateNoteRequest,
    note_service: Annotated[NoteService, Depends()],
) -> UpdateNoteResponse:
    note = note_service.update_note(note_id, payload)
    return UpdateNoteResponse(id=str(note.note_id), title=note.note_title, content=note.note_content)


@router.delete(
    "/{note_id}",
    summary="Delete Note",
    description="Deletes a note.",
    operation_id="delete_note",
)
def delete_note(
    note_id: UUID,
    note_service: Annotated[NoteService, Depends()],
) -> DeleteNoteResponse:
    note_service.delete_note(note_id)
    return DeleteNoteResponse(message="Note deleted successfully.")
