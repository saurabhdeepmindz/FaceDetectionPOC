from hfkit import *

# WF-01 Admin Login (LGN-01). One data-view per state; state ids and labels as in hf-handover.json.
# Decisions shown on screen: L-D1 two steps, L-D2 messages, L-D3 reset chain, L-D4 app only, L-D5 return to the page, T-D2 lock/session, T-D8 invitation 7 days.

PLT = '../02-Platform-Super-Admin/HF-PLT-02-platform-overview.html'
TEN = '../03-Tenant-Admin/HF-TEN-03-tenant-dashboard.html'
BACK_TO = '../03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html'

css = """
.side,.topbar{display:none!important}.app{grid-template-columns:1fr!important}
.content{max-width:none;padding:32px 16px 72px;display:flex;justify-content:center;background:var(--neutral-50);min-height:calc(100vh - 40px)}
.lg{width:100%;max-width:440px;display:grid;gap:16px}
.lg-brand{display:flex;align-items:center;gap:12px;margin-bottom:4px}
.lg-brand .lg-logo{width:44px;height:44px;border-radius:var(--radius-md);background:var(--primary-600);color:#fff;display:grid;place-items:center;font:700 var(--fs-5)/1 var(--font-heading)}
.lg-brand b{display:block;font:600 var(--fs-5)/24px var(--font-heading);color:var(--primary-700)} .lg-brand small{color:var(--text-muted)}
.lg h1{font:600 var(--fs-6)/30px var(--font-heading);margin:0 0 4px} .lg .sub{margin:0 0 8px;color:var(--text-muted);font-size:var(--fs-3)}
.lg .stack{display:grid;gap:14px} .lg .row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;justify-content:space-between}
.lg .btn{justify-content:center} .lg .full{width:100%}
.lg .code{letter-spacing:.4em;font:600 var(--fs-6)/28px var(--font-mono);text-align:center}
.lg .steps{display:flex;gap:8px;font-size:var(--fs-1);color:var(--text-muted)} .lg .steps span{padding:2px 10px;border-radius:99px;background:var(--neutral-100)}
.lg .steps span.on{background:var(--primary-100);color:var(--primary-700);font-weight:600}
.lg .demo{display:grid;gap:8px;grid-template-columns:1fr 1fr} .lg .demo a{display:grid;gap:2px;padding:10px 12px;border:1px solid var(--stroke-200);border-radius:var(--radius-md);background:#fff;text-decoration:none;color:inherit}
.lg .demo a:hover{border-color:var(--primary-400);background:var(--primary-50)} .lg .demo b{font-size:var(--fs-2)} .lg .demo small{color:var(--text-muted);font-size:var(--fs-1)}
.lg .qr{width:132px;height:132px;border:1px solid var(--stroke-200);border-radius:var(--radius-md);background:repeating-conic-gradient(var(--neutral-900) 0 25%,#fff 0 50%) 0 0/22px 22px;margin:0 auto}
.lg .secret{font:600 var(--fs-3)/20px var(--font-mono);background:var(--neutral-100);padding:8px 12px;border-radius:var(--radius-sm);text-align:center}
.lg .foot-note{font-size:var(--fs-1);color:var(--text-muted);text-align:center}
@media (max-width:480px){.lg .demo{grid-template-columns:1fr}}
"""


def shell(inner):
    return ('<div class="lg"><div class="lg-brand"><span class="lg-logo">FD</span><span><b>FaceDetectAPI</b><small>Administration console</small></span></div>'
            + inner + '<p class="foot-note">Illustrative data, no backend. Demo codes: any six digits; 123456 signs in.</p></div>')


def pwd_form(extra=''):
    return (f'<form id="fP" novalidate class="stack">{extra}'
            + fld('un', 'Username', 'meera.nair', kind='input')
            + fld('pw', 'Password', '', kind='input', type='password', help='Two steps (L-D1): password first, then the code from your authenticator app.')
            + '<div class="row"><button class="btn btn-text sm" type="button" id="goForgot">Forgot password?</button></div>'
            + '<button class="btn btn-primary full" type="button" id="goNext">Continue</button></form>')


