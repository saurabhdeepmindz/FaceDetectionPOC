# Project data for build_estimate.py - FaceDetectAPI (FDAPI) for ABC, Phase 1.
# Sources: SRC1 = FDAPI FRD v0.7 · SRC2 = Deepmindz HLD v0.9 (and annexes A-G) · SRC3 = FRD wireframes WF-01..WF-17 (IA v05, v06)
# Intake: defaults agreed 5 Dec 2026; module complexity approved 5 Dec 2026.
import datetime

PROJECT = dict(customer='ABC', project='FaceDetectAPI', phase='Phase 1', version='v2', date='5 Dec 2026',
               short='ABC - FaceDetectAPI (FDAPI), multi-tenant face recognition API with admin console, cloud-hosted (Option A) or on-premise (Option B)')
KEY = ('Key: SRC1 = FDAPI FRD v0.7 · SRC2 = Deepmindz HLD v0.9 (with annexes A-G) · SRC3 = wireframes WF-01 to WF-17 · '
       'A## = assumption in 16 · Q## = query in 17 (copied from FDAPI_Queries_for_ABC.xlsx).')
README_NOTES = ['v2 (5 Dec 2026): customer queries now 18 (Q-018 independent penetration test added); security scope recorded: Deepmindz OWASP-based tests included, independent penetration test and certification not included (assumption A11, out of scope); sources updated to FRD v0.7 and HLD v0.9. Effort unchanged.',
                'v1 (5 Dec 2026): built from Toolkit Template v5 for ABC FaceDetectAPI Phase 1 from SRC1-SRC3. Rates unchanged. '
                'Module complexity approved by the user on 5 Dec 2026. M010 (end-user web applications) is Phase 2 and not estimated.',
                'Methodology: PM 10 %, QA Lead 2 %, Architect 2 %; fixed-bid buffer 10 % under its own heading; Testing / UAT / Go-live 25 / 10 / 5 % of FE + BE. '
                'Kick-off date is a placeholder until ABC agrees it.']

KICKOFF = datetime.datetime(2027, 1, 11)
KICKOFF_NOTE = 'PLACEHOLDER - kick-off Monday 11 Jan 2027, to be agreed with ABC'
TIMELINE = {136: 2, 137: 2, 138: 8, 139: 1, 140: 2, 141: 2, 142: 1, 143: 2, 144: 1, 145: 2, 146: 0}
TIMELINE_NOTES = {136: 'Sprint 0: consolidation and sign-off of FRD, HLD, IA, workflows, wireframes; mock-ups; LLD and test cases then run one sprint ahead',
                  138: '8 sprints: 17 screens plus the recognition, live-person, presence-gate, integration and privacy back end'}
UAT_EVERY = 2
HOLIDAY = dict(weeks=0, after_sprint=1, note='No multi-day break of the development team (India); single public holidays are absorbed.')

BASELINE = {
    'RB-01': dict(status='Done, awaiting sign-off', evidence='SRC1 FDAPI FRD v0.7', notes='Consolidation and sign-off only'),
    'RB-06': dict(status='Done, awaiting sign-off', evidence='SRC1 IA v05 (platform) and v06 (tenant)', notes='Two information architectures'),
    'RB-07': dict(status='Done, awaiting sign-off', evidence='SRC1 FRD workflows (20)', notes=''),
    'RB-08': dict(status='Done, awaiting sign-off', evidence='SRC3 wireframes WF-01 to WF-17', notes='17 wireframes drawn'),
    'RB-12': dict(status='Done, awaiting sign-off', evidence='SRC2 HLD v0.9', notes='20 sections, 19 diagrams'),
    'RB-13': dict(status='Partly done', evidence='SRC2 HLD v0.9 section 15 and Annex C data model', notes='Table level; ERD to finish'),
    'RB-14': dict(status='Partly done', evidence='SRC1 NFR modules M012; SRC2 Annex E and F', notes='Targets stated; validation plan outlined'),
    'RB-15': dict(status='Done, awaiting sign-off', evidence='SRC1 screens S01-S15', notes='15 screens, 17 wireframes'),
}
BASELINE_PARAMS = dict(awaiting=0.2, statecharts=2, roles=2, workflows=20, sprint0=True)

