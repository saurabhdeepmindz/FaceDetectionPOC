"""Builds the FDAPI FRD master from the content files (first run, document-based) and renders it.
Run:  python build.py          (from FRD/_build)   - rebuilds FRD/FDAPI_FRD.master.json from scratch
"""
import os, sys, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..'))
SKILL = r'D:\Saurabh Verma\NewPresales\Skills\Project-Skills\FRD-Template\frd-from-transcript-v2'
S = os.path.join(SKILL, 'scripts')
sys.path.insert(0, S); sys.path.insert(0, HERE)
from frd_model import Master
import content_a, content_b, content_c
from content_a import R
from queries import QUERIES

P = os.path.join(OUT, 'FDAPI_FRD.master.json')
if os.path.exists(P): os.remove(P)

S1 = 'Wed, 3 Dec 2026, 18:26 IST'      # proposal file saved
S2 = 'Fri, 4 Dec 2026, 15:25 IST'      # clarification session (chat and Response-to-openpoints.docx)

m = Master.new({
    'project': 'FaceDetectAPI (FDAPI)', 'module': 'FDAPI Product - Feature Requirements',
    'module_long': 'Multi-Tenant Face Recognition and Anti-Spoofing Platform - Functional Requirements and Feature List',
    'system': 'FaceDetectAPI (FDAPI) - Full-stack and SDK (REST API) offerings', 'client': 'ABC', 'vendor': 'Deepmindz Innovations Pvt. Ltd.',
    'author': 'Deepmindz presales', 'layman': True, 'date': S2,
    'jargon_terms': ['API', 'APIs', 'endpoint', 'endpoints', 'JSON', 'JPEG', 'gzip', 'base64', 'REST', 'ONNX', 'HNSW', 'embedding', 'cosine', 'tenant', 'tenants',
                     'threshold', 'SDK', 'FAR', 'FRR', 'APCER', 'BPCER', 'PAD', 'MFA', 'SaaS', 'RPM', 'DPDP', 'GDPR', 'NIR', 'OWASP', 'TLS', 'AES', 'SHA', 'RAM',
                     'CPU', 'GPU', 'Redis', 'Docker', 'Kubernetes', 'pgvector', 'p95', 'latency', 'liveness', 'spoof', 'spoofs', 'HPA'],
}, path=P)
m.meta['layout'] = 'modules'
m.meta['offering_matrix'] = True
m.meta['client_short'] = 'ABC'
m.meta['client_queries_section'] = True
m.meta['timezone'] = 'IST'
m.meta['status'] = 'For Review'

# ---------------------------------------------------------------- sessions (document-based: each source document is a session)
m.add_session({'id': '01', 'kind': 'document', 'date': S1, 'meeting_date': S1, 'span': 'FDAPI proposal (architecture, requirements and API details)',
               'source': 'FaceDetectAPI_FDAPI_Proposal.md (sections 1-6; sections 3.1, 7 and 8 - architecture options, cost comparison, sales pitch - not used)',
               'speakers': 'Deepmindz presales (document)'})
m.add_session({'id': '02', 'kind': 'document', 'date': S2, 'meeting_date': S2, 'span': 'Product-owner clarifications (chat and Response-to-openpoints.docx)',
               'source': 'Clarification session with the product owner: two offerings, multi-tenancy, admin console, phases, attendance use case, retention, MFA',
               'speakers': 'Product owner, Deepmindz; Deepmindz presales'})
m.add_session({'id': '06', 'kind': 'document', 'date': 'Fri, 4 Dec 2026, 23:00 IST', 'meeting_date': 'Fri, 4 Dec 2026, 23:00 IST', 'span': 'Dashboard of accuracy and speed parameters',
               'source': 'Product-owner request (chat) after the High-Level Design review: show the FR-043 parameters on a dashboard, with graphs and tables, as in the proof of concept monitor view',
               'speakers': 'Product owner, Deepmindz; Deepmindz presales'})
m.d['history'].append({'version': '0.1', 'date': S2, 'author': 'Deepmindz presales',
                       'summary': 'Initial draft from the FDAPI proposal and the product-owner clarifications: 45 features in 12 modules, with offering, phase and status tags.', 'session': '02'})

