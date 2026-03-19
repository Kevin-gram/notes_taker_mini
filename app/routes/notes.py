from fastapi import APIRouter, HTTPException
from datetime import date
from uuid import UUID, uuid4

from app.schemas.note import NoteCreate, NoteUpdate, NoteResponse

router = APIRouter(prefix="/notes", tags=["notes"])

notes_db: dict[UUID, NoteResponse] = {}


@router.post("/", response_model=NoteResponse, status_code=201)
def create_note(note: NoteCreate):
    note_id = uuid4()
    new_note = NoteResponse(
        id=note_id,
        title=note.title,
        content=note.content,
        created_at=date.today(),
    )
    notes_db[note_id] = new_note
    return new_note


@router.get("/", response_model=list[NoteResponse])
def get_notes():
    return list(notes_db.values())


@router.get("/{note_id}", response_model=NoteResponse)
def get_note(note_id: UUID):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes_db[note_id]


@router.put("/{note_id}", response_model=NoteResponse)
def update_note(note_id: UUID, note: NoteUpdate):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    existing = notes_db[note_id]
    updated = existing.model_copy(
        update=note.model_dump(exclude_unset=True)
    )
    notes_db[note_id] = updated
    return updated


@router.delete("/{note_id}", status_code=204)
def delete_note(note_id: UUID):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    del notes_db[note_id]
