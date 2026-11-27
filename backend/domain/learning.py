import numpy as np
from sklearn.decomposition import FastICA
from sklearn.preprocessing import StandardScaler

DEFAULTS = {'held_out': 12, 'quantile': .95, 'random_state': 24}

def _params(value):
    value = value or {}
    return {'held_out': int(value.get('held_out', DEFAULTS['held_out'])),
            'quantile': float(value.get('quantile', DEFAULTS['quantile'])),
            'random_state': int(value.get('random_state', DEFAULTS['random_state']))}

def _fit(baseline, params):
    matrix = [r['probes'] for r in baseline]
    train, test = matrix[:-params['held_out']], matrix[-params['held_out']:]
    scale = StandardScaler().fit(train)
    model = FastICA(n_components=3, whiten='unit-variance', random_state=params['random_state'],
                    max_iter=1400, tol=.001)
    model.fit(scale.transform(train))
    detection = np.max(np.abs(model.transform(scale.transform(test))), axis=1)
    return scale, model, float(np.quantile(detection, params['quantile'])), len(matrix), len(test)

def calculate(data):
    params = _params(data.get('params'))
    scale, model, cutoff, n_base, n_held = _fit(data['baseline'], params)
    query = model.transform(scale.transform([data['target']['probes']]))[0]
    return {'score': round(float(max(abs(query))), 4), 'cutoff': round(cutoff, 4),
            'components': query.round(4).tolist(), 'baseline': n_base, 'held_out': n_held}

def train(data):
    params = _params(data.get('params'))
    _, _, cutoff, n_base, n_held = _fit(data['baseline'], params)
    return {'cutoff': round(cutoff, 4), 'baseline': n_base, 'held_out': n_held}

def evaluate(data):
    labels = data['labels']
    actual = np.array([x['label'] == '鸟落' for x in labels])
    probes = [x['probes'] for x in labels]
    output = {'n_labels': len(labels), 'baseline': len(data['baseline'])}
    for tag in ('old', 'new'):
        params = _params(data['models'].get(tag))
        scale, model, cutoff, _, _ = _fit(data['baseline'], params)
        flagged = np.max(np.abs(model.transform(scale.transform(probes))), axis=1) > cutoff
        output[f'false_deduct_{tag}'] = int(np.count_nonzero(flagged & ~actual))
        output[f'miss_{tag}'] = int(np.count_nonzero(~flagged & actual))
    return output