m.d['intro'] = {
    'purpose': 'This document lists the functional requirements of FaceDetectAPI (FDAPI), a multi-tenant face recognition and anti-spoofing product that Deepmindz is developing, so that ABC can see which features the product will offer, in which offering and in which phase. Each feature is explained first in plain language, with an example, and then specified in technical terms for the technical teams.',
    'notes': ['Note: ABC is a placeholder customer name. Dates carry the weekday and the time (IST).',
              'Note: FDAPI is offered in two ways. The Full-stack offering is the product with its own screens and its own back end. The SDK offering gives the customer REST APIs to integrate with; the customer builds the screens. In both offerings the administrator console (tenant setup, employee photo upload, keys, usage) is part of the product. Every feature is tagged with its offering, phase and status; see the Offering Matrix in the Functional Landscape section.'],
    'scope': ['In scope, Phase 1: the multi-tenant recognition engine behind REST APIs (enrollment, verification, identification, live-person and presence checks), the administrator consoles for the platform administrator and the tenant administrator, usage metering, audit logs and both delivery modes (cloud-hosted and on-premise).',
              'In scope, Phase 2 (indicative): the web applications of the Full-stack offering (enrollment, check-in terminal, operator dashboard, employee self-service) and reports.',
              'In scope, Phase 3 (indicative): the data protection compliance roadmap (consent, retention policy, deletion certificate, data-access export).',
              'Out of scope: attendance, shifts and late marks (these stay in the customer system), invoicing and payment collection (usage metering only), sub-tenants, single sign-on, the customer\'s own screens in the SDK offering.',
              'First customer: ABC will use the SDK offering for attendance, integrating with its own biometric solution; recognition is in real time.'],
    'source_note': 'Commercial comparison, architecture alternatives and sales material in the source proposal are deliberately not part of this document.',
}

# ---------------------------------------------------------------- definitions
D = [('Tenant', 'One customer company\'s private account on FDAPI. Its employees, face records, logs and keys are kept apart from every other tenant. The tenant model is flat: a tenant has sites and groups but no sub-tenants.'),
     ('Site / Group', 'A place or set of gates inside a tenant (for example HQ Gate 1). Checks are matched only against the employees of the named group.'),
     ('Offering', 'Full-stack (the product with its own screens and back end) or SDK (REST APIs the customer integrates with, the customer building the screens). Core means the feature is in both.'),
     ('Phase', 'When the feature is delivered: Phase 1 (REST APIs and admin consoles), Phase 2 (web applications of the Full-stack offering), Phase 3 (compliance roadmap).'),
     ('Status', 'Available (POC) means it works today in the proof of concept; Planned means it still has to be built; Depends on client hardware means it needs equipment at the customer\'s site.'),
     ('Check', 'One attempt by one person at a terminal. It may consist of several photos (a burst); for planning ABC\'s checks are assumed to have 3 photos.'),
     ('Enrollment', 'Registering an employee\'s face so they can be recognised later; stores a numeric face record, not the photo.'),
     ('Verification (1:1)', 'Comparing a live capture with one named employee ("is this who they say they are?").'),
     ('Identification (1:N)', 'Searching a live capture across all enrolled employees of a group ("who is this?").'),
     ('Face template (embedding)', 'The list of 128 numbers that describes a face for matching; the photo cannot be rebuilt from it.'),
     ('Live-person check (liveness / PAD)', 'The check that a real person is in front of the camera and not a photo, a printed card or a phone screen (presentation attack detection).'),
     ('Spoof', 'An attempt to pass a check with a photo, printout or screen of someone else.'),
     ('Presence Gate (anti-roaming)', 'The set of checks that makes sure the person is close, centred and facing the camera, and ignores people walking past.'),
     ('Dwell trigger', 'The terminal waits until the face has stayed in position for about 0.6 second before sending a check.'),
     ('Match threshold', 'How alike two faces must be to count as the same person; higher is stricter. Shown to users as "match strictness".'),
     ('FAR (False Acceptance Rate)', 'Out of all checks by people who are NOT enrolled (or are someone else), the share wrongly accepted as a match. Lower is better; a wrong person getting in is the most serious error. Targets: see the Accuracy and Speed Parameters table in FR-043.'),
     ('FRR (False Rejection Rate)', 'Out of all checks by genuine, enrolled employees, the share wrongly refused. Lower is better; it is the inconvenience of being turned away.'),
     ('APCER (Attack Presentation Classification Error Rate)', 'Out of all spoof attempts (photo, printout, phone screen), the share wrongly accepted as a live person. Also called the spoof acceptance rate; lower is better.'),
     ('BPCER (Bona fide Presentation Classification Error Rate)', 'Out of all attempts by real, live people, the share wrongly refused by the live-person check. Lower is better.'),
     ('Latency (response time)', 'The time between FDAPI receiving a request and sending the reply, in milliseconds (ms). 1000 ms is one second.'),
     ('p95 (95th percentile)', 'The response time that 95 out of 100 requests beat; it shows the slow-but-normal case, which an average would hide. For example, p95 under 250 ms means 95% of replies take less than 250 ms.'),
     ('Throughput', 'How many checks the service can complete each second (checks per second).'),
     ('API / REST API', 'The way a customer\'s software talks to FDAPI over the web: it sends a request (for example photos) and receives a reply (for example the match result).'),
     ('API key', 'The secret a terminal or application presents with every call; created, listed and revoked by the tenant administrator.'),
     ('MFA', 'Multi-factor authentication: sign-in with username and password plus a second proof such as a code on a phone.'),
     ('Usage metering', 'Counting the checks each tenant uses so that the vendor can invoice; invoicing is outside FDAPI.'),
     ('Cloud-hosted (SaaS) / On-premise', 'SaaS: the vendor runs the service for many tenants in the cloud. On-premise: the product is installed on the customer\'s own server.'),
     ('DPDP Act 2023', 'India\'s Digital Personal Data Protection Act; GDPR is the European equivalent. Compliance features are planned for a later phase.'),
     ('Real time', 'The result is returned while the person is still at the terminal, in the same call.')]
