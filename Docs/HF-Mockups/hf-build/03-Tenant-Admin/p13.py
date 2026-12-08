from tcommon import *

# WF-13 Match Strictness and Policy. T-D5: one value for the whole tenant; a per-group value only if ABC asks.
def slider(id, label, val, lo, hi, step, help, unit=''):
    return (f'<div class="field"><label for="{id}">{label}</label><div style="display:flex;gap:12px;align-items:center"><input type="range" id="{id}" min="{lo}" max="{hi}" step="{step}" value="{val}" style="flex:1">'
            f'<input class="input mono" id="{id}v" value="{val}" style="width:90px" aria-label="{label} value">{unit}</div><span class="help">{ic("info", "sm")}{help}</span></div>')


body = ('<form id="fP" novalidate>' + VIEWER_NOTE +
        '<div class="field"><label for="sc">Scope</label><select class="select" id="sc"><option>Whole tenant · ABC Industries</option></select>'
        f'<span class="help">{ic("info", "sm")}One value for the whole tenant. A per-group value is added only if ABC asks (T-D5).</span></div>'
        + slider('ms', 'Match strictness', '0.42', '0.30', '0.60', '0.01', 'Higher is stricter. Allowed range 0.30 to 0.60, set by the platform administrator.') +
        '<div class="form-grid">' + fld('pf', 'Minimum face size (pixels)', '120', kind='input', type='number', req=False) + fld('pa', 'Largest head angle (degrees)', '20', kind='input', type='number', req=False) + '</div>'
        + slider('lp', 'Live-person pass mark', '0.85', '0.50', '0.99', '0.01', 'How sure the live-person check must be before a face counts.') +
        '<div class="alert danger" id="oor" hidden>' + ic('alertC') + '<div><b>Value outside the allowed range</b>0.72 is above the highest value allowed for this tenant (0.60). Choose a value from 0.30 to 0.60.</div></div>'
        '<div class="note-box" style="margin:16px 0"><b>Change record</b>Who, when, old and new value are recorded for every change: for example Meera Nair, 05-Dec-2026 10:12, 0.40 to 0.42.</div>'
        '<div id="saved" class="alert success" hidden>' + ic('checkC') + '<div><b>Saved, change recorded</b>Meera Nair changed match strictness from 0.40 to 0.42 on 05-Dec-2026 at 10:12.</div></div>'
        '<div class="adm-only" style="margin-top:16px"><button class="btn btn-primary" type="button" id="pGo">Save changes</button> <button class="btn btn-neutral" type="button" id="pCancel">Cancel</button></div></form>')
main = crumbs('Match Strictness and Policy') + views(main=head('Match Strictness and Policy', 'Tune the checks within the limits the platform administrator set.') + card('', body))
js = VIEWER_JS + r"""
function sync(a,b){$(a).oninput=function(){$(b).value=$(a).value};$(b).oninput=function(){$(a).value=$(b).value}}sync('ms','msv');sync('lp','lpv');
$('pGo').onclick=function(){var v=parseFloat($('msv').value);if(v<0.30||v>0.60){A.state('value-outside-allowed-range');return}A.state('saved');A.toast('success','Saved','The change is recorded.')};
$('pCancel').onclick=function(){A.state('main')};
window.onState=function(s,v){$('saved').hidden=(s!=='saved');$('oor').hidden=(s!=='value-outside-allowed-range');
 if(s==='value-outside-allowed-range'){$('ms').value=0.60;$('msv').value='0.72';$('msv').style.borderColor='var(--danger-default)'}else{$('msv').style.borderColor='';if(s==='main'){$('ms').value=0.42;$('msv').value='0.42'}}};"""
page('HF-TEN-13-match-strictness-and-policy.html', 'Match Strictness and Policy', 'match-strict', sid('13'), 'wf-13-match-strictness-and-policy.html',
     states(('main', 'Match Strictness and Policy'), ('saved', 'Saved, change recorded', 'main'), ('value-outside-allowed-range', 'Value outside allowed range', 'main')), main, '', js,
     desc='Match strictness (one value for the tenant, T-D5), presence limits and live-person pass mark within the allowed range.')
