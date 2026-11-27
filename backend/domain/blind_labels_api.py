from fastapi import APIRouter, Depends

from core.auth import actor, allow
from core.audit import record
from core.db import transaction
from core.records import scan
from domain import blind_labels_service as service
from domain.blind_labels_model import blind_labels
from domain.blind_labels_schemas import NoteLabel, CorrectLabel

router = APIRouter()

@router.get('/blind_labels')
def list_blind_labels(user=Depends(actor)):
    with transaction() as conn:
        return scan(conn, blind_labels)


@router.post('/blind_labels/note-label')
def note_label(data: NoteLabel, user=Depends(actor)):
    allow(user, ('operator', 'reviewer'))
    with transaction() as conn:
        output = service.note_label(conn, user, data)
        record(conn, user, 'blind_labels.note_label')
        return output


@router.post('/blind_labels/correct-label')
def correct_label(data: CorrectLabel, user=Depends(actor)):
    allow(user, ('reviewer',))
    with transaction() as conn:
        output = service.correct_label(conn, user, data)
        record(conn, user, 'blind_labels.correct_label')
        return output