for t, mean in D: m.add_definition(t, mean, '02' if t in ('Tenant', 'Offering', 'Phase', 'Status', 'Check', 'Real time', 'Usage metering', 'MFA') else '01')

# ---------------------------------------------------------------- structure: bands, actors, modules
st = m.structure()
st['bands'] = [
    {'id': 'B1', 'name': 'Platform and tenancy', 'scope': 'Phase 1', 'note': 'How customers are set up and administered: platform and tenant consoles, limits, metering.'},
    {'id': 'B2', 'name': 'Capture and recognition', 'scope': 'Phase 1', 'note': 'Everything that happens when a person stands at a terminal: enrollment, matching, live-person and presence checks.'},
    {'id': 'B3', 'name': 'Operate and comply', 'scope': 'Phase 1 (compliance Phase 3)', 'note': 'Logs, monitoring, reports, privacy and data protection.'},
    {'id': 'B4', 'name': 'Integration and experience', 'scope': 'SDK Phase 1; web applications Phase 2', 'note': 'How customers connect (REST APIs) and, later, the ready-made web applications.'},
    {'id': 'B5', 'name': 'Delivery and quality', 'scope': 'Phase 1', 'note': 'Cloud-hosted and on-premise delivery, and the non-functional requirements.'}]
ACT = [('A1', 'Platform Super Admin', 'User', 'Vendor staff who onboard and manage tenants, set limits and see platform usage.', 'stated', '02'),
       ('A2', 'Tenant Admin', 'User', 'The customer\'s administrator: sites, employees and photos, API keys, strictness, logs and usage.', 'stated', '02'),
       ('A3', 'End User (employee)', 'External party', 'The person being recognised at the terminal; does not sign in. Phase 2 adds a self-service page.', 'stated', '02'),
       ('A4', 'Integrator Developer', 'External party', 'The customer\'s developers who connect terminals or software to the REST APIs (SDK offering).', 'stated', '02'),
       ('A5', 'Device or Client Application', 'System', 'The biometric terminal or customer application that sends photos and receives the result.', 'stated', '02'),
       ('A6', 'Auditor / Data Protection Officer', 'External party', 'Reviews logs and compliance records; relevant to the compliance roadmap (Phase 3).', 'analyst', None)]
for i, n, ty, no, stt, ses in ACT:
    a = m.add_item('actors', {'id': i, 'name': n, 'type': ty, 'notes': no}, session=ses, ts='Chat 4 Dec' if ses else '', status=stt)
    a['login'] = i in ('A1', 'A2')
