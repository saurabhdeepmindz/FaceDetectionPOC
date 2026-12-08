from tcommon import *

# WF-12 API Keys. The secret is shown once (T-G3 dialog); only a scrambled form is stored.
rows = [[f'<span class="mono">{p}</span>', n, f'{r} / min', status_badge(s), u,
         ('<span class="adm-only"><button class="btn btn-text sm" type="button" data-open="revM" style="color:var(--danger-default)">Revoke</button></span>' if s == 'Active' else '-')] for p, n, r, s, u in KEYS]
lst = (VIEWER_NOTE + head('API Keys', "Let ABC's devices talk to the service. Create a key for each terminal or application.",
       '<button class="btn btn-primary adm-only" type="button" data-open="newM">' + ic('plus') + ' Create key</button>') +
       card('', table(['Key prefix', 'Name', 'Limit', 'State', 'Last used', 'act:Actions'], rows), pad=False))
empty_v = head('API Keys', "Let ABC's devices talk to the service.") + card('', empty('No API keys yet', 'Create the first key to connect a terminal. The full secret is shown once.',
          '<button class="btn btn-primary adm-only" type="button" data-open="newM">Create key</button>'))
main = crumbs('API Keys') + views(**{'main': lst, 'empty-list': empty_v})
new = modal('newM', 'Create an API key', '<form id="fN" novalidate>' + fld('kn', 'Name', '', kind='input', help='For example the terminal or application that will use it.') +
            fld('kr', 'Requests per minute', '120', kind='input', type='number', help='Up to the limit the platform administrator set for your tenant.') + '</form>',
            '<button class="btn btn-neutral" type="button" data-close="newM">Cancel</button><button class="btn btn-primary" type="button" id="newGo">Create key</button>')
secret = modal('secM', 'Copy the secret now', '<div class="alert warning">' + ic('alertC') + '<div><b>Shown once</b>Only a scrambled form is stored. If you lose this secret, revoke the key and create a new one.</div></div>'
               '<div style="display:flex;gap:8px;margin-top:16px"><input class="input mono" readonly value="fdk_live_2c9e71b4a0f845d3b6e1c7a9d2f08e45" aria-label="Secret"><button class="btn btn-outline" type="button" id="copyGo">Copy</button></div>'
               '<p class="muted" id="copied" hidden style="margin:8px 0 0;font-size:var(--fs-2)">Copied to the clipboard.</p>',
               '<button class="btn btn-primary" type="button" data-close="secM">I have saved it</button>')
rev = modal('revM', 'Revoke the key fdk_8f2a?', '<p style="margin:0">Revoking takes effect at once. Pune gate 1 terminal can no longer send checks until you give it a new key.</p>',
            '<button class="btn btn-neutral" type="button" data-close="revM">Cancel</button><button class="btn btn-danger" type="button" id="revGo">Revoke key</button>')
js = VIEWER_JS + r"""
$('newGo').onclick=function(){if(!A.validate($('fN')))return;A.close('newM');A.open('secM')};
$('copyGo').onclick=function(){$('copied').hidden=false;A.toast('success','Copied','Paste the secret into the terminal settings.')};
$('revGo').onclick=function(){A.close('revM');A.toast('success','Key revoked','It stopped working at once.')};
window.onState=function(s,v){var c=$('copied');if(c)c.hidden=(s!=='copy-confirmation');};"""
page('HF-TEN-12-api-keys.html', 'API Keys', 'api-keys', sid('12'), 'wf-12-api-keys.html',
     states(('main', 'API Keys'), ('create-key', 'Create key', 'main', 'newM'), ('secret-shown-once', 'Secret shown once', 'main', 'secM'), ('revoke-confirmation', 'Revoke key', 'main', 'revM'),
            ('empty-list', 'Empty list'), ('copy-confirmation', 'Copy confirmation', 'main', 'secM')), main, new + secret + rev, js,
     desc='API keys: create, copy the secret once, revoke.')
