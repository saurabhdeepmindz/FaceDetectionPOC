from tcommon import *

# WF-10 Employee Photo Upload. T-D3: JPEG and PNG, up to 500 photos in one bulk upload. T-D7: ABC supplies about 200 employees' pictures before go-live.
single = card('One employee', '<form id="fS" novalidate><div class="form-grid">' + fld('si', 'Employee ID', 'E-1009', kind='input') + fld('sn', 'Name', '', kind='input') + '</div>' +
              fld('sg', 'Group', 'Pune Plant - Gate 1', kind='select', options=[g[0] for g in GROUPS]) +
              '<div class="dz" style="margin:12px 0">' + ic('upload') + '<b>Drop a photo here or choose a file</b><span>JPEG or PNG · the photo is processed in memory and not kept (FR-012.4)</span></div>'
              '<button class="btn btn-primary" type="button" id="sGo">Enrol employee</button></form>', sub='Quality and live-person check run on the photo')
bulk = card('Many employees', '<div class="dz">' + ic('upload') + '<b>Drop photos and the list here</b><span>JPEG or PNG · up to <b>500 photos</b> in one upload (T-D3) · the list holds employee ID, name and group</span></div>'
            '<p class="muted" style="font-size:var(--fs-2);margin:12px 0 0">Before go-live ABC supplies about 200 employees\' pictures for the first measurement of accuracy (T-D7).</p>'
            '<div style="margin-top:12px"><button class="btn btn-primary" type="button" id="bGo">Start upload</button></div>', sub='Photos plus a list of employee ID, name and group')
tabs = '<div class="tabs" role="tablist"><button type="button" role="tab" aria-selected="true" id="tS">One employee</button><button type="button" role="tab" aria-selected="false" id="tB">Many employees</button></div>'
rep = table(['Employee ID', 'Name', 'Result', 'Reason'], [['<span class="mono">E-1101</span>', 'Nikhil Joshi', badge('Accepted', 'b-success'), '-'], ['<span class="mono">E-1102</span>', 'Pooja Shetty', badge('Accepted', 'b-success'), '-'],
       ['<span class="mono">E-1103</span>', 'Amit Rane', badge('Refused', 'b-danger'), 'FACE_TOO_SMALL - move the camera closer'], ['<span class="mono">E-1104</span>', 'Lata Pillai', badge('Refused', 'b-danger'), 'SPOOF_SUSPECTED - a photo of a photo'],
       ['<span class="mono">E-1105</span>', 'Zubin Irani', badge('Accepted', 'b-success'), '-']])
main_v = head('Employee Photo Upload', 'Add one employee with a photo, or many with photos and a list.') + '<section class="card">' + tabs + '<div class="card-body"><div id="paneS">' + single + '</div><div id="paneB" hidden>' + bulk + '</div></div></section>'
prog = (head('Employee Photo Upload', 'Upload in progress. You can leave this page; the report is kept.') +
        card('Bulk upload · 240 photos', '<div style="height:12px;background:var(--neutral-100);border-radius:6px"><div style="width:62%;height:12px;background:var(--primary-600);border-radius:6px"></div></div>'
             '<p style="margin:8px 0 16px">149 of 240 processed · 141 accepted, 8 refused</p>' + rep, sub='Result report: each employee accepted or refused, with the reason'))
large = (head('Employee Photo Upload', 'Many employees') + alert('warning', 'Too many photos for one upload', '612 photos were chosen. One upload takes up to 500 photos (T-D3). Split the list in two and upload them one after the other.', 'alertC') +
         '<div style="height:16px"></div>' + bulk.replace('id="bGo"', 'id="bGo2"'))
main = crumbs('Employee Photo Upload') + views(**{'main': main_v, 'upload-in-progress': prog, 'large-upload': large})
js = r"""$('sGo').onclick=function(){if(!A.validate($('fS')))return;A.state('upload-in-progress')};$('bGo').onclick=function(){A.state('upload-in-progress')};
function tab(b){$('paneS').hidden=b;$('paneB').hidden=!b;$('tS').setAttribute('aria-selected',!b);$('tB').setAttribute('aria-selected',b)}
$('tS').onclick=function(){tab(false)};$('tB').onclick=function(){tab(true)};
document.addEventListener('click',function(e){var g=e.target.closest('[data-go]');if(g)A.state(g.dataset.go)});"""
page('HF-TEN-10-employee-photo-upload.html', 'Employee Photo Upload', 'employee-pho', sid('10'), 'wf-10-employee-photo-upload.html',
     states(('main', 'Employee Photo Upload'), ('upload-in-progress', 'Upload in progress'), ('large-upload', 'Large upload')), main, '', js,
     desc='Add one employee with a photo or many from photos and a list; JPEG and PNG, up to 500 photos (T-D3).')