MODS = [('M001', 'Platform and Tenant Management', 'B1', 'Lets the platform administrator onboard customers, control their status and limits, and see usage.', 'In scope - Phase 1', 'stated'),
        ('M002', 'Tenant Workspace Administration', 'B1', 'Lets each customer\'s administrator manage users, sites, keys, strictness and usage inside the tenant.', 'In scope - Phase 1', 'stated'),
        ('M003', 'Employee Enrollment', 'B2', 'Registers employees\' faces, by API or by photo upload in the console, with a strict quality check.', 'In scope - Phase 1', 'stated'),
        ('M004', 'Recognition', 'B2', 'Verifies or identifies a person in real time and returns the decision in the same call.', 'In scope - Phase 1', 'stated'),
        ('M005', 'Live-Person (Anti-Spoofing) Checks', 'B2', 'Tells a real person from a photo, printout or screen, using a photo burst, one photo or an infrared image.', 'In scope - Phase 1', 'stated'),
        ('M006', 'Presence Gate', 'B2', 'Makes sure the person is close, centred and facing the camera, and ignores passers-by.', 'In scope - Phase 1', 'stated'),
        ('M007', 'Audit, Monitoring and Reporting', 'B3', 'Keeps the logs, summary figures and health information; reports come in Phase 2.', 'In scope - Phase 1 (reports Phase 2)', 'stated'),
        ('M008', 'Privacy and Data Protection', 'B3', 'Deletion on request, memory-only photos, template-only storage and the compliance roadmap.', 'In scope - Phase 1 (compliance Phase 3)', 'stated'),
        ('M009', 'Integration (REST API)', 'B4', 'The REST contract, reference, sandbox keys and the integration with ABC\'s biometric terminal (SDK offering).', 'In scope - Phase 1', 'stated'),
        ('M010', 'End-User Web Applications', 'B4', 'Ready-made web applications of the Full-stack offering; Phase 2, indicative.', 'Phase 2 - indicative', 'analyst'),
        ('M011', 'Deployment and Tenancy Models', 'B5', 'Multi-tenant cloud-hosted delivery, on-premise delivery and per-site configuration.', 'In scope - Phase 1', 'stated'),
        ('M012', 'Non-Functional Requirements', 'B5', 'Capacity, speed and accuracy targets, security and the environments and acceptance approach.', 'In scope - Phase 1', 'stated')]
for i, n, b, pu, sc, stt in MODS:
    m.add_item('modules', {'id': i, 'name': n, 'band': b, 'purpose': pu, 'scope': sc}, session='02' if stt == 'stated' else None, ts='Chat 4 Dec' if stt == 'stated' else '', status=stt)

# ---------------------------------------------------------------- feature sections
FEATURES = content_a.FEATURES + content_b.FEATURES + content_c.FEATURES
SEC = {}
for i, f in enumerate(FEATURES):
    no = 3 + i
    SEC[f['fr']] = no
    ov = [({'kind': 'note', 'text': t} if t.startswith('Note:') else {'text': t}) for t in f['ov']]
    expl, ex = f['lay']
    reqs = []
    for k, r in enumerate(f['reqs'], 1):
        d = dict(r); d['id'] = f"{f['fr']}.{k}"; reqs.append(d)
    sec = {'no': no, 'fr_ids': [f['fr']], 'title': f['title'], 'module': f['mod'], 'tags': f['tags'], 'overview': ov,
           'layman': [{'lead': '', 'explanation': expl, 'example': ex}], 'requirements': reqs, 'tables': [f['table']] if f.get('table') else []}
    m.add_section(sec)

# ---------------------------------------------------------------- screens (admin console) and integrations
SCR = [('S01', 'Tenant List and Status', 'M001', 'Platform administrator sees all tenants and suspends, reactivates or offboards.', ['FR-002']),
       ('S02', 'Create Tenant', 'M001', 'Onboard a new customer.', ['FR-001']),
       ('S03', 'Tenant Limits and Features', 'M001', 'Set request limits, monthly allowance and optional capabilities per tenant.', ['FR-003']),
       ('S04', 'Platform Usage Report', 'M001', 'Usage per tenant and period, with export.', ['FR-004']),
       ('S05', 'Platform Administrator Users', 'M001', 'Platform administrators, roles and sign-in state.', ['FR-005']),
       ('S06', 'Tenant Users and Roles', 'M002', 'Tenant administrators and viewers.', ['FR-006']),
       ('S07', 'Sites and Groups', 'M002', 'Create and manage sites and groups.', ['FR-007']),
       ('S08', 'API Keys', 'M002', 'Create, list and revoke API keys.', ['FR-008']),
       ('S09', 'Match Strictness and Policy', 'M002', 'Match strictness and presence limits.', ['FR-009']),
       ('S10', 'Tenant Usage', 'M002', 'The tenant\'s own usage against its allowance.', ['FR-010']),
       ('S11', 'Employee Photo Upload', 'M003', 'Single and bulk upload of employee photos with a result report.', ['FR-012']),
       ('S12', 'Employee List', 'M003', 'List, search, edit, deactivate employees.', ['FR-013']),
       ('S13', 'Audit Log Viewer', 'M007', 'Search and filter the tenant\'s logs.', ['FR-023']),
       ('S14', 'KPI Dashboard', 'M007', 'Summary figures for the tenant.', ['FR-024']),
       ('S15', 'Accuracy and Speed Dashboard', 'M007', 'FAR, FRR, APCER, BPCER, response time and throughput against their targets, as graphs and tables.', ['FR-024', 'FR-043'])]