# (name, web screens, FE, BE, AI, Integ, addl BE units, UX, notes). Back-end work of modules without screens is carried as units (one unit = one screen-equivalent of BE).
BUSINESS = [
    ('B1 M001 Platform and Tenant Management', 7, 'Low', 'Medium', 'None', 'None', 3, 'Low', 'SRC3 WF-01,02,04-08: login, overview, tenant list, create, limits, usage report, platform admins. +3 units: tenant lifecycle, limits and switches, metering (OI-001). A03'),
    ('B2 M002 Tenant Workspace Administration', 5, 'Medium', 'Medium', 'None', 'None', 3, 'Low', 'SRC3 WF-11,12,13,15,16: sites and groups, API keys, policy, usage, tenant users and roles. +3 units: MFA and lockout, key issue/revoke, policy values. A04'),
    ('B3 M003 Employee Enrollment', 2, 'Medium', 'Medium', 'None', 'Low', 2, 'Medium', 'SRC3 WF-09,10: employee list, photo upload (single and bulk). +2 units: bulk job on the worker (queue), quality gate. Reuse of proof of concept. A05'),
    ('B4 M004 Recognition', 0, 'None', 'High', 'None', 'Low', 4, 'None', 'SRC1 M004: 1:1 verify, 1:N identify, decision and response, threshold calibration. +4 units. Reuse of proof of concept. A06'),
    ('B5 M005 Live-Person Checks', 0, 'None', 'High', 'None', 'Medium', 4, 'None', 'SRC1 M005: multi-photo ensemble, single-photo fallback, infrared hook, standalone check. +4 units. A07'),
    ('B6 M006 Presence Gate', 0, 'None', 'Medium', 'None', 'None', 2, 'None', 'SRC1 M006: pose and ratio gate, dwell trigger. +2 units. Reuse of proof of concept'),
    ('B7 M007 Audit, Monitoring and Reporting', 3, 'Medium', 'Medium', 'None', 'None', 2, 'Medium', 'SRC3 WF-03,14,17: tenant dashboard, audit log viewer, accuracy and speed dashboard. +2 units: export, usage roll-up on the scheduler. A08'),
    ('B8 M008 Privacy and Data Protection', 0, 'Low', 'Medium', 'None', 'None', 2, 'Low', 'SRC1 M008: delete on request, memory-only images, retention job on the scheduler; DPDP roadmap. +2 units'),
    ('B9 M009 Integration (REST API)', 0, 'None', 'Medium', 'None', 'High', 4, 'None', 'SRC1 M009, SRC2 Annex D: unified contract and rejection codes, API reference, sandbox keys, terminal link (OI-002). +4 units. A09'),
    ('B10 M011 Deployment and Tenancy Models', 0, 'None', 'Medium', 'None', 'None', 2, 'None', 'SRC1 M011: row-level security, on-premise bundle with signed updates. +2 units; infrastructure is in 06'),
    ('B11 M012 Non-Functional Requirements', 0, 'None', 'Low', 'None', 'None', 1, 'None', 'SRC1 M012: test and validation of targets (SRC2 Annex E). +1 unit'),
]
PLATFORM = [
    ('P1 Move and harden the proof of concept', 0, 'None', 'Medium', 'None', 'None', 4, 'None', 'SRC2 section 17: libraries in four layers, migrations, tests, remove start-up table creation. +4 units'),
    ('P2 Sign-in, roles and MFA', 0, 'None', 'Medium', 'None', 'None', 2, 'None', 'SRC2 section 12: accounts, sessions, lockout, TOTP. +2 units'),
    ('P3 Audit and notifications', 0, 'None', 'Low', 'None', 'None', 2, 'None', 'Audit tables, outbox, e-mail. +2 units'),
    ('P4 Deployment', 0, 'None', 'Medium', 'None', 'None', 1, 'None', 'Containers, Terraform, on-premise bundle (infrastructure hours are in 06). +1 unit'),
]
ENDPOINTS = [('B9', "ABC's biometric terminal (photos in, result back)", 'REST API', 'High', 'A09'),
             ('B5', 'Infrared camera hook', 'Device SDK', 'Medium', 'A07'),
             ('P3', 'E-mail delivery (SMTP relay)', 'SMTP', 'Low', 'A10')]
