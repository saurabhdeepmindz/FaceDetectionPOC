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

# Phase A review of IA 02 (Tenant Admin), 5 Dec 2026: states the drawn items already imply (a dialog, a form or a message
# named in the item table) but that were not listed as states. Each is named, not drawn; the HF build draws it.
REVIEW_T = {
    'WF-01': [('set-password', 'Set password from the invitation', 'W3 step 2 (FR-006.1): the first sign-in of an invited administrator'),
              ('account-locked', 'Account locked', 'Item 3, FR-005.3'),
              ('code-step', 'Second factor code step', 'W13 steps 2 and 3 (LGN review)'),
              ('sign-in-error', 'Wrong username, password or code', 'W13, FR-005.3 (LGN review)')],
    'WF-09': [('edit-employee', 'Edit employee details', 'Item 3'), ('deactivate-confirmation', 'Deactivate or reactivate', 'Item 4, FR-013.3')],
    'WF-11': [('add-group', 'Add group', 'Item 2'), ('rename-group', 'Rename group', 'Item 3'), ('deactivate-confirmation', 'Deactivate group', 'Item 4')],
    'WF-12': [('create-key', 'Create key', 'Item 2'), ('secret-shown-once', 'Secret shown once', 'Item 3, typed Dialog'), ('revoke-confirmation', 'Revoke key', 'Item 4')],
    'WF-13': [('saved', 'Saved, change recorded', 'W11 step 4, item 5')],
    'WF-16': [('invite-user', 'Invite user', 'Item 2'), ('re-register-second-factor', 'Re-register second factor', 'Item 3, FR-006.4')],
}
for _k, _v in REVIEW_T.items():
    EXTRA.setdefault(_k, []).extend((sid, label, 'Review T-G2: ' + note) for sid, label, note in _v)

# Phase A review of IA 01 (Platform Super Admin), 5 Dec 2026: same rule as above. 'REPLACED' names a state of the wireframe
# notes that is split into the states it stands for.
REVIEW_P = {
    'WF-04': [('suspend-dialog', 'Suspend with a reason', 'Items 3 and 5, FR-002.2'), ('reactivate-dialog', 'Reactivate', 'Item 3, FR-002.2'),
              ('offboard-confirmation', 'Offboard: confirmation and reason', 'Items 4 and 5, FR-002.3')],
    'WF-05': [('tenant-created', 'Tenant created, invitation sent', 'W1 steps 3 and 5, FR-001.2')],
    'WF-06': [('saved', 'Saved, applied at once', 'W14 step 5, FR-003.1')],
    'WF-08': [('add-user', 'Add platform administrator', 'Item 4, FR-005.2'), ('unlock-confirmation', 'Unlock a locked account', 'Item 3, FR-005.3')],
}
REPLACED = {'WF-04': {'confirm-dialogs'}}
for _k, _v in REVIEW_P.items():
    EXTRA.setdefault(_k, []).extend((sid, label, 'Review P-G2: ' + note) for sid, label, note in _v)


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
            if sid in REPLACED.get(w['id'], ()) or sid in [s['id'] for s in states]:
                continue
            states.append({'id': sid, 'label': name, 'drawn': False, 'note': 'Named in the wireframe notes; not drawn yet. Taken up in the per-IA review before the high-fidelity build.'})
        m.set_states(w['id'], states)
