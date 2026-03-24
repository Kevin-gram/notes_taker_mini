from datetime import date
from uuid import UUID, uuid4

from app.schemas.note import NoteCreate, NoteUpdate, NoteResponse


notes_db: dict[UUID, NoteResponse] = {}


def create_note(data: NoteCreate) -> NoteResponse:
    note_id = uuid4()
    note = NoteResponse(
        id=note_id,
        title=data.title,
        content=data.content,
        created_at=date.today(),
    )
    notes_db[note_id] = note
    return note


def get_all_notes() -> list[NoteResponse]:
    return list(notes_db.values())


def get_note_by_id(note_id: UUID) -> NoteResponse | None:
    return notes_db.get(note_id)


def update_note(note_id: UUID, data: NoteUpdate) -> NoteResponse | None:
    existing = notes_db.get(note_id)
    if existing is None:
        return None
    updated = existing.model_copy(update=data.model_dump(exclude_unset=True))
    notes_db[note_id] = updated
    return updated


def delete_note(note_id: UUID) -> bool:
    if note_id not in notes_db:
        return False
    del notes_db[note_id]
    return True
