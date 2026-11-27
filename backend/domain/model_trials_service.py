from core.queueing import submit, result
from core.records import get, insert, need, scan
from domain.weight_windows_model import weight_windows
from domain.blind_labels_model import blind_labels
from domain.model_candidates_model import model_candidates
from domain.model_candidates_service import active_model, registry_row
from domain.model_trials_model import model_trials


def evaluate_trial(conn, user, data):
    candidate = get(conn, model_candidates, data.candidate)
    gauge = candidate['gauge']
    revision = registry_row(conn, gauge, lock=True)['labels_revision']
    windows = {x['code']: x for x in scan(conn, weight_windows) if x['gauge'] == gauge}
    labels = [{'window_code': row['window_code'], 'probes': windows[row['window_code']]['probes'],
               'label': row['label']} for row in scan(conn, blind_labels) if row['window_code'] in windows]
    need(labels, '该秤架尚无盲测标签')
    need(any(x['label'] == '真雨' for x in labels) and any(x['label'] == '鸟落' for x in labels),
         '盲测集需同时包含真雨窗和鸟落窗')
    excluded = {x['window_code'] for x in labels}
    baseline = [x for x in windows.values() if x['state'] == '已登记' and x['code'] not in excluded]
    need(len(baseline) >= 30, '至少需要同秤架三十窗基线')
    _, old_params = active_model(conn, gauge)
    return submit(user, {'gauge': gauge, 'candidate': candidate['code'], 'revision': revision,
                         'models': {'old': old_params, 'new': candidate['params']},
                         'baseline': baseline, 'labels': labels}, kind='trial')


def record_trial(conn, user, data):
    run = result(user, data.token)
    need(run.get('kind') == 'trial', '仅试跑测评任务可登记')
    payload, metrics = run['input'], run['result']
    return insert(conn, model_trials, code=data.code, gauge=payload['gauge'],
                  candidate=payload['candidate'], revision=payload['revision'],
                  false_deduct_old=metrics['false_deduct_old'],
                  false_deduct_new=metrics['false_deduct_new'],
                  miss_old=metrics['miss_old'], miss_new=metrics['miss_new'], token=data.token)
