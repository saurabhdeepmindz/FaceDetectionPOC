from hfkit import *

# WF-06 Tenant Limits and Features (HF-PLT-06). P-D2: reached by the Limits action of a Tenant List row (?tenant=TEN-004),
# or from the menu with a tenant picker first. P-D7: View-only Support reads the screen and cannot change it.
CSS = '[hidden]{display:none!important}'
ROLE = r"""(function(){var ok=A.user.roles.indexOf('Platform Super Admin')>=0;window.CAN_EDIT=ok;[].forEach.call(document.querySelectorAll('[data-need]'),function(e){if(!ok)e.hidden=true});[].forEach.call(document.querySelectorAll('[data-only]'),function(e){e.hidden=A.user.roles.indexOf(e.dataset.only)<0});if(!ok)[].forEach.call(document.querySelectorAll('[data-edit]'),function(e){e.disabled=true})})();"""

TENANTS = ['TEN-001 · ABC Industries', 'TEN-002 · Northwind Logistics', 'TEN-003 · Sahyadri Textiles', 'TEN-004 · Kaveri Pharma', 'TEN-005 · Orion Steel (suspended)', 'TEN-007 · Lotus Retail', 'TEN-008 · Deccan Auto']


def sw(i, label, on, help=''):
    return (f'<label class="field" style="display:flex;gap:10px;align-items:flex-start;border:1px solid var(--stroke-100);border-radius:var(--radius-md);padding:12px">'
            f'<input type="checkbox" id="{i}" data-edit{" checked" if on else ""} style="margin-top:3px"><span><b>{label}</b><br><span class="muted">{help}</span></span></label>')


def body(rpm='60', allow='300000', dirty=False):
    return ('<form id="fL" novalidate style="display:grid;gap:24px">'
            + card('Limits', '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px">'
                   + fld('rpm', 'Request limit per minute', rpm, kind='input', type='number', help='Per API key. Over the limit the reply is 429 RATE_LIMIT_EXCEEDED (FR-003.2).').replace('<input ', '<input data-edit ')
                   + fld('allow', 'Monthly allowance', allow, kind='input', type='number', help='Checks per month. A check of several photos counts once (P-D6).').replace('<input ', '<input data-edit ') + '</div>')
            + card('Optional capabilities', '<div style="display:grid;gap:12px">' + sw('cInfra', 'Infrared check', False, 'Needs an infrared-capable camera at the gate.') + sw('cLive', 'Standalone live-person check', True, 'Live-person check without a match.') + '</div>')
            + alert('info', '80% warning', 'The tenant administrator is warned at 80% of the monthly allowance.', 'info')
            + '<div style="display:flex;gap:8px" data-need="Platform Super Admin"><button class="btn btn-primary" type="button" id="save">Save and apply</button><button class="btn btn-neutral" type="button" id="cancel">Cancel</button></div></form>')


picker = card('Tenant', fld('tenant', 'Choose the tenant', 'TEN-001 · ABC Industries', req=False, kind='select', options=TENANTS, help='From the menu, choose the tenant first. The Limits action in the Tenant List opens this screen for that tenant (P-D2).'))
support = '<div data-only="Platform Support" hidden>' + alert('info', 'View-only Support', 'You can read limits and features. Changing them is not available to your role (P-D7).', 'eye') + '<div style="height:16px"></div></div>'
bc = crumbs(('Platform Overview', 'HF-PLT-02-platform-overview.html'), ('Tenant List and Status', 'HF-PLT-04-tenant-list-and-status.html'), 'Tenant Limits and Features')
title = '<h1 id="ttl" style="margin:0 0 4px">Tenant Limits and Features · <span id="tname">ABC Industries</span></h1><p class="muted">Set the request limit and the monthly allowance, and switch optional capabilities on or off for one tenant. Changes apply at once.</p><div style="height:16px"></div>'
banner = views(**{
    'main': '<span></span>',
    'saved': alert('success', 'Saved, applied at once', 'The new limits are in force for <b class="tn">ABC Industries</b>. The change is recorded with your name and the time.', 'checkC') + '<div style="height:16px"></div>',
    'unsaved-changes': alert('warning', 'You have unsaved changes', 'Save them to apply, or cancel to keep the current limits. Leaving this page discards them.', 'alert') + '<div style="height:16px"></div>'})
main = bc + title + support + banner + picker + '<div style="height:24px"></div>' + body()

js = ROLE + r"""
var map={};var sel=$('tenant');
function setT(code){for(var i=0;i<sel.options.length;i++){if(sel.options[i].text.indexOf(code)===0){sel.selectedIndex=i}}upd()}
function upd(){var n=sel.value.split(' · ')[1].replace(' (suspended)','');$('tname').textContent=n;[].forEach.call(document.querySelectorAll('.tn'),function(e){e.textContent=n})}
sel.onchange=upd;var q=/[?&]tenant=([^&#]+)/.exec(location.search);if(q)setT(q[1]);else upd();
var fromUser=false;
document.addEventListener('click',function(e){if(e.target.id==='save'){if(!A.validate($('fL')))return;fromUser=true;A.state('saved');fromUser=false;A.toast('success','Saved','Limits applied at once.')}if(e.target.id==='cancel'){$('rpm').value='60';$('allow').value='300000';A.state('main')}});
document.addEventListener('input',function(e){if(e.target.closest('#fL')&&window.CAN_EDIT&&A.current==='main'){fromUser=true;A.state('unsaved-changes');fromUser=false}});
window.onState=function(s,v){if(fromUser)return;if(s==='saved'||s==='unsaved-changes'){$('rpm').value='120';$('allow').value='350000'}else if(s==='main'){$('rpm').value='60';$('allow').value='300000'}};
"""
page('HF-PLT-06-tenant-limits-and-features.html', 'Tenant Limits and Features', 'tenant-limit', sid('06'), 'wf-06-tenant-limits-and-features.html',
     states(('main', 'Tenant Limits and Features'), ('saved', 'Saved, applied at once'), ('unsaved-changes', 'Unsaved changes')), main, '', js, css=CSS,
     desc='Limits and optional capabilities of one tenant, with a tenant picker first when reached from the menu (P-D2); read-only for View-only Support (P-D7).')
