from fastapi import APIRouter, Depends

from core.auth import actor, allow
from core.audit import record
from core.db import transaction
from core.records import scan
from domain import model_changeovers_service as service
from domain.model_changeovers_model import model_changeovers
from domain.model_changeovers_schemas import SwitchModel

router = APIRouter()

@router.get('/model_changeovers')
def list_model_changeovers(user=Depends(actor)):
    with transaction() as conn:
        return scan(conn, model_changeovers)


@router.post('/model_changeovers/switch')
def switch_model(data: SwitchModel, user=Depends(actor)):
    allow(user, ('reviewer',))
    with transaction() as conn:
        output = service.switch_model(conn, user, data)
        record(conn, user, 'model_changeovers.switch_model')
        return output
