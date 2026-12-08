from hfkit import *

# WF-04 Tenant List and Status (HF-PLT-04). Dialogs replace the single "confirm dialogs" state (review P-G2).
# P-D2 Limits action per row; P-D4 suspended tenant's administrators read only; P-D5 usage record kept 12 months; P-D7 buttons hidden for Support.
CSS = '[hidden]{display:none!important}'
ROLE = r"""(function(){var ok=A.user.roles.indexOf('Platform Super Admin')>=0;[].forEach.call(document.querySelectorAll('[data-need]'),function(e){if(!ok)e.hidden=true});[].forEach.call(document.querySelectorAll('[data-only]'),function(e){e.hidden=A.user.roles.indexOf(e.dataset.only)<0})})();"""

TEN = [  # code, name, delivery, status, last activity
    ('TEN-001', 'ABC Industries', 'Cloud-hosted', 'Active', '5-Dec 09:12'),
    ('TEN-002', 'Northwind Logistics', 'Cloud-hosted', 'Active', '5-Dec 08:47'),
    ('TEN-003', 'Sahyadri Textiles', 'On-premise', 'Active', '4-Dec 18:30'),
    ('TEN-004', 'Kaveri Pharma', 'Cloud-hosted', 'Active', '5-Dec 09:05'),
    ('TEN-005', 'Orion Steel', 'Cloud-hosted', 'Suspended', '28-Nov 17:02'),
    ('TEN-006', 'Meridian Foods', 'Cloud-hosted', 'Offboarded', '14-Oct 11:20'),
    ('TEN-007', 'Lotus Retail', 'Cloud-hosted', 'Active', '5-Dec 07:58')]
TONE = {'Active': 'b-success', 'Suspended': 'b-warning', 'Offboarded': 'b-neutral'}


def actions(c, n, st):
    lim = f'<a class="btn btn-outline sm" href="HF-PLT-06-tenant-limits-and-features.html?tenant={c}">Limits</a>'
    if st == 'Offboarded':
        return '<span class="muted">Data deleted</span>'
    a = lim
    if st == 'Active':
        a += f' <button class="btn btn-outline sm" type="button" data-need="Platform Super Admin" data-open="susM" data-t="{c}" data-n="{n}">Suspend</button>'
    if st == 'Suspended':
        a += f' <button class="btn btn-outline sm" type="button" data-need="Platform Super Admin" data-open="reaM" data-t="{c}" data-n="{n}">Reactivate</button>'
    a += f' <button class="btn btn-outline sm" type="button" data-need="Platform Super Admin" data-open="offM" data-t="{c}" data-n="{n}">Offboard</button>'
    return a


def rows(items):
    return [[f'<b>{n}</b>', f'<span class="mono">{c}</span>', d, badge(s, TONE[s]), l, actions(c, n, s)] for c, n, d, s, l in items]


toolbar = ('<div class="toolbar"><div class="search">' + ic('search') + '<input class="input" id="q" placeholder="Search by name or code" aria-label="Search tenants"></div>'
           '<select class="select" id="sf" aria-label="Status"><option>All statuses</option><option>Active</option><option>Suspended</option><option>Offboarded</option></select>'
           '<span class="muted" style="margin-left:auto">Every change asks for a reason and is recorded with who, when and why.</span></div>')
heads = ['Tenant', 'Code', 'Delivery', 'Status', 'Last activity', 'act:Actions']
note = alert('info', 'A suspended tenant (P-D4)', 'Its API calls stop at once. Its administrators can still sign in, see a Suspended banner and read everything; nothing can be changed.', 'info')

main_v = (crumbs(('Platform Overview', 'HF-PLT-02-platform-overview.html'), 'Tenant List and Status') + head('Tenant List and Status', 'See every tenant and change its state.', '<a class="btn btn-primary" data-need="Platform Super Admin" href="HF-PLT-05-create-tenant.html">' + ic('plus') + ' Create tenant</a>')
          + '<div data-only="Platform Support" hidden>' + alert('info', 'View-only Support', 'You can read the list and open Limits. Suspend, reactivate and offboard are not available to your role (P-D7).', 'eye') + '<div style="height:16px"></div></div>'
          + note + '<div style="height:16px"></div>' + card('', toolbar + table(heads, rows(TEN)), pad=False))
