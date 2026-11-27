from core.records import get, insert, need
from domain.model_candidates_model import gauge_models, model_candidates
from domain.model_candidates_service import registry_row
from domain.model_trials_model import model_trials
from domain.model_changeovers_model import model_changeovers


def switch_model(conn, user, data):
    trial = get(conn, model_trials, data.trial)
    candidate = get(conn, model_candidates, trial['candidate'])
    gauge = trial['gauge']
    registry = registry_row(conn, gauge, lock=True)
    need(registry['active'] != candidate['code'], '该候选模型已是当前启用版')
    need(trial['revision'] == registry['labels_revision'], '盲测标签已更正，换版前需重新测评')
    need(trial['false_deduct_new'] <= trial['false_deduct_old'] and
         trial['miss_new'] <= trial['miss_old'], '新模型错扣真雨或漏判鸟落次数增加，不准换版')
    row = insert(conn, model_changeovers, code=data.code, gauge=gauge, candidate=candidate['code'],
                 trial=trial['code'], from_model=registry['active'], to_model=candidate['code'])
    conn.execute(gauge_models.update().where(gauge_models.c.gauge == gauge).values(active=candidate['code']))
    return row