demo = card('Demo accounts', '<div class="demo">'
            f'<a href="{PLT}?u=10001"><b>Anita Rao</b><small>Platform Super Administrator · 10001</small></a>'
            f'<a href="{PLT}?u=10002"><b>Vikram Shah</b><small>Platform View-only Support · 10002</small></a>'
            f'<a href="{TEN}?u=20001"><b>Meera Nair</b><small>Tenant Administrator · 20001</small></a>'
            f'<a href="{TEN}?u=20002"><b>Rohan Iyer</b><small>Tenant Viewer · 20002</small></a></div>',
            sub='Quick sign-in for the review: opens the landing page of that role.')

main_v = card('', '<div class="steps"><span class="on">1 · Username and password</span><span>2 · Code</span></div><h1>Sign in</h1><p class="sub">Platform and tenant administrators sign in here.</p>' + pwd_form())

code_v = card('', '<div class="steps"><span>1 · Username and password</span><span class="on">2 · Code</span></div><h1>Enter your code</h1>'
              '<p class="sub">Open your authenticator app and enter the six-digit code for FaceDetectAPI. Authenticator app only: no text message and no recovery codes in Phase 1 (L-D4).</p>'
              '<form id="fC" novalidate class="stack"><div id="codeErr" hidden>' + alert('danger', 'That code is not right', 'The code may have changed. Enter the new one. 3 attempts left before the account locks (L-D2, T-D2).', 'alertC') + '</div>'
              + fld('cd', 'Six-digit code', '', kind='input', help='A wrong code has its own message and never reveals whether the password was right (L-D2).')
              + '<button class="btn btn-primary full" type="button" id="goCode">Sign in</button>'
              '<div class="row"><button class="btn btn-text sm" type="button" id="backPw">Back</button><button class="btn btn-text sm" type="button" id="lostApp">I cannot use my app</button></div></form>')

err_v = card('', '<div class="steps"><span class="on">1 · Username and password</span><span>2 · Code</span></div><h1>Sign in</h1>'
             + alert('danger', 'The username or password is not right', 'We do not say which one was wrong. 3 attempts left before the account locks (L-D2, T-D2).', 'alertC')
             + pwd_form())

locked_v = card('', '<h1>Recovery notice</h1>' + alert('warning', 'This account is locked after too many wrong attempts', 'An administrator unlocks it (T-D2, FR-005.3). You are reading this because you opened the link in the recovery notice mailed to the account address; the sign-in form never shows this page.', 'lock')
                + '<p class="sub" style="margin-top:12px">Who unlocks and resets (L-D3): a tenant user is reset by an Administrator of the same tenant; a tenant Administrator by a Platform Super Administrator; a platform user by another Super Administrator.</p>'
                + '<a class="btn btn-outline full" href="#main">Back to sign in</a>')

setpw_v = card('', '<h1>Set your password</h1><p class="sub">You were invited to FaceDetectAPI. The invitation link is valid for 7 days; an administrator can send it again, and a new link cancels the earlier one (T-D8).</p>'
               '<form id="fS" novalidate class="stack">' + fld('np', 'New password', '', kind='input', type='password', help='At least 12 characters with a letter and a digit.')
               + fld('np2', 'Repeat the new password', '', kind='input', type='password')
               + '<button class="btn btn-primary full" type="button" id="goSet">Set password and continue</button></form>')

forgot_v = card('', '<h1>Forgot your password?</h1><p class="sub">A password reset is approved by an administrator (FR-006.4). Enter your username and we ask the right person to approve it.</p>'
                '<form id="fF" novalidate class="stack">' + fld('fu', 'Username', '', kind='input')
                + alert('info', 'Who approves it (L-D3)', 'A tenant user is reset by an Administrator of the same tenant. A tenant Administrator is reset by a Platform Super Administrator. A platform user is reset by another Super Administrator.', 'info')
                + '<button class="btn btn-primary full" type="button" id="goReq">Ask for a reset</button><button class="btn btn-text sm" type="button" id="backMain">Back to sign in</button></form>')

