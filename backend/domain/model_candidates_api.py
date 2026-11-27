from fastapi import APIRouter, Depends

from core.auth import actor, allow
from core.audit import record
from core.db import transaction
from core.records import scan
from domain import model_candidates_service as service
from domain.model_candidates_model import model_candidates
from domain.model_candidates_schemas import TrainCandidate, RegisterCandidate

router = APIRouter()

@router.get('/model_candidates')
def list_model_candidates(user=Depends(actor)):
    with transaction() as conn:
        return scan(conn, model_candidates)


@router.post('/model_candidates/train')
def train_candidate(data: TrainCandidate, user=Depends(actor)):
    allow(user, ('operator', 'reviewer'))
    with transaction() as conn:
        output = service.train_candidate(conn, user, data)
        record(conn, user, 'model_candidates.train_candidate')
        return output


@router.post('/model_candidates/register')
def register_candidate(data: RegisterCandidate, user=Depends(actor)):
    allow(user, ('reviewer',))
    with transaction() as conn:
        output = service.register_candidate(conn, user, data)
        record(conn, user, 'model_candidates.register_candidate')
        return output
