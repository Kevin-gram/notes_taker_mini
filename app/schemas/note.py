from pydantic import BaseModel
from datetime import date
from uuid import UUID


class NoteCreate(BaseModel):
    title: str
    content: str


class NoteUpdate(BaseModel):
    title: str | None = None
    content: str | None = None


class NoteResponse(BaseModel):
    id: UUID
    title: str
    content: str
    created_at: date
