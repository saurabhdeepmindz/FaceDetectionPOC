"""Stage 5 (skill v2.4 hand-over): states per screen, IA codes and ids for the high-fidelity step.
Only what the wireframes already say is recorded: the drawn state of each screen, and the states named in its
'What is deliberately missing' notes as undrawn states (drawn False). Nothing is invented."""
import re
import wf_content as W

IA_CODES = {'V05': 'PLT', 'V06': 'TEN'}   # Platform Super Admin, Tenant Admin
EXTRA = {   # states the wireframe text already promises, not part of its 'missing' list
    'WF-03': [('table-view', 'Graph switched to table', 'Graph / Table switch of every panel (FR-024.5)')],
    'WF-17': [('table-view', 'Graph switched to table', 'Graph / Table switch of every panel (FR-024.5)')],
}


def slug(t):
    s = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
    return s if re.match(r'[a-z]', s) else 's-' + s


def apply(m):
    for vid, code in IA_CODES.items():
        m.item('visuals', vid)['hf_code'] = code
    for w in W.WFS:
        states = [{'id': 'main', 'label': w['title']}]
        for sid, label, note in EXTRA.get(w['id'], []):
            states.append({'id': sid, 'label': label, 'drawn': False, 'note': note})
        for name in (w['missing'] or {}).get('states', []):
            sid = slug(name)
            if sid in [s['id'] for s in states]:
                continue
            states.append({'id': sid, 'label': name, 'drawn': False, 'note': 'Named in the wireframe notes; not drawn yet. Taken up in the per-IA review before the high-fidelity build.'})
        m.set_states(w['id'], states)
