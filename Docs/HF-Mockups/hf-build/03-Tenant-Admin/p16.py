from tcommon import *

# WF-16 Tenant Users and Roles. T-D8: invitation link valid 7 days, can be resent, each send cancels the earlier link. T-D9: roles Administrator and Viewer. A user sees only their own tenant.
rows = [[f'<b>{n}</b><small>{m}</small>', r, status_badge(s), '<span class="adm-only"><button class="btn btn-text sm" type="button" data-open="reM">Re-register second factor</button></span>'] for n, m, r, s in USERS]
lst = (VIEWER_NOTE + head('Tenant Users and Roles', 'Who can use the console. You see only users of your own tenant.',
       '<button class="btn btn-primary adm-only" type="button" data-open="invM">' + ic('plus') + ' Invite user</button>') + card('', table(['User', 'Role', 'Second factor', 'act:Actions'], rows), pad=False) +
       '<div class="note-box" style="margin-top:16px"><b>Roles</b>Administrator changes settings. Viewer reads Dashboard, Usage, Audit log and Accuracy and speed, and changes nothing; the other menu items are hidden for a Viewer (T-D9).</div>')
pend = USERS + [('Sanjay Pillai', 'sanjay.pillai@abc-industries.example', 'Administrator', 'Pending')]
pending = (head('Tenant Users and Roles', 'One invitation is waiting.') + alert('info', 'Invitation sent to Sanjay Pillai', 'The one-time link is valid for 7 days (until 12-Dec-2026). You can send it again; each new send cancels the earlier link (T-D8).', 'send') +
           '<div style="height:16px"></div>' + card('', table(['User', 'Role', 'Second factor', 'act:Actions'], [[f'<b>{n}</b><small>{m}</small>', r, status_badge(s),
           ('<button class="btn btn-text sm" type="button" id="resend">Send again</button><button class="btn btn-text sm" type="button" style="color:var(--danger-default)" id="cancelInv">Cancel invitation</button>' if s == 'Pending' else '')] for n, m, r, s in pend]), pad=False))
main = crumbs('Tenant Users and Roles') + views(**{'main': lst, 'invite-pending': pending})
inv = modal('invM', 'Invite a colleague', '<form id="fI" novalidate>' + fld('ie', 'E-mail', '', kind='input', type='email', help='The invitation is a one-time link, valid for 7 days (T-D8).') +
            fld('ir', 'Role', 'Viewer', kind='select', options=['Administrator', 'Viewer'], help='A Viewer can read four pages and change nothing (T-D9).') + '</form>',
            '<button class="btn btn-neutral" type="button" data-close="invM">Cancel</button><button class="btn btn-primary" type="button" id="invGo">Send invitation</button>')
rereg = modal('reM', 'Re-register the second factor for Rohan Iyer?', '<p style="margin:0">Rohan Iyer will set up the authenticator app again at the next sign-in. His current authenticator stops working at once. Only an Administrator of the same tenant can approve this (L-D3).</p>',
              '<button class="btn btn-neutral" type="button" data-close="reM">Cancel</button><button class="btn btn-primary" type="button" id="reGo">Approve reset</button>')
js = VIEWER_JS + r"""
$('invGo').onclick=function(){if(!A.validate($('fI')))return;A.close('invM');A.toast('success','Invitation sent','The link is valid for 7 days.');A.state('invite-pending')};
$('reGo').onclick=function(){A.close('reM');A.toast('success','Second factor reset','He sets it up again at the next sign-in.')};
document.addEventListener('click',function(e){if(e.target.id==='resend')A.toast('success','Sent again','The earlier link is cancelled; the new one is valid for 7 days.');if(e.target.id==='cancelInv')A.toast('success','Invitation cancelled','The link no longer works.')});"""
page('HF-TEN-16-tenant-users-and-roles.html', 'Tenant Users and Roles', 'tenant-users', sid('16'), 'wf-16-tenant-users-and-roles.html',
     states(('main', 'Tenant Users and Roles'), ('invite-user', 'Invite user', 'main', 'invM'), ('re-register-second-factor', 'Re-register second factor', 'main', 'reM'), ('invite-pending', 'Invite pending')), main, inv + rereg, js,
     desc='Invite colleagues as Administrator or Viewer; invitation valid 7 days (T-D8); re-register a second factor.')