mfa_v = card('', '<h1>Set up your second factor</h1><p class="sub">Use an authenticator app on your phone (L-D4). No text message code and no recovery codes in Phase 1.</p>'
             '<div class="stack"><div class="qr" role="img" aria-label="Sample set-up code"></div><div class="secret">JBSW Y3DP EHPK 3PXP</div>'
             '<form id="fM" novalidate class="stack">' + fld('mc', 'Six-digit code from the app', '', kind='input', help='Enter the first code to finish set-up.')
             + '<button class="btn btn-primary full" type="button" id="goMfa">Confirm and sign in</button></form></div>')

expired_v = card('', '<h1>Your session ended</h1>' + alert('warning', 'You were signed out after 15 minutes of inactivity', 'Sign in again and you return to the page you were on: Audit Log Viewer (L-D5, T-D2).', 'clock')
                 + '<div class="stack" style="margin-top:12px"><a class="btn btn-primary full" id="reSign" href="#main">Sign in again</a></div>')

main = views(**{'main': main_v, 'set-password': setpw_v, 'account-locked': locked_v, 'code-step': code_v, 'sign-in-error': err_v,
                'forgot-password': forgot_v, 'first-time-second-factor-set-up': mfa_v, 'session-expired': expired_v})
main = shell('<div id="lgViews">' + main + '</div>' + demo)

js = r"""
function go(s){A.state(s);}
$('goNext').onclick=function(){var f=$('fP');if(!A.validate(f))return;if($('pw').value==='wrong'){go('sign-in-error');return;}go('code-step');};
$('goForgot').onclick=function(){go('forgot-password');};
$('goCode').onclick=function(){if(!A.validate($('fC')))return;if($('cd').value==='123456'){A.toast('success','Signed in','Opening your workspace.');setTimeout(function(){location.href=(window.RET||'%(ten)s')+'?u=20001';},700);}else{$('codeErr').hidden=false;}};
$('backPw').onclick=function(){go('main');};
$('lostApp').onclick=function(){go('forgot-password');};
$('goSet').onclick=function(){if(!A.validate($('fS')))return;go('first-time-second-factor-set-up');};
$('goReq').onclick=function(){if(!A.validate($('fF')))return;A.toast('success','Reset requested','The approver is told. You get a link once it is approved.');};
$('backMain').onclick=function(){go('main');};
$('goMfa').onclick=function(){if(!A.validate($('fM')))return;A.toast('success','Second factor set','Opening your workspace.');setTimeout(function(){location.href='%(ten)s?u=20001';},700);};
$('reSign').onclick=function(e){e.preventDefault();window.RET='%(back)s';go('main');A.toast('info','Sign in again','After the code you return to the Audit Log Viewer (L-D5).');};
window.onState=function(s,v){var c=document.querySelector('.content');if(c)window.scrollTo(0,0);};
""" % {'ten': TEN, 'back': BACK_TO}

page('HF-LGN-01-admin-login.html', 'Admin Login', 'login', sid('01'), 'wf-01-admin-login.html',
     states(('main', 'Admin Login'), ('set-password', 'Set password from the invitation'), ('account-locked', 'Recovery notice (locked account)'),
            ('code-step', 'Second factor code step'), ('sign-in-error', 'Wrong username, password or code'), ('forgot-password', 'Forgot password'),
            ('first-time-second-factor-set-up', 'First-time second-factor set-up'), ('session-expired', 'Session expired')),
     main, '', js, css=css,
     desc='Sign in in two steps (password, then code), with the lock, reset, invitation, second-factor set-up and session-ended states.')
