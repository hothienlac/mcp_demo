from pydantic import BaseModel, Field


class Note(BaseModel):
    id: str = Field(..., description="The unique identifier of the note.")
    title: str = Field(..., description="The title of the note.")
    content: str = Field(..., description="The content of the note.")


class Notes(BaseModel):
    notes: list[Note] = Field(..., description="A list of notes.")


class CreateNoteRequest(BaseModel):
    title: str = Field(..., description="The title of the note.")
    content: str = Field(..., description="The content of the note.")


class CreateNoteResponse(BaseModel):
    id: str = Field(..., description="The unique identifier of the created note.")
    title: str = Field(..., description="The title of the created note.")
    content: str = Field(..., description="The content of the created note.")


class UpdateNoteRequest(BaseModel):
    title: str = Field(..., description="The updated title of the note.")
    content: str = Field(..., description="The updated content of the note.")


class UpdateNoteResponse(BaseModel):
    id: str = Field(..., description="The unique identifier of the updated note.")
    title: str = Field(..., description="The updated title of the note.")
    content: str = Field(..., description="The updated content of the note.")


class DeleteNoteResponse(BaseModel):
    message: str = Field(
        ..., description="A message indicating the result of the delete operation."
    )
