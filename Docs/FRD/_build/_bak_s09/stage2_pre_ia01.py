"""Stage 2 (Session 03): System Overview, Information Architecture (admin consoles), landscape, workflows and swimlanes.
apply(m, SEC) is called by build.py before the master is saved. Section numbers written in specs are the pre-renumber ones (SEC[fr]);
renumber.py --relabel rewrites them.
"""
S3 = 'Fri, 4 Dec 2026, 17:10 IST'


def apply(m, SEC):
    st = m.structure()
    sec = lambda fr: f'Section {SEC[fr]}'
    m.add_session({'id': '03', 'kind': 'document', 'date': S3, 'meeting_date': S3, 'span': 'Feature list approved; IA, System Overview and workflows drawn',
                   'source': 'Approval of the feature list by the product owner (chat); information architecture of the admin consoles, System Overview and API-triggered workflows added',
                   'speakers': 'Product owner, Deepmindz; Deepmindz presales'})
    m.meta['client_queries_file'] = 'downloads/FDAPI_Queries_for_ABC.xlsx'
    st['visual_pages']['base_url'] = 'visuals'
    st['visual_pages']['frd_url'] = '../FDAPI_FRD-v1.html'
    st['workflow_pages'] = {'base_url': 'workflows', 'pages': {}}
    st['codes'] = [{'code': 'M1', 'kind': 'Master', 'meaning': 'Tenant record (company, status, region)'},
                   {'code': 'M2', 'kind': 'Master', 'meaning': 'Tenant limits, features and match strictness'},
                   {'code': 'M3', 'kind': 'Master', 'meaning': 'Enrolled employees and their face records'},
                   {'code': 'M4', 'kind': 'Master', 'meaning': 'API keys (hash only)'},
                   {'code': 'T1', 'kind': 'Transaction', 'meaning': 'Check log (audit log)'},
                   {'code': 'T2', 'kind': 'Transaction', 'meaning': 'Usage count'},
                   {'code': 'T3', 'kind': 'Transaction', 'meaning': 'Administrator action log'},
                   {'code': 'X1', 'kind': 'External', 'meaning': "ABC's biometric terminal"},
                   {'code': 'X2', 'kind': 'External', 'meaning': "ABC's attendance system"}]
    st['external_systems'] = [{'system': "ABC's biometric terminal", 'direction': 'Into FDAPI (photos) and back (result)', 'workflows': ['W5', 'W6', 'W7', 'W8'],
                               'integrated': ['IBW1', 'IBW2', 'IBW3'], 'dependency': 'Device, photos per check and connection method (OI-002)'},
                              {'system': "ABC's attendance system", 'direction': 'Outside FDAPI (terminal passes the result on)', 'workflows': ['W12'],
                               'integrated': ['IBW1', 'IBW2'], 'dependency': 'ABC records attendance; FDAPI only returns the result'}]

    # ------------------------------------------------------------ visuals
    m.add_item('visuals', {'id': 'V01', 'kind': 'landscape', 'title': 'Functional landscape',
        'purpose': 'The modules of FDAPI in their bands, with their scope and phase.',
        'spec': {'taglines': {'M001': 'onboard, suspend, limits, metering', 'M002': 'users, sites, keys, strictness', 'M003': 'API enrollment, photo upload',
                              'M004': '1:1, 1:N, real-time reply', 'M005': 'photo burst, single photo, infrared', 'M006': 'size, centre, facing, dwell',
                              'M007': 'audit log, KPIs, health, reports', 'M008': 'delete, memory only, compliance', 'M009': 'REST contract, sandbox, terminal',
                              'M010': 'web apps for the Full-stack offering', 'M011': 'cloud-hosted, on-premise, settings', 'M012': 'capacity, accuracy, security'},
                 'tags': {'M010': 'PHASE 2', 'M008': 'DPDP PHASE 3'},
                 'caption': 'Platform and tenancy is how a customer is set up; capture and recognition is what happens at the gate; operate and comply keeps the records; integration and experience is how customers connect (REST APIs now, web applications in Phase 2); delivery and quality covers hosting and the non-functional requirements.'}}, status='analyst')

    m.add_item('visuals', {'id': 'V02', 'kind': 'concept', 'title': 'How one check at the gate becomes a decision',
        'purpose': 'What goes into a check, the four steps FDAPI runs, and what comes out.',
        'fr_ids': ['FR-015.1', 'FR-016.1', 'FR-017.1', 'FR-021.1', 'FR-023.1', 'FR-004.1'],
        'spec': {'columns': [
            {'title': 'What comes in', 'items': [
                {'id': 'photos', 'title': 'Photos from the terminal', 'lines': ['3 photos about 0.3 second apart (assumed, Q-001)']},
                {'id': 'key', 'title': 'API key', 'lines': ['identifies the tenant and its limits']},
                {'id': 'policy', 'title': 'Tenant settings', 'lines': ['match strictness, presence limits, group']}]},
            {'title': 'Step 1 and 2 - Is it a valid attempt?', 'tone': 'warn', 'items': [
                {'id': 'gate', 'title': 'Presence Gate', 'style': 'key', 'lines': ['close enough, centred, facing, nearest person']},
                {'id': 'live', 'title': 'Live-person check', 'style': 'key', 'lines': ['real person, not a photo, print or screen']}]},
            {'title': 'Step 3 and 4 - Who is it?', 'tone': 'formula', 'items': [
                {'id': 'embed', 'title': 'Face record from the sharpest photo', 'style': 'formula', 'lines': ['128 numbers, photo discarded']},
                {'id': 'search', 'title': 'Search the group', 'style': 'formula', 'lines': ['closest stored face and its score']}]},
            {'title': 'What comes out', 'tone': 'good', 'items': [
                {'id': 'reply', 'title': 'Reply to the terminal', 'lines': ['matched or not, reason code, score, timings']},
                {'id': 'log', 'title': 'Audit log', 'lines': ['kept 3 months (cloud-hosted)']},
                {'id': 'count', 'title': 'Usage count', 'lines': ['one check counted per tenant']}]}],
            'flows': [{'from': 'photos', 'to': 'gate'}, {'from': 'key', 'to': 'gate'}, {'from': 'policy', 'to': 'live'}, {'from': 'gate', 'to': 'live'},
                      {'from': 'live', 'to': 'embed'}, {'from': 'embed', 'to': 'search'}, {'from': 'search', 'to': 'reply'}, {'from': 'search', 'to': 'log'},
                      {'from': 'search', 'to': 'count'}],
            'notes': [{'n': 1, 'on': 'gate', 'title': 'Roaming people are ignored', 'text': 'Faces too small, off-centre or turned away are refused; smaller background faces are ignored (FR-021.1).'},
                      {'n': 2, 'on': 'live', 'title': 'Photo burst is the default', 'text': 'Three photos let the system see movement and screen glare; one photo is a fallback (FR-017.1, FR-018.1).'},
                      {'n': 3, 'on': 'embed', 'title': 'Only the sharpest photo is used', 'text': 'The heavy work is done once, on the best photo of the burst (FR-016.2).'},
                      {'n': 4, 'on': 'reply', 'title': 'Real time', 'text': 'The decision is returned in the same call (FR-016.1).'}]}}, status='analyst')

    m.add_item('visuals', {'id': 'V03', 'kind': 'ecosystem', 'title': 'FDAPI ecosystem - who takes part and how they interact',
        'purpose': 'A logical view of the people, systems and FDAPI parts that take part in the Phase 1 SDK use case.',
        'fr_ids': ['FR-001.1', 'FR-015.1', 'FR-034.1'],
        'spec': {'zones': [
            {'id': 'zl', 'slot': 'left', 'tone': 'demand', 'title': 'People at the gate', 'parties': [
                {'id': 'user', 'title': 'End user (A3)', 'lines': ['employee who walks up to the terminal']}]},
            {'id': 'zt', 'slot': 'top', 'tone': 'operator', 'title': 'Administrators (sign in)', 'layout': 'row', 'parties': [
                {'id': 'pa', 'title': 'Platform Super Admin (A1)', 'lines': ['Deepmindz staff']},
                {'id': 'ta', 'title': 'Tenant Admin (A2)', 'lines': ["ABC's administrator"]}]},
            {'id': 'zc', 'slot': 'center', 'tone': 'platform', 'title': 'FDAPI platform', 'parties': [
                {'id': 'adm', 'title': 'Admin consoles', 'lines': ['M001, M002, M003']},
                {'id': 'eng', 'title': 'Recognition engine', 'lines': ['M004, M005, M006']},
                {'id': 'ops', 'title': 'Logs, usage, privacy', 'lines': ['M007, M008']}]},
            {'id': 'zr', 'slot': 'right', 'tone': 'external', 'title': 'ABC systems', 'parties': [
                {'id': 'term', 'title': 'Biometric terminal (A5)', 'lines': ['takes photos, shows the result']},
                {'id': 'att', 'title': 'Attendance system', 'lines': ['records entry; stays with ABC']}]},
            {'id': 'zb', 'slot': 'bottom', 'tone': 'channel', 'title': 'Integration', 'parties': [
                {'id': 'dev', 'title': 'Integrator Developer (A4)', 'lines': ['builds the terminal software on the REST APIs (M009)']}]}],
            'interactions': [
                {'n': 1, 'from': 'pa', 'to': 'adm', 'label': 'onboards the tenant', 'text': 'The platform administrator creates ABC\'s tenant and its first administrator (W1).'},
                {'n': 2, 'from': 'ta', 'to': 'adm', 'label': 'sets up', 'text': 'ABC\'s administrator creates sites and API keys and uploads employee photos (W3, W4).'},
                {'n': 3, 'from': 'user', 'to': 'term', 'label': 'stands at the terminal', 'text': 'The employee stands in front of the terminal camera.'},
                {'n': 4, 'from': 'term', 'to': 'eng', 'label': 'photos in, decision back', 'both': True, 'text': 'The terminal sends three photos with its API key and FDAPI returns matched or not matched, with a reason, in the same call (W6, FR-016.1).'},
                {'n': 5, 'from': 'term', 'to': 'att', 'label': 'passes the result on', 'text': "The terminal gives the employee number and time to ABC's attendance system (W12)."},
                {'n': 6, 'from': 'eng', 'to': 'ops', 'label': 'records', 'text': 'Every check is logged and counted.'},
                {'n': 7, 'from': 'ops', 'to': 'ta', 'label': 'logs and usage', 'text': 'ABC\'s administrator reviews logs and usage (W10).'},
                {'n': 8, 'from': 'dev', 'to': 'term', 'label': 'builds the integration', 'dashed': True, 'text': 'ABC\'s developers write the terminal software against the REST APIs (FR-031.1, OI-002).'}]}}, status='analyst')

    m.add_item('visuals', {'id': 'V04', 'kind': 'statechart', 'title': 'State machine of a tenant (UML)',
        'purpose': 'The states a customer account passes through, from onboarding to offboarding.',
        'fr_ids': ['FR-001.2', 'FR-002.1', 'FR-002.2', 'FR-002.3'],
        'spec': {'object': 'Tenant', 'context': 'one customer account', 'grid': {'col_w': 400, 'row_h': 230},
            'pseudo': [{'id': 'i0', 'type': 'initial', 'col': 0, 'row': 0, 'dx': 60}, {'id': 'f0', 'type': 'final', 'col': 5, 'row': 0, 'dx': -40}],
            'states': [
                {'id': 'created', 'name': 'Created', 'col': 1, 'row': 0, 'tone': 'wait', 'acts': ['entry / first administrator invited']},
                {'id': 'active', 'name': 'Active', 'col': 2, 'row': 0, 'tone': 'good', 'acts': ['do / API calls accepted within limits']},
                {'id': 'susp', 'name': 'Suspended', 'col': 3, 'row': 1, 'tone': 'warn', 'acts': ['entry / API calls refused, data kept']},
                {'id': 'off', 'name': 'Offboarded', 'col': 4, 'row': 0, 'tone': 'bad', 'acts': ['entry / face records and keys deleted']}],
            'transitions': [
                {'from': 'i0', 'to': 'created', 'label': 'onboard'},
                {'from': 'created', 'to': 'active', 'label': 'first administrator signs in'},
                {'from': 'active', 'to': 'susp', 'label': 'suspend [reason given]', 'sides': ['b', 'l']},
                {'from': 'susp', 'to': 'active', 'label': 'reactivate', 'sides': ['t', 'b'], 'label_at': [0, -10]},
                {'from': 'susp', 'to': 'off', 'label': 'offboard [confirmed]', 'sides': ['r', 'b']},
                {'from': 'active', 'to': 'off', 'label': 'offboard [confirmed]', 'sides': ['t', 't']},
                {'from': 'off', 'to': 'f0'}],
            'notes': [{'n': 1, 'on': 'susp', 'text': 'Suspending keeps all data and can be reversed (FR-002.2).'},
                      {'n': 2, 'on': 'off', 'text': 'Offboarding deletes face records and keys; the usage record is kept for the agreed period (FR-002.3, Q-016).'}],
            'plain': [{'state': 'Created', 'text': 'The account exists and the first administrator has been invited.'},
                      {'state': 'Active', 'text': "ABC's terminals can send checks within the agreed limits."},
                      {'state': 'Suspended', 'text': 'Checks are refused with a clear message; nothing is deleted.'},
                      {'state': 'Offboarded', 'text': 'The relationship has ended; the stored faces and keys are gone.'}]}}, status='analyst')

    def scr(name, funcs, frs, sid, status='Assumed - confirm'):
        return {'name': name, 'status': status, 'functions': funcs, 'frd': [f'{sec(frs[0])} - ' + ', '.join(frs[1:])] if len(frs) > 1 else [sec(frs[0])],
                'screen': [f'{sid} {name}', 'Screen - not shown (to be designed)']}
    ia1 = {'login': 'Platform Admin Login (username, password, second factor)',
           'dashboard': {'title': 'Platform Overview', 'status': 'Assumed - confirm: landing page not discussed',
                         'items': ['Active, suspended and offboarded tenants - FR-002.1', 'Checks this month across tenants - FR-004.1', 'Tenants close to their allowance - FR-003.4']},
           'groups': [
               {'name': 'Tenants', 'tag': 'M001', 'screens': [
                   scr('Tenant List and Status', ['See all tenants and their status', 'Suspend, reactivate or offboard a tenant with a reason'], ['FR-002', '002.1', '002.2', '002.3'], 'S01'),
                   scr('Create Tenant', ['Enter company, contact, deployment type and region', 'Create the first administrator invitation'], ['FR-001', '001.1', '001.2'], 'S02'),
                   scr('Tenant Limits and Features', ['Set requests per minute and the monthly allowance', 'Switch optional capabilities on or off'], ['FR-003', '003.1', '003.3'], 'S03')]},
               {'name': 'Usage', 'tag': 'M001', 'screens': [
                   scr('Platform Usage Report', ['View checks per tenant and period', 'Export for invoicing outside FDAPI'], ['FR-004', '004.1', '004.2', '004.3'], 'S04')]},
               {'name': 'Administration', 'tag': 'M001', 'screens': [
                   scr('Platform Administrator Users', ['Create platform administrators with a role', 'See second-factor and locked state'], ['FR-005', '005.1', '005.2', '005.3'], 'S05')]}]}
    ia2 = {'login': 'Tenant Admin Login (username, password, second factor)',
           'dashboard': {'title': 'Tenant Dashboard', 'status': 'Assumed - confirm: landing page not discussed',
                         'items': ['Checks today and refusals by reason - FR-024.1', 'Usage against the monthly allowance - FR-010.1']},
           'groups': [
               {'name': 'Employees', 'tag': 'M003', 'screens': [
                   scr('Employee List', ['Search employees, edit, deactivate or delete'], ['FR-013', '013.1', '013.2', '013.3'], 'S12'),
                   scr('Employee Photo Upload', ['Upload one photo or a bulk set with a list', 'Read the accepted and refused report'], ['FR-012', '012.1', '012.2', '012.3'], 'S11')]},
               {'name': 'Sites and Keys', 'tag': 'M002', 'screens': [
                   scr('Sites and Groups', ['Create, rename and deactivate sites or groups'], ['FR-007', '007.1', '007.4'], 'S07'),
                   scr('API Keys', ['Create a key and copy the secret once', 'List and revoke keys'], ['FR-008', '008.1', '008.2', '008.4'], 'S08')]},
               {'name': 'Policy', 'tag': 'M002', 'screens': [
                   scr('Match Strictness and Policy', ['Adjust match strictness within platform limits', 'Set presence limits for a group'], ['FR-009', '009.1', '009.2', '009.3'], 'S09')]},
               {'name': 'Monitoring', 'tag': 'M007', 'screens': [
                   scr('KPI Dashboard', ['See checks, refusals by reason and response time'], ['FR-024', '024.2', '024.3'], 'S14'),
                   scr('Accuracy and Speed Dashboard', ['See FAR, FRR, APCER, BPCER, response time and throughput against targets', 'Read each graph as a table and export it'], ['FR-024', '024.4', '024.5', '024.6'], 'S15'),
                   scr('Audit Log Viewer', ['Filter checks by employee, gate, time and outcome'], ['FR-023', '023.2'], 'S13'),
                   scr('Tenant Usage', ['See usage against the allowance and export'], ['FR-010', '010.1', '010.3'], 'S10')]},
               {'name': 'Users', 'tag': 'M002', 'screens': [
                   scr('Tenant Users and Roles', ['Invite administrators and viewers'], ['FR-006', '006.2'], 'S06')]}]}
    m.add_item('visuals', {'id': 'V05', 'kind': 'ia', 'role': 'A1', 'title': 'Information architecture - Platform Super Admin', 'ia_label': 'IA 01 - Platform Super Admin',
        'overview': 'Vendor staff manage customers: create and suspend tenants, set limits and see usage.', 'landing': 'Platform Overview',
        'screens_text': '5 screens: S01-S05', 'purpose': 'Menus and screens of the Platform Super Admin, with the FRD section behind each.',
        'fr_ids': ['FR-001.1', 'FR-002.1', 'FR-003.1', 'FR-004.1', 'FR-005.1'], 'spec': ia1}, status='analyst')
    m.add_item('visuals', {'id': 'V06', 'kind': 'ia', 'role': 'A2', 'title': 'Information architecture - Tenant Admin', 'ia_label': 'IA 02 - Tenant Admin',
        'overview': "ABC's administrator manages employees and photos, sites and keys, strictness, and reads logs and usage.", 'landing': 'Tenant Dashboard',
        'screens_text': '9 screens: S06-S14', 'purpose': 'Menus and screens of the Tenant Admin, with the FRD section behind each.',
        'fr_ids': ['FR-006.1', 'FR-007.1', 'FR-008.1', 'FR-009.1', 'FR-010.1', 'FR-012.1', 'FR-013.1', 'FR-023.1', 'FR-024.1'], 'spec': ia2}, status='analyst')

    # ------------------------------------------------------------ workflows
    ADM1 = [('a', 'Platform Super Admin', 'actor'), ('s', 'FDAPI platform', 'engine'), ('d', 'Data and systems', 'data')]
    ADM2 = [('a', 'Tenant Admin', 'actor'), ('s', 'FDAPI platform', 'engine'), ('d', 'Data and systems', 'data')]
    API = [('t', "Terminal or application (A5)", 'external'), ('s', 'FDAPI platform', 'engine'), ('d', 'Data and systems', 'data')]
    GATE = [('p', 'Person at the terminal (A3)', 'actor'), ('t', 'Biometric terminal (A5)', 'external'), ('s', 'FDAPI platform', 'engine'), ('d', 'Data and systems', 'data')]
    W = []

    def wf(wid, kind, mod, title, actors, frs, desc, trig, pre, out, main, alts, lanes, rows, status='analyst', oi=None, uses=None, scenario=None):
        o = {'id': wid, 'kind': kind, 'title': title, 'actors': actors, 'fr_ids': frs, 'description': desc, 'trigger': trig,
             'preconditions': pre, 'outcome': out, 'main_path': main, 'alternatives': [{'text': a} for a in alts]}
        if mod: o['module'] = mod
        if uses: o['uses'] = uses
        if scenario: o['scenario'] = scenario
        if oi: o['oi'] = oi
        m.add_item('workflows', o, status=status)
        m.set_swimlane(wid, lanes, rows, session='03', ts=S3, reason='Drawn after the Information Architecture: human steps name the IA screen.')

    wf('W1', 'module', 'M001', 'Onboard a new tenant', ['A1'], ['FR-001.1', 'FR-001.2', 'FR-001.4'],
       'The platform administrator creates the customer account, sets its starting limits and invites its first administrator.',
       'A customer agreement is signed.', 'Platform administrator is signed in with the second factor.', 'Tenant created and first administrator invited.',
       ['Platform administrator enters the company details', 'System creates the tenant and issues its identifier', 'Platform administrator sets starting limits', 'System invites the first administrator'],
       ['The company short code is already used - the system asks for another.'], ADM1, [
        ('a', 'start', 'Customer agreement is signed', ''), ('a', 'human', 'Enters company, contact, deployment type and region', 'Create Tenant · FR-001.1'),
        ('s', 'auto', 'Creates the tenant and issues its identifier', 'FR-001.2', 'writes M1 tenant'),
        ('a', 'human', 'Sets starting request limit and monthly allowance', 'Tenant Limits and Features · FR-001.4', 'writes M2 limits'),
        ('s', 'auto', 'Sends the first administrator a one-time invitation', 'FR-001.2'), ('s', 'end', 'First administrator can sign in and set up the tenant', 'FR-006.1')])
    wf('W2', 'module', 'M001', 'Suspend or offboard a tenant', ['A1'], ['FR-002.2', 'FR-002.3', 'FR-002.4'],
       'The platform administrator pauses a customer account, or closes it for good, with a reason that is recorded.',
       'A contract is paused or ends.', 'Tenant exists.', 'Tenant suspended (data kept) or offboarded (data deleted).',
       ['Platform administrator chooses Suspend or Offboard and gives a reason', 'System suspends or, after confirmation, deletes faces and keys', 'System records who, when and why'],
       ['Offboarding is not confirmed - nothing is deleted.'], ADM1, [
        ('a', 'start', 'Contract is paused or has ended', ''), ('a', 'human', 'Chooses Suspend or Offboard and gives the reason', 'Tenant List and Status · FR-002.2'),
        ('s', 'decision', 'Offboard (final)?', 'FR-002.3', None, 5), ('s', 'auto', 'Deletes face records and keys after confirmation', 'FR-002.3', 'writes M3 · M4 deleted', None, 6),
        ('s', 'auto', 'Suspends the tenant; API calls refused, data kept', 'FR-002.2', 'writes M1 status'), ('s', 'auto', 'Records who, when and why', 'FR-002.4', 'writes T3'),
        ('s', 'end', 'Tenant status updated', '')])
    wf('W3', 'module', 'M002', 'Set up the tenant workspace (sites and API key)', ['A2'], ['FR-006.1', 'FR-007.1', 'FR-008.1'],
       'The first administrator signs in, creates sites and groups, and creates the API key the terminals will use.',
       'First administrator receives the invitation.', 'Tenant exists.', 'Sites exist and an API key is ready for the terminals.',
       ['Administrator sets a password and registers the second factor', 'Administrator creates sites and groups', 'Administrator creates an API key and copies the secret'],
       ['The secret is lost - the key is revoked and a new one created.'], ADM2, [
        ('a', 'start', 'Invitation received', ''), ('a', 'human', 'Sets a password and registers the second factor', 'Admin Login (first sign-in) · WF-01 · FR-006.1'),
        ('a', 'human', 'Creates sites and groups, for example HQ-Gate-1', 'Sites and Groups · FR-007.1', 'writes M2 groups'),
        ('a', 'human', 'Creates an API key and copies the secret', 'API Keys · FR-008.1'), ('s', 'auto', 'Stores only the key hash; shows the secret once', 'FR-008.1', 'writes M4 key hash'),
        ('s', 'end', 'Terminals can call FDAPI with the key', '')])
    wf('W4', 'module', 'M003', 'Upload employee photos in bulk', ['A2'], ['FR-012.2', 'FR-012.3', 'FR-012.4'],
       'The administrator uploads a set of photos with a list; every photo is checked, and a report shows who was registered and who was refused.',
       'HR provides photos and an employee list.', 'Sites and groups exist.', 'Employees registered; refused photos listed with reasons.',
       ['Administrator uploads the photos and the list', 'System checks quality and live person for each photo', 'System stores face records for good photos', 'Administrator reads the report and re-uploads refused photos'],
       ['A photo is refused (too dark, no face) - it is listed with the reason and can be retaken.'], ADM2, [
        ('a', 'start', 'HR provides photos and the employee list', ''), ('a', 'human', 'Uploads the photos with the list of IDs, names and groups', 'Employee Photo Upload · FR-012.2'),
        ('s', 'auto', 'Checks quality and live person for each photo', 'FR-012.3', 'reads M2 policy'), ('s', 'decision', 'Photo good enough?', 'FR-012.3', None, 6),
        ('s', 'auto', 'Stores the face record; the photo is discarded', 'FR-012.4', 'writes M3 employee', None, 7), ('s', 'auto', 'Marks the photo refused with the reason', 'FR-012.3'),
        ('s', 'auto', 'Builds the accepted and refused report', 'FR-012.3'), ('a', 'human', 'Reads the report; refused staff are re-photographed and re-uploaded', 'Employee Photo Upload · FR-012.3'),
        ('a', 'end', 'Employees can be recognised at the gates', '')])
    wf('W5', 'module', 'M003', 'Enroll an employee through the API', ['A4', 'A5'], ['FR-011.1', 'FR-011.2', 'FR-011.3', 'FR-011.4'],
       "The customer's application sends one employee's photo; FDAPI checks it and stores the face record or returns the reason it was refused.",
       "The customer's application has an employee ID and a photo.", 'API key exists.', 'Face record stored, or a reason code returned.',
       ['Application sends the enrollment call', 'System checks the key, the limits and the photo', 'System stores the face record or returns the reason'],
       ['Photo refused - the reply carries a reason code such as TOO_BLURRY.'], API, [
        ('t', 'start', 'Application has an employee ID and a photo', ''), ('t', 'auto', 'Sends the enrollment call with the API key', 'FR-011.1'),
        ('s', 'auto', 'Checks the key, tenant and request limit', 'FR-044.1', 'reads M4 · M2'), ('s', 'decision', 'Photo passes quality and live-person checks?', 'FR-011.2', None, 7),
        ('s', 'auto', 'Stores the face record against the user ID', 'FR-011.3', 'writes M3 employee'), ('t', 'end', 'Receives the enrolled confirmation', 'FR-011.1'),
        ('s', 'auto', 'Returns the reason code, for example TOO_BLURRY', 'FR-011.4'), ('t', 'end', 'Application asks for another photo', '')])
    wf('W6', 'module', 'M004', 'Identify a person at the gate (one-to-many)', ['A3', 'A5'], ['FR-015.1', 'FR-015.4', 'FR-016.1', 'FR-017.1', 'FR-021.1', 'FR-044.1'],
       'The person walks up; the terminal sends the photos; FDAPI runs the presence and live-person checks, finds the closest stored face and replies in real time.',
       'A person stands at the terminal.', 'Employee is enrolled; terminal has an API key.', 'A decision is returned in the same call and recorded.',
       ['Terminal waits for the person to be in position and sends the photos', 'FDAPI checks the key and the limits', 'FDAPI applies the presence gate and the live-person check', 'FDAPI searches the group and replies', 'FDAPI records the check'],
       ['Presence refused - reply with the reason (too far, off-centre, turned away).', 'Live-person refused - reply with the spoof reason.', 'No close match - reply "not matched" with the score.'], GATE, [
        ('p', 'start', 'Person walks up and stands at the terminal', ''),                                                  # 1
        ('t', 'auto', 'Waits about 0.6 s in position (W8), then sends 3 photos', 'FR-022.2'),                              # 2
        ('t', 'auto', 'Sends the identify call with the API key', 'FR-015.1'),                                             # 3
        ('s', 'auto', 'Checks the key, tenant and request limit', 'FR-044.1', 'reads M4 · M2'),                            # 4
        ('s', 'decision', 'Presence gate passed (size, centre, facing)?', 'FR-021.1', None, 10),                           # 5
        ('s', 'decision', 'Live person, not a photo or screen?', 'FR-017.1', None, 11),                                    # 6
        ('s', 'auto', 'Searches the group for the closest stored face', 'FR-015.2', 'reads M3'),                           # 7
        ('s', 'decision', 'Close enough to a stored face?', 'FR-016.1', None, 12),                                         # 8
        ('s', 'auto', 'Returns the matched user, score and timings', 'FR-016.1', 'writes T1 log · T2 usage', None, 13),    # 9
        ('s', 'auto', 'Returns the presence reason (too far, off-centre, turned away)', 'FR-021.1', 'writes T1 · T2', None, 13),   # 10
        ('s', 'auto', 'Returns the spoof reason, for example static replay', 'FR-017.4', 'writes T1 · T2', None, 13),      # 11
        ('s', 'auto', 'Returns "not matched" with the score', 'FR-016.4', 'writes T1 · T2'),                               # 12
        ('t', 'end', 'Shows the result; passes it to attendance (W12)', 'FR-034.1')])                                      # 13
    wf('W7', 'module', 'M004', 'Verify a person against an employee ID (one-to-one)', ['A3', 'A5'], ['FR-014.1', 'FR-014.2', 'FR-014.4'],
       'The person first gives an employee ID (card or number); FDAPI compares the live photos with that one employee.',
       'A person taps a card or enters an employee number.', 'Employee is enrolled.', 'Verified yes or no is returned and recorded.',
       ['Terminal sends the photos with the employee ID', 'FDAPI applies the presence and live-person checks', 'FDAPI compares with that one employee', 'FDAPI replies and records'],
       ['Presence or live-person refused - reply with the reason.'], GATE, [
        ('p', 'start', 'Person taps a card or enters the employee number', ''), ('t', 'auto', 'Sends the verify call with photos and employee ID', 'FR-014.1'),
        ('s', 'auto', 'Checks the key, tenant and request limit', 'FR-044.1', 'reads M4 · M2'), ('s', 'decision', 'Presence and live-person checks passed?', 'FR-014.4', None, 8),
        ('s', 'auto', "Compares with that employee's stored face", 'FR-014.1', 'reads M3'), ('s', 'decision', 'Close enough?', 'FR-014.2', None, 9),
        ('s', 'auto', 'Returns verified yes with the score', 'FR-014.2', 'writes T1 · T2', None, 10), ('s', 'auto', 'Returns the refusal reason', 'FR-014.4', 'writes T1 · T2', None, 10),
        ('s', 'auto', 'Returns verified no with the score', 'FR-014.2', 'writes T1 · T2'), ('t', 'end', 'Shows the result; passes it to attendance (W12)', 'FR-034.1')])
    wf('W8', 'module', 'M006', 'Guide the person and trigger the check (dwell)', ['A3', 'A5'], ['FR-022.1', 'FR-022.2'],
       'Before a real check, the terminal asks FDAPI for quick position guidance and fires the check only once the face has stayed in place for about 0.6 second.',
       'A person approaches the terminal.', 'Terminal can run the waiting rule (OI-002).', 'The full check (W6 or W7) is started only for a person who stays in position.',
       ['Terminal sends a frame to the guidance call', 'FDAPI returns position guidance in about 15 ms', 'Terminal repeats until the face is well placed for 0.6 s', 'Terminal starts the full check'],
       ['The person only passes by - no full check is sent.'], GATE, [
        ('p', 'start', 'Person approaches the terminal', ''), ('t', 'auto', 'Sends a frame to the guidance call', 'FR-022.1'),
        ('s', 'auto', 'Returns position guidance in about 15 ms', 'FR-022.1'), ('t', 'decision', 'Well placed for about 0.6 s?', 'FR-022.2', None, 2),
        ('t', 'auto', 'Starts the full check (W6 or W7)', 'FR-022.2'), ('t', 'end', 'Full check fired', '')], status='depends', oi='OI-002')
    wf('W9', 'module', 'M008', "Delete an employee's data", ['A2'], ['FR-027.1', 'FR-027.2'],
       "The administrator deletes an employee's face record, at once and for this tenant only; the deletion is logged.",
       'An employee leaves or asks for deletion.', 'Employee is enrolled.', 'Employee can no longer be recognised.',
       ['Administrator chooses Delete on the employee', 'System deletes the face record', 'System logs the deletion'],
       ['The employee is only deactivated, not deleted (FR-013.3).'], ADM2, [
        ('a', 'start', 'Employee leaves or asks for deletion', ''), ('a', 'human', 'Chooses Delete on the employee', 'Employee List · FR-027.1'),
        ('s', 'auto', 'Deletes the face record for this tenant only', 'FR-027.1', 'writes M3 deleted'), ('s', 'auto', 'Records the deletion in the audit log', 'FR-027.2', 'writes T3'),
        ('a', 'end', 'Employee can no longer be recognised', '')])
    wf('W10', 'module', 'M007', 'Review logs and usage', ['A2'], ['FR-023.2', 'FR-010.1', 'FR-024.1', 'FR-024.4'],
       'The administrator checks what happened at a gate, how much of the allowance is used, and whether accuracy and speed are within their targets.',
       'An employee disputes a refusal, or a month-end review.', 'Checks have been made.', 'The administrator knows the outcome, the reason and the usage.',
       ['Administrator filters the log by employee, gate and time', 'Administrator reads the outcome and reason code', 'Administrator checks usage against the allowance', 'Administrator compares accuracy and speed with the targets on the dashboard'],
       ['The period is older than the retention period - the entry is no longer available (3 months in cloud-hosted).'], ADM2, [
        ('a', 'start', 'A refusal is disputed or a month-end review is due', ''), ('a', 'human', 'Filters checks by employee, gate and time', 'Audit Log Viewer · FR-023.2', 'reads T1'),
        ('a', 'human', 'Reads the outcome and the reason code', 'Audit Log Viewer · FR-023.1'), ('a', 'human', 'Checks usage against the monthly allowance', 'Tenant Usage · FR-010.1', 'reads T2'),
        ('a', 'human', 'Compares accuracy and speed with the targets', 'Accuracy and Speed Dashboard · FR-024.4'),
        ('a', 'end', 'Dispute settled; usage known', '')])
    wf('W11', 'module', 'M002', 'Adjust match strictness for a group', ['A2'], ['FR-009.1', 'FR-009.2', 'FR-009.4'],
       'The administrator changes how strict the match is for a group, within limits the platform sets; the change is recorded.',
       'Genuine employees are refused too often at a site.', 'Group exists.', 'New strictness saved and recorded.',
       ['Administrator opens the policy screen and changes the value', 'System checks the limits', 'System saves and records the old and new value'],
       ['The value is outside the platform limits - the change is refused and the limit shown.'], ADM2, [
        ('a', 'start', 'Genuine employees are refused too often', ''), ('a', 'human', 'Selects the group and changes the match strictness', 'Match Strictness and Policy · FR-009.2'),
        ('s', 'decision', 'Within the limits set by the platform?', 'FR-009.1', 'reads M2 limits', 5), ('s', 'auto', 'Saves the value; records old and new', 'FR-009.4', 'writes M2 · T3', None, 6),
        ('s', 'auto', 'Refuses the change and shows the limit', 'FR-009.1'), ('a', 'end', 'Effect reviewed on the KPI Dashboard', 'KPI Dashboard · FR-024.1')])
    wf('W12', 'integration', 'M009', "Pass the result to ABC's attendance system", ['A5'], ['FR-034.1', 'FR-034.2'],
       "The terminal reads the recognition result and gives the employee number and time to ABC's attendance system; FDAPI keeps no attendance.",
       'FDAPI returns a matched result (W6 or W7).', "ABC's terminal and attendance system are connected (OI-002).", "ABC's attendance system records the entry.",
       ['FDAPI returns the result', 'Terminal reads the employee ID and time', "ABC's attendance system records entry, shift and late mark"],
       ['No match - the terminal shows the reason and records nothing.'],
       [('s', 'FDAPI platform', 'engine'), ('t', 'Biometric terminal (A5)', 'external'), ('x', "ABC attendance system", 'external')], [
        ('s', 'start', 'FDAPI returns a matched result (W6 or W7)', 'FR-016.1'), ('t', 'auto', 'Reads the employee ID and time from the reply', 'FR-034.1'),
        ('x', 'optional', 'Records entry, shift and late mark in its own system', 'FR-034.1'), ('t', 'end', 'Terminal opens the gate', '')], status='depends', oi='OI-002')
    wf('IBW1', 'integrated', None, 'A new customer goes live and records its first attendance', ['A1', 'A2', 'A3', 'A5'], ['FR-001.1', 'FR-012.1', 'FR-015.1', 'FR-034.1'],
       "From contract to the first recorded entry at a gate.", 'A new customer agreement is signed.', 'The terminal is connected (OI-002).',
       "The first entry is recorded in ABC's attendance system.",
       ['Platform administrator onboards the tenant (W1)', 'Tenant administrator sets up sites and the API key (W3)', 'Tenant administrator uploads employee photos (W4)', 'A person is identified at the gate (W6)', 'The result goes to attendance (W12)'],
       ['A refused photo is retaken (W4).'],
       [('a', 'Platform Super Admin', 'actor'), ('b', 'Tenant Admin', 'actor'), ('t', 'Biometric terminal (A5)', 'external'), ('s', 'FDAPI platform', 'engine')], [
        ('a', 'start', 'Customer agreement is signed', ''), ('a', 'human', 'Onboards the tenant', 'W1'), ('b', 'human', 'Sets up sites and the API key', 'W3'),
        ('b', 'human', 'Uploads the employee photos', 'W4'), ('t', 'auto', 'Terminal sends the first check', 'W6'), ('s', 'auto', 'Identifies the person and replies', 'W6'),
        ('t', 'end', 'Result passed to the attendance system', 'W12')],
       uses=['W1', 'W3', 'W4', 'W6', 'W12'], scenario="ABC signs on Monday; by Thursday Ravi's entry at the Pune gate appears in ABC's attendance system.")
    wf('IBW2', 'integrated', None, 'A shift start with a refusal and a dispute', ['A2', 'A3', 'A5'], ['FR-015.1', 'FR-021.1', 'FR-023.2', 'FR-009.2'],
       'The morning rush at the gate, one refused person, and the administrator settling it.', 'Shift starts at 9 a.m.', 'Employees are enrolled; the terminal is connected.',
       'Attendance recorded for the people matched; the dispute settled; strictness adjusted if needed.',
       ['Terminal guides each person (W8)', 'FDAPI identifies each person (W6)', 'The result goes to attendance (W12)', 'Administrator reviews refusals (W10)', 'Administrator adjusts strictness if needed (W11)'],
       ['A person is refused as turned away - they look at the camera and try again.'],
       [('p', 'People at the gate (A3)', 'actor'), ('t', 'Biometric terminal (A5)', 'external'), ('s', 'FDAPI platform', 'engine'), ('b', 'Tenant Admin', 'actor')], [
        ('p', 'start', 'Shift starts; people queue at the gate', ''), ('t', 'auto', 'Guides each person and waits for position', 'W8'), ('s', 'auto', 'Identifies each person', 'W6'),
        ('t', 'auto', 'Passes each result to attendance', 'W12'), ('b', 'human', 'Reviews refusals and disputes in the log', 'W10'), ('b', 'end', 'Adjusts match strictness if needed', 'W11')],
       uses=['W8', 'W6', 'W12', 'W10', 'W11'], scenario='At 9:02 Anita is refused as "head turned away", tries again and passes; at 11:00 the administrator confirms the reason in the log.')

    wf('IBW3', 'integrated', None, 'An employee joins through the API, enters with card and face, and leaves', ['A2', 'A3', 'A4', 'A5'], ['FR-011.1', 'FR-014.1', 'FR-027.1'],
       "The employee life cycle for a customer that registers staff from its own HR system, uses card plus face at a sensitive door, and removes the data when the person leaves.",
       'A new employee joins.', "The customer's HR application calls the enrollment API; the door terminal reads cards (OI-002).",
       "The employee is registered, verified at the door and later deleted.",
       ["The HR application enrolls the employee through the API (W5)", "The employee taps a card and is verified at the door (W7)", "On leaving, the administrator deletes the data (W9)"],
       ['The photo is refused - the application asks for another (W5).'],
       [('h', "Customer HR application (A5)", 'external'), ('p', 'Employee (A3)', 'actor'), ('s', 'FDAPI platform', 'engine'), ('b', 'Tenant Admin', 'actor')], [
        ('h', 'start', 'A new employee joins', ''), ('h', 'auto', 'Enrolls the employee through the API', 'W5'), ('p', 'human', 'Taps the card at the sensitive door', 'W7'),
        ('s', 'auto', 'Verifies the face against that employee', 'W7'), ('b', 'human', 'Deletes the data when the employee leaves', 'W9'), ('b', 'end', 'Employee can no longer be recognised', 'W9')],
       uses=['W5', 'W7', 'W9'], scenario='Meena joins on 1 April and is enrolled from the HR system; she taps her card at the server room door every day; when she leaves, her data is deleted.')
    wf('IBW4', 'integrated', None, 'A contract is paused, then ends', ['A1', 'A2'], ['FR-002.2', 'FR-002.3', 'FR-023.2'],
       'A customer account is suspended for a pause, then offboarded when the agreement ends, after the customer has reviewed its logs.',
       'The contract is paused, then ends.', 'Tenant exists.', 'The tenant is offboarded and its data deleted.',
       ['Platform administrator suspends the tenant (W2)', 'Tenant administrator reviews and exports logs (W10)', 'Platform administrator offboards the tenant (W2)'],
       ['The contract resumes - the tenant is reactivated instead of offboarded.'],
       [('a', 'Platform Super Admin', 'actor'), ('b', 'Tenant Admin', 'actor'), ('s', 'FDAPI platform', 'engine')], [
        ('a', 'start', 'Contract is paused', ''), ('a', 'human', 'Suspends the tenant', 'W2'), ('b', 'human', 'Reviews the logs and usage before the end', 'W10'),
        ('a', 'human', 'Offboards the tenant after confirmation', 'W2'), ('s', 'end', 'Face records and keys deleted', 'W2')],
       uses=['W2', 'W10'], scenario="ABC's trial pauses in March; ABC reviews its logs in April; the agreement ends in May and the data is deleted.")

    # ------------------------------------------------------------ fixed-template decisions now that views exist
    m.set_empty('M005', 'workflows', 'na', reason='the live-person check runs inside the recognition flows W6 and W7.')
    m.set_empty('M011', 'workflows', 'na', reason='delivery set-up is a project activity, not a product flow.')
    m.set_empty('M012', 'workflows', 'na', reason='non-functional requirements describe qualities, not flows.')
    m.add_issue({'id': 'OI-008', 'priority': 'Medium', 'description': 'The Phase 2 web application screens, their workflows and wireframes are not drawn yet; the admin-console wireframes follow after the information architecture is reviewed (AI-003).',
                 'owner': 'Deepmindz presales', 'session': '03'})
    m.set_empty('M010', 'workflows', 'tbc', reason='Phase 2 flows are not yet drawn', oi='OI-008')
    m.set_empty('M010', 'screens', 'tbc', reason='Phase 2 web screens are not yet designed', oi='OI-008')
    m.set_empty('document', 'overall_ia', 'na', reason='each workflow names its console screens; workflows are not grouped per information architecture in this version.')
    m.resolve_issue('OI-006', session='03', resolution='API-triggered workflows W1 to W12 and integrated workflows IBW1 and IBW2 drawn with swimlanes.')
    m.resolve_issue('OI-007', session='03', resolution='System Overview (V02 to V04), landscape V01 and the two admin information architectures V05 and V06 drawn; Phase 2 screens and wireframes continue as OI-008.')
    m.close_action_item('AI-004', session='03', outcome='Information architecture of the Platform Super Admin and Tenant Admin (V05, V06) and the workflows (W1 to W12, IBW1, IBW2) drawn.')
    m.bump_version('03', 'Feature list approved. Added: functional landscape V01, System Overview V02 to V04, information architecture of the Platform Super Admin (V05) and Tenant Admin (V06), '
                         'API-triggered workflows W1 to W12 and integrated workflows IBW1 to IBW4 with swimlanes; the queries are also offered as a spreadsheet with a response column.', date=S3)