SCREENS = [  # (module, screen, source, assumption, sprint)
    ('B1', 'Admin Login', 'SRC3 WF-01', 'A03', 1), ('B1', 'Platform Overview', 'SRC3 WF-02', 'A03', 3), ('B1', 'Tenant List and Status', 'SRC3 WF-04', 'A03', 2),
    ('B1', 'Create Tenant', 'SRC3 WF-05', 'A03', 2), ('B1', 'Tenant Limits and Features', 'SRC3 WF-06', 'A03', 3),
    ('B1', 'Platform Usage Report', 'SRC3 WF-07', 'A03', 3), ('B1', 'Platform Administrator Users', 'SRC3 WF-08', 'A03', 3),
    ('B2', 'Tenant Users and Roles', 'SRC3 WF-16', 'A04', 4), ('B2', 'Sites and Groups', 'SRC3 WF-11', 'A04', 4), ('B2', 'API Keys', 'SRC3 WF-12', 'A04', 4),
    ('B2', 'Match Strictness and Policy', 'SRC3 WF-13', 'A04', 5), ('B2', 'Tenant Usage', 'SRC3 WF-15', 'A04', 5),
    ('B3', 'Employee List', 'SRC3 WF-09', 'A05', 5), ('B3', 'Employee Photo Upload', 'SRC3 WF-10', 'A05', 5),
    ('B7', 'Tenant Dashboard', 'SRC3 WF-03', 'A08', 6), ('B7', 'Audit Log Viewer', 'SRC3 WF-14', 'A08', 6), ('B7', 'Accuracy and Speed Dashboard', 'SRC3 WF-17', 'A08', 6),
]
SPRINTS = {1: ('Foundation and sign-in', 'Libraries in four layers, migrations, accounts, sessions, MFA, row-level security'),
           2: ('Tenants', 'Tenant lifecycle, limits, metering base, audit tables'),
           3: ('Recognition core', 'Matching engine, 1:1 and 1:N, decision and response, calibration'),
           4: ('Tenant administration and live-person checks', 'Sites, groups, keys, policy; live-person ensemble and fallback'),
           5: ('Enrolment and presence gate', 'Photo upload, bulk job on the worker, quality gate, presence gate, usage roll-up'),
           6: ('Dashboards and audit', 'Audit export, KPI and accuracy dashboards, scheduler jobs, notifications'),
           7: ('Integration and privacy', 'REST contract, rejection codes, sandbox, terminal link, infrared hook, delete on request, retention'),
           8: ('Hardening and on-premise bundle', 'Signed updates, bundle, validation of targets, defect closure')}
MILESTONES = [
    ('M0', 'Project kick-off / advance', 'Signed agreement; kick-off', 0.15, 'Kick-off'),
    ('M1', 'Sprint 0 sign-off', 'FRD, HLD, IA, workflows, wireframes, high-fidelity mock-ups, LLD plan - signed off', 0.10, 'RA'),
    ('M2', 'Release 1 - Sprints 1-2 + UAT 1', 'Sign-in, tenants, platform admin - in UAT', 0.10, 'UAT 1'),
    ('M3', 'Release 2 - Sprints 3-4 + UAT 2', 'Recognition core, live-person checks, tenant administration - in UAT', 0.15, 'UAT 2'),
    ('M4', 'Release 3 - Sprints 5-6 + UAT 3', 'Enrolment, presence gate, dashboards, audit - in UAT', 0.15, 'UAT 3'),
    ('M5', 'Release 4 - Sprints 7-8 + UAT 4', 'Integration, privacy, on-premise bundle - in UAT', 0.10, 'UAT 4'),
    ('M6', 'Security and performance testing', 'Security and performance reports accepted', 0.10, 'Performance'),
    ('M7', 'Final UAT sign-off', 'End-to-end UAT completed', 0.10, 'Final UAT'),
    ('M8', 'Go-Live', 'Production go-live; source code and runbooks handed over', 0.05, 'Go-Live'),
]
ASSUMPTIONS = [
    ('A01', 'Technology', 'Python 3.12, FastAPI, ONNX Runtime (CPU, optional GPU), PostgreSQL 16 with pgvector, Redis, Next.js admin console', '-', None),
    ('A02', 'Hosting', 'AWS (Option A) and on-premise bundle (Option B); one code base', 'Hosting choice changes DevOps rows', None),
    ('A03', 'Platform admin', 'Seven platform screens as wireframed; metering unit is the request count', 'A different unit changes B1', 'Q-014'),
    ('A04', 'Tenant admin', 'Five tenant screens; TOTP-based MFA; viewer role read-only', 'SSO adds an endpoint', None),
    ('A05', 'Enrolment', 'Single and bulk upload through the console and the API; bulk through the worker', 'Other capture channels are change requests', 'Q-010'),
    ('A06', 'Recognition', 'Proof-of-concept models are reused; thresholds are calibrated in Phase 1 on ABC test data', 'Model change adds effort', None),
    ('A07', 'Live-person', 'Multi-photo ensemble with single-photo fallback; infrared is a hook only', 'Hardware integration is a change request', None),
    ('A08', 'Dashboards', 'Three dashboards with standard charts and tables; export as files', 'More dashboards add effort', None),
    ('A09', 'Integration', "One integration, ABC's terminal, over the REST contract; depends on OI-002", 'Terminal specifics can raise B9', 'Q-002'),
    ('A10', 'Notifications', 'E-mail only through a customer SMTP relay', 'SMS is a change request', None),
    ('A11', 'Security', 'The build includes the secure-coding controls and Deepmindz OWASP-based security testing; an independent penetration test and certification are not included', 'A penetration test is priced separately if ABC wants one', 'Q-018'),
]
OUT_OF_SCOPE = [('M010 End-user web applications', 'Phase 2; not estimated', 'Phase 2'),
                ('Native mobile apps', 'Console is responsive web', 'CR'),
                ('Legacy data migration', 'Employees enrol through the console or API', 'CR'),
                ('Independent penetration test and certification', 'Not in the build price; priced separately on request (Q-018)', 'CR')]
