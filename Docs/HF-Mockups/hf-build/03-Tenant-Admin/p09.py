from tcommon import *

# WF-09 Employee List. Face templates are never shown. T-D6: deleting face data - earlier check records stay for the retention period, employee ID only, no face data.
rows = []
for eid, nm, grp, st in EMPLOYEES:
    act = ('<button class="btn btn-text sm" type="button" data-open="editM">Edit</button>'
           f'<button class="btn btn-text sm" type="button" data-open="deactM">{"Reactivate" if st == "Deactivated" else "Deactivate"}</button>'
           '<button class="btn btn-text sm" type="button" data-open="delM" style="color:var(--danger-default)">Delete face data</button>')
    rows.append([f'<span class="mono">{eid}</span>', nm, grp, status_badge(st), f'<span class="adm-only">{act}</span>'])
tbl = table(['Employee ID', 'Name', 'Group', 'State', 'act:Actions'], rows)
bar = ('<div class="toolbar"><div class="search">' + ic('search') + '<input class="input" placeholder="Search by ID, name or group" aria-label="Search"></div>'
       '<select class="select" aria-label="Group"><option>All groups</option>' + ''.join(f'<option>{g[0]}</option>' for g in GROUPS) + '</select>'
       '<select class="select" aria-label="State"><option>All states</option><option>Active</option><option>Deactivated</option></select></div>')
lst = (VIEWER_NOTE + head('Employee List', 'Find and manage enrolled employees. Face templates are never shown.',
       '<a class="btn btn-primary adm-only" href="HF-TEN-10-employee-photo-upload.html">' + ic('upload') + ' Add employees</a>') +
       '<section class="card">' + bar + tbl + '<div class="card-foot">8 of 701 employees shown · a deactivated employee is not recognised</div></section>')
empty_v = head('Employee List', 'Find and manage enrolled employees.') + card('', empty('No employees yet', 'Enrol the first employee with a photo, or upload a list for many.',
          '<a class="btn btn-primary adm-only" href="HF-TEN-10-employee-photo-upload.html">Add employees</a>'))
main = crumbs('Employee List') + views(**{'main': lst, 'empty-list': empty_v})
edit = modal('editM', 'Edit employee details', '<form id="fE" novalidate><div class="form-grid">' + fld('en', 'Name', 'Asha Verma', kind='input') + fld('eg', 'Group', 'Pune Plant - Gate 1', kind='select', options=[g[0] for g in GROUPS]) + '</div>' +
             fld('ec', 'Custom details', 'Shift A, badge 4471', req=False, kind='input', help='Free text kept with the employee. The face data cannot be edited here.') + '</form>',
             '<button class="btn btn-neutral" type="button" data-close="editM">Cancel</button><button class="btn btn-primary" type="button" id="editGo">Save</button>')
deact = modal('deactM', 'Deactivate Asha Verma?', '<p style="margin:0">A deactivated employee is not recognised at the gates. Their face data and records are kept, and you can reactivate them at any time.</p>',
              '<button class="btn btn-neutral" type="button" data-close="deactM">Cancel</button><button class="btn btn-primary" type="button" id="deactGo">Deactivate</button>')
dele = modal('delM', 'Delete face data of Asha Verma (E-1001)?', '<div class="alert warning">' + ic('alertC') + '<div><b>This cannot be undone</b>The face data is removed for good (FR-027). '
             'Earlier check records stay for the retention period of 3 months. They show the employee ID only and hold no face data (T-D6).</div></div>'
             '<form id="fD" novalidate style="margin-top:16px">' + fld('dr', 'Reason for the deletion', '', help='Recorded in the audit log with your name and the time.') + '</form>',
             '<button class="btn btn-neutral" type="button" data-close="delM">Cancel</button><button class="btn btn-danger" type="button" id="delGo">Delete face data</button>')
js = VIEWER_JS + r"""
$('editGo').onclick=function(){if(!A.validate($('fE')))return;A.close('editM');A.toast('success','Saved','Employee details updated.')};
$('deactGo').onclick=function(){A.close('deactM');A.toast('success','Deactivated','The change is recorded in the audit log.')};
$('delGo').onclick=function(){if(!A.validate($('fD')))return;A.close('delM');A.toast('success','Face data deleted','A deletion record is written (FR-027.2).')};"""
page('HF-TEN-09-employee-list.html', 'Employee List', 'employee-lis', sid('09'), 'wf-09-employee-list.html',
     states(('main', 'Employee List'), ('edit-employee', 'Edit employee details', 'main', 'editM'), ('deactivate-confirmation', 'Deactivate or reactivate', 'main', 'deactM'),
            ('empty-list', 'Empty list'), ('delete-confirmation', 'Delete confirmation', 'main', 'delM')), main, edit + deact + dele, js,
     desc='Employee list: search, edit, deactivate or reactivate, delete face data (T-D6).')