empty_v = (crumbs(('Platform Overview', 'HF-PLT-02-platform-overview.html'), 'Tenant List and Status') + head('Tenant List and Status', 'See every tenant and change its state.')
           + card('', toolbar + '<div style="text-align:center;padding:32px 12px">' + ic('search') + '<h2 style="margin:12px 0 4px">No tenants found</h2><p class="muted">No tenant matches the search or the status. Clear the filter to see all tenants.</p><button class="btn btn-outline" type="button">Clear filter</button></div>', pad=False))
views_html = views(**{'main': main_v, 'empty-list': empty_v})

reason = lambda i: fld(i, 'Reason', '', help='Recorded with your name and the time (FR-002.4, item 5).')
mod = (modal('susM', 'Suspend tenant', '<p>Suspending <b id="susN">Kaveri Pharma</b> (<span class="mono" id="susC">TEN-004</span>) stops all its API calls at once. Nothing is deleted; you can reactivate later.</p><form id="fS" novalidate>' + reason('susR') + '</form>',
             '<button class="btn btn-neutral" type="button" data-close="susM">Cancel</button><button class="btn btn-primary" type="button" id="susGo">Suspend tenant</button>')
       + modal('reaM', 'Reactivate tenant', '<p>Reactivating <b id="reaN">Orion Steel</b> (<span class="mono" id="reaC">TEN-005</span>) lets its API calls through again.</p><form id="fR" novalidate>' + reason('reaR') + '</form>',
               '<button class="btn btn-neutral" type="button" data-close="reaM">Cancel</button><button class="btn btn-primary" type="button" id="reaGo">Reactivate tenant</button>')
       + modal('offM', 'Offboard tenant', alert('warning', 'This cannot be undone', 'Face templates and API keys are deleted. The usage record is kept for 12 months after offboarding (P-D5).', 'alert')
               + '<p style="margin-top:12px">Offboarding <b id="offN">Sahyadri Textiles</b> (<span class="mono" id="offC">TEN-003</span>).</p><form id="fO" novalidate>' + reason('offR') + fld('offT', 'Type the tenant code to confirm', '', kind='input', help='Type the code shown above.') + '</form>',
               '<button class="btn btn-neutral" type="button" data-close="offM">Cancel</button><button class="btn btn-primary" type="button" id="offGo" style="background:var(--danger-default);border-color:var(--danger-default)">Offboard tenant</button>'))

js = ROLE + r"""
document.addEventListener('click',function(e){var b=e.target.closest('[data-t]');if(!b)return;var m=b.dataset.open;var p={susM:'sus',reaM:'rea',offM:'off'}[m];if(!p)return;$(p+'N').textContent=b.dataset.n;$(p+'C').textContent=b.dataset.t});
$('susGo').onclick=function(){if(!A.validate($('fS')))return;A.close('susM');A.toast('success','Tenant suspended',$('susN').textContent+' - its API calls have stopped.')};
$('reaGo').onclick=function(){if(!A.validate($('fR')))return;A.close('reaM');A.toast('success','Tenant reactivated',$('reaN').textContent+' - its API calls are allowed again.')};
$('offGo').onclick=function(){if(!A.validate($('fO')))return;if($('offT').value.trim()!==$('offC').textContent){$('offT').closest('.field').classList.add('invalid');$('offT').closest('.field').querySelector('.err span').textContent='The code does not match.';return}A.close('offM');A.toast('success','Tenant offboarded','Templates and keys deleted; usage record kept for 12 months.')};
$('sf').onchange=function(){var v=this.value;[].forEach.call(document.querySelectorAll('[data-view=main] tbody tr'),function(r){r.hidden=v!=='All statuses'&&r.textContent.indexOf(v)<0})};
window.onState=function(s,v){};
"""
page('HF-PLT-04-tenant-list-and-status.html', 'Tenant List and Status', 'tenant-list-', sid('04'), 'wf-04-tenant-list-and-status.html',
     states(('main', 'Tenant List and Status'), ('suspend-dialog', 'Suspend with a reason', 'main', 'susM'), ('reactivate-dialog', 'Reactivate', 'main', 'reaM'),
            ('offboard-confirmation', 'Offboard: confirmation and reason', 'main', 'offM'), ('empty-list', 'Empty list')),
     views_html, mod, js, css=CSS, desc='Tenant list with suspend, reactivate and offboard dialogs; Limits action per row (P-D2); usage record kept 12 months (P-D5).')
