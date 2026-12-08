from hfkit import *

# WF-08 Platform Administrator Users (HF-PLT-08). Only a Super Administrator manages administrators (P-D7).
# P-D8: the last active Super Administrator cannot be removed or changed to Support. T-D2: five wrong attempts lock an account until an administrator unlocks it.
CSS = '[hidden]{display:none!important}'
ROLE = r"""(function(){var ok=A.user.roles.indexOf('Platform Super Admin')>=0;[].forEach.call(document.querySelectorAll('[data-need]'),function(e){if(!ok)e.hidden=true});[].forEach.call(document.querySelectorAll('[data-only]'),function(e){e.hidden=A.user.roles.indexOf(e.dataset.only)<0});if(!ok)[].forEach.call(document.querySelectorAll('select[data-role]'),function(e){e.disabled=true})})();"""
SUPER, SUPPORT = 'Super Administrator', 'View-only Support'


def role(i, cur):
    return f'<select class="select" data-role="{i}" aria-label="Role">' + ''.join(f'<option{" selected" if o == cur else ""}>{o}</option>' for o in (SUPER, SUPPORT)) + '</select>'


def row(i, name, mail, r, f2, state, act):
    tone = {'Active': 'b-success', 'Locked': 'b-danger', 'Invite pending': 'b-warning'}[state]
    return [f'<b>{name}</b><br><span class="muted">{mail}</span>', role(i, r), f2, badge(state, tone), act]


unlock = '<button class="btn btn-outline sm" type="button" data-need="Platform Super Admin" data-open="unlM">Unlock</button>'
invite = '<button class="btn btn-outline sm" type="button" data-need="Platform Super Admin" data-act="resend">Send again</button>'
USERS = [
    row('anita', 'Anita Rao', 'anita.rao@deepmindz.example', SUPER, 'Registered', 'Active', '<span class="muted">You</span>'),
    row('vikram', 'Vikram Shah', 'vikram.shah@deepmindz.example', SUPPORT, 'Registered', 'Active', '<button class="btn btn-text sm" type="button" data-need="Platform Super Admin" data-remove="vikram">Remove</button>'),
    row('sanjay', 'Sanjay Kulkarni', 'sanjay.k@deepmindz.example', SUPER, 'Registered', 'Locked', unlock),
    row('divya', 'Divya Menon', 'divya.menon@deepmindz.example', SUPPORT, 'Not registered', 'Invite pending', invite)]
heads = ['Name', 'Role', 'Second factor', 'State', 'act:Actions']
bc = crumbs(('Platform Overview', 'HF-PLT-02-platform-overview.html'), 'Platform Administrator Users')
hd = head('Platform Administrator Users', 'Create platform administrators with a role and see whether each has registered the second factor or is locked.', '<button class="btn btn-primary" type="button" data-need="Platform Super Admin" data-open="addM">' + ic('plus') + ' Add platform administrator</button>')
rule = alert('info', 'At least one active Super Administrator must remain (P-D8)', 'The last active Super Administrator cannot be removed or changed to View-only Support. Locked accounts do not count.', 'shield')
blocked = '<div id="blk" hidden style="margin-bottom:16px">' + alert('danger', 'This change is not allowed', 'Anita Rao is the last active Super Administrator. She cannot be removed or changed to View-only Support (P-D8). Make another administrator a Super Administrator first.', 'ban') + '</div>'
support = '<div data-only="Platform Support" hidden>' + alert('info', 'View-only Support', 'You can see this list. Adding, unlocking and changing administrators are not available to your role (P-D7).', 'eye') + '<div style="height:16px"></div></div>'
footnote = '<p class="muted" style="margin-top:12px">' + ic('info', 'sm') + ' Every action is recorded with the user, the time and the action (FR-005).</p>'
table_card = lambda rs: card('', table(heads, rs), pad=False)
pend = alert('warning', 'Invite pending', 'An invitation was sent to <b>divya.menon@deepmindz.example</b> on 3-Dec-2026. The one-time link is valid for 7 days. Sending it again cancels the earlier link (same rule as T-D8).', 'clock') + '<div style="height:16px"></div>'
main = bc + hd + support + rule + '<div style="height:16px"></div>' + blocked + views(**{
    'main': table_card(USERS) + footnote,
    'invite-pending': pend + table_card(USERS) + footnote})

mod = (modal('addM', 'Add platform administrator', '<form id="fA" novalidate style="display:grid;gap:12px">' + fld('an', 'Name', '', kind='input') + fld('ae', 'E-mail', '', kind='input', type='email', help='A one-time invitation (valid 7 days) sets the password and registers the second factor.')
             + fld('ar', 'Role', SUPPORT, kind='select', options=[SUPER, SUPPORT], req=False, help='Super Administrator can change everything; View-only Support reads Overview, Tenant List, Usage Report and Limits and Features (P-D7).') + '</form>',
             '<button class="btn btn-neutral" type="button" data-close="addM">Cancel</button><button class="btn btn-primary" type="button" id="addGo">Send invitation</button>')
       + modal('unlM', 'Unlock account', '<p>Unlock <b>Sanjay Kulkarni</b>? An account locks after five wrong sign-in attempts and stays locked until an administrator unlocks it (T-D2). Unlocking does not change the password or the second factor.</p>',
               '<button class="btn btn-neutral" type="button" data-close="unlM">Cancel</button><button class="btn btn-primary" type="button" id="unlGo">Unlock account</button>'))
js = ROLE + r"""
$('addGo').onclick=function(){if(!A.validate($('fA')))return;A.close('addM');A.toast('success','Invitation sent',$('ae').value+' - valid for 7 days.');A.state('invite-pending')};
$('unlGo').onclick=function(){A.close('unlM');A.toast('success','Account unlocked','Sanjay Kulkarni can sign in again.')};
document.addEventListener('change',function(e){var s=e.target.closest('select[data-role]');if(s&&s.dataset.role==='anita'&&s.value!=='Super Administrator'){s.value='Super Administrator';$('blk').hidden=false}});
document.addEventListener('click',function(e){var r=e.target.closest('[data-remove]');if(r)A.toast('success','Administrator removed','Vikram Shah can no longer sign in.');if(e.target.closest('[data-act=resend]'))A.toast('success','Invitation sent again','The earlier link no longer works.')});
window.onState=function(s,v){$('blk').hidden=true};
"""
page('HF-PLT-08-platform-administrator-users.html', 'Platform Administrator Users', 'platform-adm', sid('08'), 'wf-08-platform-administrator-users.html',
     states(('main', 'Platform Administrator Users'), ('add-user', 'Add platform administrator', 'main', 'addM'), ('unlock-confirmation', 'Unlock a locked account', 'main', 'unlM'), ('invite-pending', 'Invite pending')),
     main, mod, js, css=CSS, desc='Platform administrators with role, second-factor and lock state; add, unlock; last Super Administrator rule (P-D8).')
