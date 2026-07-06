from typing import Annotated
from uuid import UUID
from fastapi import APIRouter

from src.modules.note.schema import Notes

router = APIRouter(tags=["Note"])


@router.get(
    "/",
    summary="Get Notes",
    description="Returns a list of notes.",
)
def get_note_service_status() -> Notes:

