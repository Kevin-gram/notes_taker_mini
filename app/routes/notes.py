from fastapi import APIRouter, BackgroundTasks, HTTPException
from uuid import UUID
import logging

from app.schemas.note import NoteCreate, NoteUpdate, NoteResponse
from app.services import note_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/notes", tags=["notes"])


def log_action(action: str, note_id: UUID):
    logger.info(f"{action} note {note_id}")


@router.post("/", response_model=NoteResponse, status_code=201)
async def create_note(note: NoteCreate, background_tasks: BackgroundTasks):
    new_note = note_service.create_note(note)
    background_tasks.add_task(log_action, "Created", new_note.id)
    return new_note


@router.get("/", response_model=list[NoteResponse])
async def get_notes():
    return note_service.get_all_notes()


@router.get("/{note_id}", response_model=NoteResponse)
async def get_note(note_id: UUID):
    note = note_service.get_note_by_id(note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.put("/{note_id}", response_model=NoteResponse)
async def update_note(note_id: UUID, note: NoteUpdate):
    updated = note_service.update_note(note_id, note)
    if updated is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return updated


@router.delete("/{note_id}", status_code=204)
async def delete_note(note_id: UUID, background_tasks: BackgroundTasks):
    deleted = note_service.delete_note(note_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Note not found")
    background_tasks.add_task(log_action, "Deleted", note_id)