for i, n, mod, pu, fr in SCR:
    m.add_item('screens', {'id': i, 'name': n, 'module': mod, 'purpose': pu + ' Wireframe to follow.', 'fr_ids': fr}, status='analyst')
m.add_item('integrations', {'id': 'I01', 'system': "ABC's biometric terminal", 'direction': 'Into FDAPI (photos) and back (result)', 'module': 'M009', 'fr_ids': ['FR-034'],
           'data': 'Sends 3 photos per check (assumed) and, for a 1:1 check, the employee ID; receives the match result, reason code and score.',
           'trigger': 'A person stands at the terminal; the check is made in real time.', 'oi': 'OI-002'}, status='depends')
m.add_item('integrations', {'id': 'I02', 'system': "ABC's attendance system", 'direction': 'Outside FDAPI (terminal passes the result on)', 'module': 'M009', 'fr_ids': ['FR-034'],
           'data': 'Employee ID and entry time; attendance, shifts and late marks stay in ABC\'s system.',
           'trigger': 'The terminal receives a matched result.'}, session='02', ts='Chat 4 Dec: attendance stays in customer system')

# ---------------------------------------------------------------- open issues
OI = [('OI-001', 'High', 'Whether the 300,000 per month counts checks or photos is not settled. The planning basis is 300,000 checks of 3 photos each (900,000 photos). Bears on FR-004, FR-042 and the usage unit (Q-001, Q-014).', 'ABC - to be named'),
      ('OI-002', 'High', "ABC's biometric terminal (make, model, how it calls FDAPI, photos per check, whether it can run the waiting rule) is not known. Bears on FR-017, FR-019, FR-022, FR-034 and the integration I01 (Q-002, Q-008, Q-009).", 'ABC - to be named'),
      ('OI-003', 'Medium', 'The scope, timing and legal review of the data protection compliance work (consent, retention, deletion certificate, data-access export) are not agreed. Bears on FR-030 (Q-015).', 'ABC - to be named'),
      ('OI-004', 'Medium', 'Retention of audit logs for on-premise delivery is not decided (3 months applies to the cloud-hosted service). Bears on FR-023 (Q-003).', 'ABC - to be named'),
      ('OI-005', 'Medium', 'Speed and accuracy figures (FR-042, FR-043) come from the proof of concept and are targets only; they must be validated on ABC\'s own pictures before they are treated as commitments.', 'Deepmindz presales'),
      ('OI-006', 'Medium', 'Workflows are not yet drawn. They are started by API calls received from the customer\'s terminal or application, and will be drawn with swimlanes after the feature list is approved.', 'Deepmindz presales'),
      ('OI-007', 'Medium', 'The Information Architecture of the Platform Admin and Tenant Admin consoles, the System Overview diagrams and the Phase 2 web screens are not yet drawn; wireframes for the admin part follow after the feature list is approved.', 'Deepmindz presales')]
for i, pr, d, ow in OI: m.add_issue({'id': i, 'priority': pr, 'description': d, 'owner': ow, 'session': '02'})

# ---------------------------------------------------------------- queries for ABC
m.add_session  # (no new session)
for q in QUERIES:
    q = dict(q); q['session'] = '02'; q.setdefault('needed_by', 'FRD sign-off')
    m.add_client_query(q)

