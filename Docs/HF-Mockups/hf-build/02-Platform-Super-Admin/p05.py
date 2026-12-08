from hfkit import *

# WF-05 Create Tenant (HF-PLT-05). P-D3: one region, India (Mumbai); an on-premise tenant has no region.
# Review P-G2: tenant-created state (W1 steps 3 and 5, FR-001.2). Invitation validity 7 days follows T-D8.
CSS = '[hidden]{display:none!important}'
ROLE = r"""(function(){var ok=A.user.roles.indexOf('Platform Super Admin')>=0;[].forEach.call(document.querySelectorAll('[data-need]'),function(e){if(!ok)e.hidden=true})})();"""


def inv(html, msg):
    """Mark the first field in html as invalid with a message."""
    return html.replace('<div class="field">', '<div class="field invalid">', 1).replace('<span></span></span>', f'<span>{msg}</span></span>', 1)


def form(k, name='', code='', contact='', email='', admin='', aemail='', errors=(), dup=False):
    f_name = fld('nm' + k, 'Company name', name, kind='input', help='The legal or trading name of the customer.')
    f_code = fld('cd' + k, 'Short code', code, kind='input', help='Letters and digits, up to 8. Used in the tenant identifier (FR-001.1).')
    f_con = fld('ct' + k, 'Primary contact', contact, kind='input')
    f_dep = fld('dp' + k, 'Deployment type', 'Cloud-hosted', kind='select', options=['Cloud-hosted', 'On-premise'])
    f_reg = fld('rg' + k, 'Region', 'India (Mumbai)', kind='select', options=['India (Mumbai)'], help='One region in Phase 1; an on-premise tenant has no region (P-D3).')
    f_rpm = fld('rp' + k, 'Requests per minute per key', '60', kind='input', type='number')
    f_all = fld('al' + k, 'Monthly check allowance', '300000', kind='input', type='number', help='The tenant administrator is warned at 80% (WF-06).')
    f_an = fld('an' + k, 'First administrator, name', admin, kind='input')
    f_ae = fld('ae' + k, 'First administrator, e-mail', aemail, kind='input', type='email', help='A one-time invitation (valid 7 days) sets the password and registers the second factor.')
    if 'name' in errors: f_name = inv(f_name, 'Enter the company name.')
    if 'code' in errors: f_code = inv(f_code, 'Enter a short code.')
    if 'email' in errors: f_ae = inv(f_ae, 'Enter a valid e-mail address.')
    if 'admin' in errors: f_an = inv(f_an, 'Enter the administrator name.')
    if dup: f_code = inv(f_code, 'The short code ABCIND is already used by ABC Industries (TEN-001). Choose another.')
    grid = lambda *x: '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px">' + ''.join(x) + '</div>'
    return (f'<form id="f{k}" novalidate style="display:grid;gap:24px">'
            + card('Company', grid(f_name, f_code, f_con))
            + card('Delivery', grid(f_dep, f_reg), sub='Cloud-hosted tenants choose a region; on-premise tenants have none.')
            + card('Starting limits', grid(f_rpm, f_all), sub='Can be changed later on Tenant Limits and Features.')
            + card('First administrator', grid(f_an, f_ae))
            + f'<div style="display:flex;gap:8px"><button class="btn btn-primary" type="button" data-need="Platform Super Admin" id="go{k}">Create tenant</button><a class="btn btn-neutral" href="HF-PLT-04-tenant-list-and-status.html">Cancel</a></div></form>')


bc = crumbs(('Platform Overview', 'HF-PLT-02-platform-overview.html'), ('Tenant List and Status', 'HF-PLT-04-tenant-list-and-status.html'), 'Create Tenant')
hd = head('Create Tenant', 'Enter the company, choose the delivery type and set the starting limits. The first administrator receives a one-time invitation.')
created = alert('success', 'Tenant created', 'Tenant <span class="mono">TEN-008</span> (Deccan Auto, code DECAUTO) was issued its unique identifier. An invitation was sent to <b>s.kulkarni@deccanauto.example</b>; it is valid for 7 days.', 'checkC') + '<div style="height:16px"></div>' + card(
    'Next steps', timeline([('done', '✓', 'Tenant created', 'TEN-008 · Cloud-hosted · India (Mumbai)'), ('cur', '2', 'Invitation sent', 'The administrator sets a password and registers the second factor'), ('', '3', 'Tenant ready', 'Sites, groups and API keys are set up by the tenant administrator')])
    + '<div style="display:flex;gap:8px;margin-top:16px"><a class="btn btn-primary" href="HF-PLT-06-tenant-limits-and-features.html?tenant=TEN-008">Review limits</a><a class="btn btn-neutral" href="HF-PLT-04-tenant-list-and-status.html">Back to Tenant List</a></div>')
main = bc + hd + views(**{
    'main': form('m'),
    'tenant-created': created,
    'validation-errors': alert('danger', 'Please correct the highlighted fields', 'The tenant was not created.', 'alertC') + '<div style="height:16px"></div>' + form('v', code='', admin='', errors=('name', 'code', 'email', 'admin')),
    'duplicate-short-code': alert('danger', 'Short code already in use', 'Choose a different short code; nothing was created.', 'alertC') + '<div style="height:16px"></div>' + form('d', 'Alpha Industries', 'ABCIND', 'R. Menon', 'Rohini Menon', 'r.menon@alpha.example', dup=True)})

js = ROLE + r"""
function wire(k){var dp=$('dp'+k),rg=$('rg'+k);dp.onchange=function(){var on=dp.value==='On-premise';rg.disabled=on;rg.closest('.field').style.opacity=on?.5:1};
$('go'+k).onclick=function(){if(!A.validate($('f'+k)))return;if($('cd'+k).value.trim().toUpperCase()==='ABCIND'){A.state('duplicate-short-code');return}A.state('tenant-created')}}
['m','v','d'].forEach(wire);
window.onState=function(s,v){};
"""
page('HF-PLT-05-create-tenant.html', 'Create Tenant', 'create-tenan', sid('05'), 'wf-05-create-tenant.html',
     states(('main', 'Create Tenant'), ('tenant-created', 'Tenant created, invitation sent'), ('validation-errors', 'Validation errors'), ('duplicate-short-code', 'Duplicate short code')),
     main, '', js, css=CSS, desc='Create a tenant: company, delivery type and region (P-D3), starting limits, first administrator invitation.')