AI_IDEAS = [('Model drift monitoring', 'Watch accuracy over time per site', 'B7', 'Early warning', 'Medium')]
DEVOPS = [
    ('Cloud Infrastructure (AWS: VPC, 3 envs, RDS PostgreSQL, ElastiCache, S3, ALB - Terraform)', 'Medium', 10, 40, 10, 4),
    ('CI/CD Pipeline (Jenkins, SAST and dependency scan, model fetch at build time)', 'Low', 3, 16, 4, 2),
    ('Containers (Docker, ECS Fargate; GPU option)', 'Low', 3, 12, 3, 2),
    ('Monitoring, Metrics and Tracing (Prometheus, OpenTelemetry, alarms)', 'Low', 2, 12, 3, 1),
    ('Backup and Recovery (RDS snapshots, S3 versioning)', 'Low', 2, 6, 2, 1),
    ('On-premise bundle (containers, installer, signed updates)', 'Medium', 4, 20, 6, 2),
    ('Production Cutover and Go-Live Infrastructure Support', 'Low', 3, 16, 4, 2),
]
ARCH_TASKS = [('Sprint design reviews and technical grooming', '8 sprints x 2h', 'Review designs for the sprint backlog', 16),
              ('Code reviews on critical components', '8 sprints x 2h', 'Matching engine, accounts, row-level security', 16),
              ('Technical spikes', 'Terminal link, infrared hook', 'Connectivity proofs', 9),
              ('Security architecture and control sign-off', '1 review cycle', 'Threat model, OWASP controls', 6),
              ('NFR / performance review', '1 review', 'Capacity and speed plan (Annex E, F)', 4),
              ('Change-impact assessments', '~2 x 2.5h', 'Impact of ABC answers', 5),
              ('UAT and cutover technical escalations', '4 UAT windows + cutover', 'Architecture-level issues', 8),
              ('Go-live readiness review', '1 review', 'Production architecture check', 2),
              ('Technical sync with ABC IT', '~10 x 0.5h', 'Fortnightly coordination', 5)]
QA_TASKS = [('Test strategy and master test plan', 'once', 'Scope, levels, tools', 8), ('Test environment and test data strategy', 'once', 'Test data sets DS-01 to DS-08', 2),
            ('Entry / exit criteria and quality gates', 'once', 'Definition of done', 2), ('UAT coordination with ABC', '4 x 4h + final 12h', 'UAT plans and triage', 28),
            ('Milestone test summary reports', '6 x 2h', 'M2-M7 summaries', 12), ('Release quality sign-off', '~6 x 1.5h', 'Release sign-offs', 9),
            ('QA status reporting', '~12 x 1h', 'Weekly quality metrics', 12)]