# ---------------------------------------------------------------- action items
AIS = [('AI-001', 'Share the make and model of the biometric terminal, how it will call FDAPI and how many photos it sends per check', 'ABC - to be named', '', 'Chat 4 Dec'),
       ('AI-002', 'Provide about 200 employee photos taken in real gate conditions (office, corridor, sunlight) to validate the accuracy targets', 'ABC - to be named', '', 'Chat 4 Dec'),
       ('AI-003', 'Prepare the wireframes of the admin console (tenant setup, employee photo upload, keys, usage) after the feature list is approved', 'Deepmindz presales', '', 'Chat 4 Dec'),
       ('AI-004', 'Draw the information architecture of the Platform Admin and Tenant Admin consoles and the API-triggered workflows', 'Deepmindz presales', '', 'Chat 4 Dec')]
for i, task, ow, due, ts in AIS: m.add_action_item({'id': i, 'task': task, 'owner': ow, 'session': '02', 'ts': ts, 'due': due})

# ---------------------------------------------------------------- fixed-template decisions
for f in FEATURES:
    if not f.get('table') or f.get('na'): m.set_empty(SEC[f['fr']], 'screen_fields', 'na', reason=f['na'])
for mod in m.modules_in_order():
    m.set_empty(mod['id'], 'workflows', 'tbc', reason='the flows are started by API calls and are drawn after the feature list is approved', oi='OI-006')
    has_s = [x for x in st['screens'] if x['module'] == mod['id']]
    if not has_s:
        if mod['id'] == 'M010': m.set_empty('M010', 'screens', 'tbc', reason='Phase 2 web screens are not yet designed', oi='OI-007')
        else: m.set_empty(mod['id'], 'screens', 'na', reason='this module is used through API calls and has no screen of its own.')
    if mod['id'] != 'M009':
        m.set_empty(mod['id'], 'integrations', 'na', reason='no integration other than the REST APIs described in M009.')
m.set_empty('document', 'overall_use_case', 'tbc', reason='workflows are drawn after the feature list is approved', oi='OI-006')
m.set_empty('document', 'overall_integration', 'tbc', reason='the terminal and attendance exchanges are drawn after the feature list is approved', oi='OI-006')
m.set_empty('document', 'overall_actor', 'tbc', reason='drawn with the workflows', oi='OI-006')
m.set_empty('document', 'overall_ia', 'tbc', reason='drawn after the information architecture', oi='OI-007')
m.set_empty('document', 'overall_business', 'tbc', reason='drawn after the workflows', oi='OI-006')
for k in ('so_concept', 'so_ecosystem', 'so_statechart'):
    m.set_empty('document', k, 'tbc', reason='System Overview diagrams are drawn after the feature list is approved', oi='OI-007')
for a in ('A1', 'A2'):
    m.set_empty(a, 'ia', 'tbc', reason='the information architecture of this console is drawn after the feature list is approved', oi='OI-007')
m.set_empty('document', 'appendix_a', 'none')
m.set_empty('document', 'appendix_d', 'na', reason='the source is a proposal for a product that is still to be built, not a signed baseline; additions made for the product (tenant management, admin console, bulk upload, metering, sandbox keys, reports) are tagged Planned in the Offering Matrix.')

import stage2
stage2.apply(m, SEC)
import stage3
stage3.apply(m, SEC)
import stage4
stage4.apply(m)
import stage5
stage5.apply(m)
# ---------------------------------------------------------------- dashboards register (skill v2.3)
def _p(name, fr, item, source, target='-'):
    return {'name': name, 'fr': fr, 'screen_item': item, 'source': source, 'target': target}
m.add_item('dashboards', {'id': 'D01', 'title': 'Platform Overview', 'roles': ['A1'], 'screens': ['WF-02'], 'fr_ids': ['FR-002', 'FR-003', 'FR-004'],
    'purpose': 'Tenants by state, checks this month and tenants close to their allowance.',
    'panels': [_p('Tenant status tiles', 'FR-002.1', 'WF-02 item 1', 'live'), _p('Checks this month, busiest tenants', 'FR-004.1', 'WF-02 item 2', 'live'),
               _p('Tenants near their allowance', 'FR-003.4', 'WF-02 item 3', 'live', '80% or more of the allowance')]}, status='analyst', session='06')
