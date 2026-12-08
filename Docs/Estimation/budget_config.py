# Configuration for build_budgetary.py - customer-facing budgetary workbook for ABC, FaceDetectAPI (FDAPI) Phase 1.
# Values are copied from the recalculated internal estimate; no links. Kick-off is not agreed, so the workbook shows weeks only.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
W_BASE = os.path.join(HERE, 'Deepmindz_Estimation_ABC_FDAPI_Phase1_v2.xlsx')

META = dict(customer='ABC', customer_short='ABC', solution='FaceDetectAPI (FDAPI)', version='v0.2', date='5 December 2026',
            prepared_for='ABC', prepared_by='Deepmindz Innovations Pvt. Ltd.', weeks_only=True,
            basis='ABC requirements document (FRD v0.7), Deepmindz High-Level Design v0.9 and the Deepmindz estimate v2',
            currencies=['INR (₹)', 'AED', 'USD'])

COMPONENTS = [
    dict(key='FDAPI', name='FaceDetectAPI', selection='Mandatory', workbook=W_BASE, part='all', screens=17, features=47,
         go_live='Week 24 from kick-off',
         note='Face recognition and live-person check service with platform and tenant administration, employee enrolment, audit and reporting, privacy controls and the integration interface'),
]
MIN_SELECTION = ['FDAPI']
OPTIONS = []
EXTRA_OPTIONS = [dict(name='End-user web applications (enrolment and verification)', note='Phase 2; estimated on selection')]

SCOPE = [
    ('FaceDetectAPI (mandatory)',
     '- Face verification (1:1) and identification (1:N) with a match decision in real time\n'
     '- Live-person check (multi-photo, single-photo fallback, infrared hook) and presence gate\n'
     '- Platform administration: tenants, limits and feature switches, usage metering, administrator users\n'
     '- Tenant administration: sign-in with a second step, roles, sites and groups, API keys, match strictness and policy, usage\n'
     '- Employee enrolment: single and bulk photo upload, quality check, employee list\n'
     '- Audit log, KPI dashboard, accuracy and speed dashboard, exports\n'
     '- Privacy: deletion on request, images processed in memory only, retention\n'
     '- REST interface with rejection codes, reference guide, sandbox keys and the link to ABC\'s biometric terminal\n'
     '- Cloud delivery (Option A) and on-premise bundle (Option B); security and performance testing',
     'End-user web applications (Phase 2)',
     '- Native mobile apps\n- Migration of legacy data\n- Single sign-on\n- Attendance system changes'),
]
SIZING = [
    'A. What users see',
    ('Screens', ['17 wireframed screens'], 'Each screen in desktop, tablet and phone layouts'),
    ('User roles', ['Platform administrator, tenant administrator, viewer'], 'Who can do what'),
    ('Features (FRD IDs)', ['47'], 'Traced to the requirements document'),
    'B. Back end and integrations',
    ('External systems', ["ABC's biometric terminal; e-mail relay; infrared camera hook"], 'Each with a documented interface'),
    'C. Scale',
    ('Volume', ['Planning figure 300,000 checks a month (to be confirmed)'], 'Performance-tested'),
]
EFFORT_NOTES = ['Design work already prepared (requirements, wireframes, high-level design) is shown on the Requirements baseline sheet.']
MILESTONE_GROUPS = [('FaceDetectAPI', ['FDAPI'])]
MILESTONES = {'auto': [W_BASE]}
COMMERCIAL_NOTES = ['The price is invoiced against the milestones above. Hypercare (2 weeks) is included.']
TIMELINE_SUB = 'Weeks counted from kick-off (week 1). Calendar dates follow once the kick-off date is agreed.'
TIMELINE = [{'name': 'FaceDetectAPI', 'auto': W_BASE}]
TIMELINE_NOTES = ['Single public holidays of the development team (India) are absorbed in the plan.']
TEAM_SHEETS = [
    dict(name='Team Loading', title='Team Loading — FaceDetectAPI', sub='Planned Deepmindz team per week (FTE).',
         workbook=W_BASE, weeks=26, effort_keys=['FDAPI']),
]
NOT_INCLUDED = [('Cloud hosting', 'Compute, database, storage and network for all environments (Option A)', 'All'),
                ('On-premise hardware', 'Servers, and optional GPUs, at ABC (Option B)', 'All'),
                ('E-mail relay and certificates', 'Provided by ABC or charged by the provider', 'All'),
                ('Taxes', 'GST / VAT, charged extra', 'All')]
NOT_INCLUDED_NOTE = 'On request, Deepmindz can provide an indicative monthly running-cost range.'
CLIENT_PROVIDES = [('Decisions', 'Answers to the open questions', 'Before Sprint 0 ends'),
                   ('Test data', 'Employee photos and a test terminal for acceptance testing', 'Sprint 3'),
                   ('Environments', 'Cloud account or servers, and access for Deepmindz', 'Kick-off'),
                   ('People', 'Single point of contact, UAT users, timely sign-offs', 'Throughout')]
ASSUMPTIONS = ['Scope as described in the requirements document v0.7; wireframes are a reference for layout.',
               'Phase 1 only; end-user web applications are Phase 2.',
               'Planning volume of 300,000 checks a month.',
               'Until an open question is answered, the assumption shown against it applies.']
TERMS = [('Nature of the estimate', 'Budgetary and indicative; the fixed price is confirmed in the Statement of Work.'), ('Accuracy range', None),
         ('Validity', '[ 30 ] days from the date of this document.'), ('Taxes', 'Extra as applicable.'),
         ('Changes', 'Handled through a change request with an impact on price and dates.')]
ACCURACY = 0.15
DELIVERY = [('Sprint 0 (2 weeks)', 'Consolidation and sign-off of requirements and design; mock-ups; build preparation'),
            ('Sprints (2 weeks, 8 sprints)', 'Working software and a demo every sprint'),
            ('UAT and go-live', 'Incremental UATs, security and performance testing, final UAT, go-live and 2 weeks of hypercare')]
QUERIES = dict(path=os.path.join(HERE, 'FDAPI_Queries_for_budgetary.xlsx'), sheet='Open questions', status='open',
               label='FDAPI_Queries_for_ABC.xlsx · 17 questions', default_group='FaceDetectAPI', group_order=['FaceDetectAPI'],
               who=['ABC business', 'ABC technical team'])
SUMMARY_CONDITIONS = ['Budgetary estimate; the fixed price is confirmed in the Statement of Work after the open questions are answered.',
                      'Hosting, hardware and taxes are not included (sheet "Not included").']
LAST_GO_LIVE = 'Week 24 from kick-off'
RD_PHASE_NAME = 'Sprint 0 and build preparation'
EFFORT_RD_TEXT = 'Sprint 0 consolidates the requirements and design already prepared and prepares the build (low-level design, test strategy and cases, sprint plan).'
