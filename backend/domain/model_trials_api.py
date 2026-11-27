from fastapi import APIRouter, Depends

from core.auth import actor, allow
from core.audit import record
from core.db import transaction
from core.records import scan
from domain import model_trials_service as service
from domain.model_trials_model import model_trials
from domain.model_trials_schemas import EvaluateTrial, RecordTrial

router = APIRouter()

@router.get('/model_trials')
def list_model_trials(user=Depends(actor)):
    with transaction() as conn:
        return scan(conn, model_trials)


@router.post('/model_trials/evaluate')
def evaluate_trial(data: EvaluateTrial, user=Depends(actor)):
    allow(user, ('operator', 'reviewer'))
    with transaction() as conn:
        output = service.evaluate_trial(conn, user, data)
        record(conn, user, 'model_trials.evaluate_trial')
        return output


@router.post('/model_trials/record')
def record_trial(data: RecordTrial, user=Depends(actor)):
    allow(user, ('reviewer',))
    with transaction() as conn:
        output = service.record_trial(conn, user, data)
        record(conn, user, 'model_trials.record_trial')
        return output