m.add_item('dashboards', {'id': 'D02', 'title': 'Tenant Dashboard', 'roles': ['A2'], 'screens': ['WF-03'], 'fr_ids': ['FR-024', 'FR-010'],
    'purpose': 'How the gates are performing: checks, outcome mix, refusals by reason, response time, allowance used.',
    'panels': [_p('Period and gate filter', 'FR-024.7', 'WF-03 item 1', '-'), _p('Checks and spoofs blocked', 'FR-024.1', 'WF-03 item 2', 'live'),
               _p('Response time (p95)', 'FR-024.1', 'WF-03 item 3', 'live', 'under 250 ms (FR-043)'), _p('Refusals by reason', 'FR-024.3', 'WF-03 item 4', 'live'),
               _p('Allowance used', 'FR-010.1', 'WF-03 item 5', 'live', 'monthly allowance'), _p('Outcome mix', 'FR-024.3', 'WF-03 item 6', 'live'),
               _p('Response time over time', 'FR-024.3', 'WF-03 item 7', 'live', 'under 250 ms (FR-043)'), _p('Graph or table, CSV', 'FR-024.5', 'WF-03 item 8', '-')]}, status='analyst', session='06')
m.add_item('dashboards', {'id': 'D03', 'title': 'Accuracy and Speed Dashboard', 'roles': ['A2', 'A6'], 'screens': ['WF-17'], 'fr_ids': ['FR-024', 'FR-043'],
    'purpose': 'The parameters of the FR-043 table (FAR, FRR, APCER, BPCER, response time, p95, throughput, errors) against their targets, with curves and tables.',
    'panels': [_p('Source of the figures', 'FR-024.4', 'WF-17 item 1', 'measured', 'run date and size shown'), _p('Parameters against targets', 'FR-024.6', 'WF-17 item 2', 'measured and live', 'FR-043 table; met, close to the limit, not met'),
               _p('FAR and FRR against the threshold', 'FR-024.4', 'WF-17 item 3', 'measured', 'FAR below 0.01%, FRR below 1.5%'), _p('Spoof-check errors against the live-person score', 'FR-024.4', 'WF-17 item 4', 'measured', 'APCER below 2 to 5%, BPCER below 2%'),
               _p('Speed by step', 'FR-024.3', 'WF-17 item 5', 'live'), _p('Graph or table, CSV', 'FR-024.5', 'WF-17 item 6', '-')]}, status='analyst', session='06')
m.add_item('dashboards', {'id': 'D04', 'title': 'Operator Dashboard (Phase 2)', 'roles': [], 'screens': [], 'fr_ids': ['FR-037'],
    'purpose': 'Live gate activity for a security supervisor; designed with the Phase 2 web applications (OI-008).', 'panels': [_p('Live check-ins and refusals with reasons', 'FR-037', 'Phase 2 design', 'live', 'to be designed in Phase 2'), _p('Gate status', 'FR-037', 'Phase 2 design', 'live', 'to be designed in Phase 2')]}, status='analyst', session='06')
m.bump_version('06', 'Dashboard: FR-024 extended (live graphs and tables from the check log, accuracy panel with FAR, FRR, APCER and BPCER from evaluation runs, target status, CSV export); '
                     'FR-043 parameters shown on the dashboard; Tenant Dashboard WF-03 redrawn with response-time and outcome-mix graphs; new screen S15 and wireframe WF-17 Accuracy and Speed Dashboard; workflow W10 extended; query CQ-07.', date='Fri, 4 Dec 2026, 23:00 IST')
m.bump_version('06', 'New section Dashboards (register of the three dashboards D01 to D03 and the Phase 2 operator dashboard D04, with every panel mapped to its requirement, screen item, source and target).', date='Sat, 5 Dec 2026, 09:00 IST')
m.bump_version('07', 'New query Q-018: whether ABC wants an independent penetration test before go-live (assumed not included in the build price; our own security checks are).', date='Sat, 5 Dec 2026, 22:00 IST')
m.close_action_item('AI-003', session='07', outcome='17 wireframes (WF-01 to WF-17) were built and linked from the Information Architecture pages.')
m.bump_version('08', 'Consolidation and final run: dashboard D04 panels listed; AI-003 closed; status Final with open issues. No contradictions, duplicates or stale references were found.', date='Sun, 6 Dec 2026, 12:00 IST')
m.d['intro'].setdefault('notes', []).append('Status Final with open items: six open issues (OI-001 to OI-005 and OI-008), 18 queries for ABC and two ABC action items (AI-001, AI-002) are still waiting for ABC. None of them blocks the Phase 1 scope as written; the answers can change the suggestions marked in blue.')
m.finalise()
m.save()
print('master written', P, m.index()['next_fr_family'] - 1, 'feature families')
