from sqlalchemy import select

from core.queueing import submit, result
from core.records import get, insert, need, scan
from domain.roof_gauges_model import roof_gauges
from domain.weight_windows_model import weight_windows
from domain.blind_labels_model import blind_labels
from domain.model_candidates_model import DEFAULT_MODEL, gauge_models, model_candidates


def registry_row(conn, gauge, lock=False):
    query = select(gauge_models).where(gauge_models.c.gauge == gauge)
    if lock:
        query = query.with_for_update()
    row = conn.execute(query).mappings().first()
    if row is None:
        conn.execute(gauge_models.insert().values(gauge=gauge, active=DEFAULT_MODEL, labels_revision=0))
        row = conn.execute(select(gauge_models).where(gauge_models.c.gauge == gauge)).mappings().first()
    return dict(row)


def bump_revision(conn, gauge):
    row = registry_row(conn, gauge, lock=True)
    revision = row['labels_revision'] + 1
    conn.execute(gauge_models.update().where(gauge_models.c.gauge == gauge)
                 .values(labels_revision=revision))
    return revision


def active_model(conn, gauge):
    row = conn.execute(select(gauge_models).where(gauge_models.c.gauge == gauge)).mappings().first()
    code = row['active'] if row else DEFAULT_MODEL
    if code == DEFAULT_MODEL:
        return code, None
    return code, get(conn, model_candidates, code)['params']


def train_candidate(conn, user, data):
    gauge = get(conn, roof_gauges, data.gauge)
    registry_row(conn, gauge['code'], lock=True)
    excluded = {row['window_code'] for row in scan(conn, blind_labels)}
    baseline = [x for x in scan(conn, weight_windows) if x['gauge'] == gauge['code'] and
                x['state'] == '已登记' and x['code'] not in excluded]
    need(len(baseline) >= 30, '至少需要同秤架三十窗基线')
    params = {'held_out': data.held_out, 'quantile': data.quantile, 'random_state': data.random_state}
    need(params['held_out'] < len(baseline), '留出窗数须小于可用基线窗数')
    return submit(user, {'gauge': gauge['code'], 'params': params, 'baseline': baseline}, kind='train')


def register_candidate(conn, user, data):
    run = result(user, data.token)
    need(run.get('kind') == 'train', '仅训练任务可登记为候选模型')
    payload = run['input']
    return insert(conn, model_candidates, code=data.code, gauge=payload['gauge'],
                  params=payload['params'], baseline=run['result']['baseline'], token=data.token)
