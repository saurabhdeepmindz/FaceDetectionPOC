from hfkit import *

# WF-02 Platform Overview (HF-PLT-02). Landing page of the platform administrator. Decision P-D1: three panels.
# One set of sample tenants for the whole PLT set (TEN-001..TEN-007); figures are illustrative month-to-date.
CSS = '[hidden]{display:none!important}.bar{height:8px;border-radius:4px;background:var(--neutral-100);overflow:hidden;min-width:90px}.bar i{display:block;height:100%;background:var(--primary-500)}.bar.hot i{background:var(--warning-default)}.bar.full i{background:var(--danger-default)}'
ROLE = r"""(function(){var ok=A.user.roles.indexOf('Platform Super Admin')>=0;[].forEach.call(document.querySelectorAll('[data-need]'),function(e){if(!ok)e.hidden=true});[].forEach.call(document.querySelectorAll('[data-only]'),function(e){e.hidden=A.user.roles.indexOf(e.dataset.only)<0})})();"""


def bar(pct):
    cls = 'full' if pct >= 95 else ('hot' if pct >= 80 else '')
    return f'<div style="display:flex;align-items:center;gap:8px"><div class="bar {cls}"><i style="width:{pct}%"></i></div><span class="mono">{pct}%</span></div>'


support = '<div data-only="Platform Support" hidden>' + alert('info', 'View-only Support', 'You can read this page. Creating, suspending and offboarding tenants, changing limits and managing administrators are not available to your role (P-D7).', 'eye') + '<div style="height:16px"></div></div>'

tile_row = tiles(
    kpi('Active tenants', '5', 'of 7 tenants', 'building', 'success', 'HF-PLT-04-tenant-list-and-status.html'),
    kpi('Suspended', '1', 'API calls stopped', 'ban', 'warning', 'HF-PLT-04-tenant-list-and-status.html'),
    kpi('Offboarded', '1', 'data deleted', 'layers', '', 'HF-PLT-04-tenant-list-and-status.html'),
    kpi('Checks this month', '539,850', 'all tenants', 'activity', '', 'HF-PLT-07-platform-usage-report.html'))

busiest = table(['Tenant', 'num:Checks', 'Share'], [
    ['ABC Industries <span class="muted">TEN-001</span>', '258,400', bar(48)],
    ['Northwind Logistics <span class="muted">TEN-002</span>', '112,300', bar(21)],
    ['Kaveri Pharma <span class="muted">TEN-004</span>', '96,050', bar(18)]])
near = table(['Tenant', 'num:Used / allowance', 'Used', 'act:'], [
    ['Kaveri Pharma <span class="muted">TEN-004</span>', '96,050 / 100,000', bar(96), '<a class="btn btn-outline sm" href="HF-PLT-06-tenant-limits-and-features.html?tenant=TEN-004">Limits</a>'],
    ['ABC Industries <span class="muted">TEN-001</span>', '258,400 / 300,000', bar(86), '<a class="btn btn-outline sm" href="HF-PLT-06-tenant-limits-and-features.html?tenant=TEN-001">Limits</a>']])

main_view = support + tile_row + '<div style="height:24px"></div>' + split(
    card('Checks this month', busiest, sub='Busiest tenants, all deployments (P-D6: a check of several photos counts once)', right='<a class="btn btn-text sm" href="HF-PLT-07-platform-usage-report.html">Usage report</a>', pad=False),
    card('Close to their allowance', near, sub='Tenants that used 80% or more of the monthly allowance (P-D1)', pad=False))

empty_view = tiles(kpi('Active tenants', '0', '', 'building'), kpi('Suspended', '0', '', 'ban'), kpi('Offboarded', '0', '', 'layers'), kpi('Checks this month', '0', '', 'activity')) + '<div style="height:24px"></div>' + card(
    '', '<div style="text-align:center;padding:32px 12px">' + ic('building') + '<h2 style="margin:12px 0 4px">No tenants yet</h2><p class="muted">Create the first tenant to start. Delivery is cloud-hosted (India, Mumbai) or on-premise.</p>'
    '<a class="btn btn-primary" data-need="Platform Super Admin" href="HF-PLT-05-create-tenant.html">' + ic('plus') + ' Create tenant</a></div>')

main = crumbs('Platform Overview') + head('Platform Overview', 'Status of all tenants, checks this month and tenants close to their allowance. Figures are illustrative.') + views(**{
    'main': main_view, 'no-tenants-yet': empty_view})
page('HF-PLT-02-platform-overview.html', 'Platform Overview', 'platform-ove', sid('02'), 'wf-02-platform-overview.html',
     states(('main', 'Platform Overview'), ('no-tenants-yet', 'No tenants yet')), main, '', ROLE, css=CSS,
     desc='Landing page of the platform administrator: tenants by status, checks this month, tenants close to their allowance (P-D1).')
