from core.records import get, insert, need, update
from domain.weight_windows_model import weight_windows
from domain.blind_labels_model import blind_labels
from domain.model_candidates_service import bump_revision

LABELS = ('真雨', '鸟落')


def note_label(conn, user, data):
    window = get(conn, weight_windows, data.window_code)
    need(data.label in LABELS, '标签须为真雨或鸟落')
    row = insert(conn, blind_labels, code=data.code, window_code=window['code'], label=data.label)
    bump_revision(conn, window['gauge'])
    return row


def correct_label(conn, user, data):
    row = get(conn, blind_labels, data.code, lock=True)
    need(data.label in LABELS, '标签须为真雨或鸟落')
    need(row['label'] != data.label, '标签未变更')
    window = get(conn, weight_windows, row['window_code'])
    bump_revision(conn, window['gauge'])
    return update(conn, blind_labels, data.code, label=data.label)
