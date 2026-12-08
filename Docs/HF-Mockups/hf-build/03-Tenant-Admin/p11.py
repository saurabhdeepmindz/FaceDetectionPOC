from tcommon import *

# WF-11 Sites and Groups. The model is flat: a site or a group is one entry; a "who is this?" search looks only inside the group named in the request.
rows = [[f'<b>{n}</b>', f'{c}', status_badge(s), '<span class="adm-only"><button class="btn btn-text sm" type="button" data-open="renM">Rename</button>'
         '<button class="btn btn-text sm" type="button" data-open="deaM">Deactivate</button></span>'] for n, c, s in GROUPS]
lst = (VIEWER_NOTE + head('Sites and Groups', 'Organise gates and locations. A search for "who is this?" only looks inside the group named in the request.',
       '<button class="btn btn-primary adm-only" type="button" data-open="addM">' + ic('plus') + ' Add group</button>') +
       card('', table(['Name', 'num:Employees', 'State', 'act:Actions'], rows), pad=False))
empty_v = head('Sites and Groups', 'Organise gates and locations.') + card('', empty('No sites or groups yet', 'Create a group for each site or gate you want to search separately.',
          '<button class="btn btn-primary adm-only" type="button" data-open="addM">Add group</button>'))
main = crumbs('Sites and Groups') + views(**{'main': lst, 'empty-list': empty_v})
add = modal('addM', 'Add a site or group', '<form id="fA" novalidate>' + fld('an', 'Name', '', kind='input', help='The model is flat: a site and a group are the same kind of entry.') + '</form>',
            '<button class="btn btn-neutral" type="button" data-close="addM">Cancel</button><button class="btn btn-primary" type="button" id="addGo">Add group</button>')
ren = modal('renM', 'Rename group', '<form id="fR" novalidate>' + fld('rn', 'New name', 'Pune Plant - Gate 1', kind='input', help='Changes the name only. Employees and records stay.') + '</form>',
            '<button class="btn btn-neutral" type="button" data-close="renM">Cancel</button><button class="btn btn-primary" type="button" id="renGo">Rename</button>')
dea = modal('deaM', 'Deactivate Contractors?', '<p style="margin:0">Checks against this group stop. Its 41 employees are kept, and you can activate the group again.</p>',
            '<button class="btn btn-neutral" type="button" data-close="deaM">Cancel</button><button class="btn btn-primary" type="button" id="deaGo">Deactivate group</button>')
js = VIEWER_JS + r"""
$('addGo').onclick=function(){if(!A.validate($('fA')))return;A.close('addM');A.toast('success','Group added','It is ready for employees.')};
$('renGo').onclick=function(){if(!A.validate($('fR')))return;A.close('renM');A.toast('success','Renamed','The change is recorded in the audit log.')};
$('deaGo').onclick=function(){A.close('deaM');A.toast('success','Group deactivated','Employees are kept.')};"""
page('HF-TEN-11-sites-and-groups.html', 'Sites and Groups', 'sites-and-gr', sid('11'), 'wf-11-sites-and-groups.html',
     states(('main', 'Sites and Groups'), ('add-group', 'Add group', 'main', 'addM'), ('rename-group', 'Rename group', 'main', 'renM'), ('deactivate-confirmation', 'Deactivate group', 'main', 'deaM'),
            ('empty-list', 'Empty list')), main, add + ren + dea, js, desc='Sites and groups: add, rename and deactivate (flat model).')
