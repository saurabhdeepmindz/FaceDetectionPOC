/**
 * @file     tests/e2e/photo-upload.spec.ts
 * @module   Photo upload
 * @description
 *   Browser tests of the Employee Photo Upload page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005, US-TEN03-008
 * @subtask  ST-TEN03-005-FE-07
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ID = '11111111-1111-4111-8111-111111111111';
const GROUPS = { items: [{ site_id: 'grp_main', name: 'Main gate', state: 'active', employee_count: 2 }, { site_id: 'grp_off', name: 'Annex', state: 'deactivated', employee_count: 0 }] };
const stubGroups = (page: Page, body: unknown = GROUPS) => page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, body)));
const JPEG = { name: 'face.jpg', mimeType: 'image/jpeg', buffer: Buffer.from([0xff, 0xd8, 0xff, 0xe0, 1, 2, 3, 4]) };
const failure = (status: number, code: string, hint: string) => json(status, { request_id: 'r', outcome: 'error', data: null, error: { code, message: 'x', hint } });
const person = { id: ID, employee_id: 'E-2001', name: 'Dev Patel', group_id: 'grp_main', group_name: 'Main gate', active: true, has_face_data: true, custom_details: 'Day shift', version: 'v1' };

async function fill(page: Page, photo: typeof JPEG | { name: string; mimeType: string; buffer: Buffer } = JPEG) {
  await page.getByLabel(/^Employee ID/).fill('E-2001');
  await page.getByLabel(/^Name/).fill('Dev Patel');
  await page.getByLabel(/^Group/).selectOption('grp_main');
  await page.getByLabel(/^Custom details/).fill('Day shift');
  await page.getByLabel(/^Photo/).setInputFiles(photo);
}

test.describe('Employee Photo Upload', () => {
  test('TC-TEN03-005-J30: an administrator enrols one person; the call carries the photo as plain base64 and an Idempotency-Key', async ({ page }) => {
    // @tc TC-TEN03-005-J30
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    let sent: { body: Record<string, unknown>; key: string | undefined } | null = null;
    await page.route('**/admin/v1/employees', (route) => {
      sent = { body: route.request().postDataJSON(), key: route.request().headers()['idempotency-key'] };
      return route.fulfill(json(201, person));
    });
    await page.goto('/photo-upload');
    await expect(page.getByRole('heading', { name: 'Employee Photo Upload', level: 1 })).toBeVisible();
    await expect(page.getByLabel(/^Group/).locator('option')).toHaveText(['Choose a group', 'Main gate']);
    await page.screenshot({ path: 'tests/screenshots/photo-upload-j30-form.png' });
    await fill(page);
    await page.getByRole('button', { name: 'Enrol employee' }).click();
    await expect(page.getByTestId('enrolled')).toContainText('Dev Patel');
    await expect(page.getByRole('link', { name: 'Open the Employee List' })).toHaveAttribute('href', '/employees');
    expect(sent!.body).toEqual({ employee_id: 'E-2001', name: 'Dev Patel', group_id: 'grp_main', custom_details: 'Day shift', image: Buffer.from(JPEG.buffer).toString('base64') });
    expect(sent!.key).toMatch(/^photo-/);
    await page.screenshot({ path: 'tests/screenshots/photo-upload-j30-done.png' });
  });

  test('TC-TEN03-008-J31: a viewer reads a note and sees no form', async ({ page }) => {
    // @tc TC-TEN03-008-J31
    await asRole(page, 'tenant_viewer');
    await page.goto('/photo-upload');
    await expect(page.getByText(/Only a tenant administrator can add people/)).toBeVisible();
    await expect(page.getByTestId('enrol-form')).toHaveCount(0);
    await expect(page.getByRole('link', { name: 'Open the Employee List' })).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/photo-upload-j31-viewer.png' });
  });

  test('TC-TEN03-005-J32: a refused photo shows the code and hint and keeps the details', async ({ page }) => {
    // @tc TC-TEN03-005-J32
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route('**/admin/v1/employees', (route) => route.fulfill(failure(422, 'FACE_TOO_SMALL', 'Move closer and take the photo again.')));
    await page.goto('/photo-upload');
    await fill(page);
    await page.getByRole('button', { name: 'Enrol employee' }).click();
    await expect(page.getByTestId('enrol-photo_refused')).toContainText('Nothing was saved');
    await expect(page.getByTestId('refusal-detail')).toContainText('FACE_TOO_SMALL');
    await expect(page.getByTestId('refusal-detail')).toContainText('Move closer');
    await expect(page.getByLabel(/^Employee ID/)).toHaveValue('E-2001');
    await expect(page.getByLabel(/^Name/)).toHaveValue('Dev Patel');
    await page.screenshot({ path: 'tests/screenshots/photo-upload-j32-refused.png' });
  });

  test('TC-TEN03-005-J33: a file that is not a picture is refused on the page and nothing is sent', async ({ page }) => {
    // @tc TC-TEN03-005-J33
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    let calls = 0;
    await page.route('**/admin/v1/employees', (route) => {
      calls += 1;
      return route.fulfill(json(201, person));
    });
    await page.goto('/photo-upload');
    await fill(page, { name: 'face.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('this is text, not a picture') });
    await page.getByRole('button', { name: 'Enrol employee' }).click();
    await expect(page.getByText('This file is not a JPEG or PNG picture.')).toBeVisible();
    expect(calls).toBe(0);
  });

  test('TC-TEN03-005-J34: a duplicate employee ID and an unavailable photo check each give their own message', async ({ page }) => {
    // @tc TC-TEN03-005-J34
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    let n = 0;
    await page.route('**/admin/v1/employees', (route) => route.fulfill((n += 1) === 1 ? failure(409, 'CONFLICT', 'duplicate_id') : failure(503, 'SERVICE_UNAVAILABLE', '')));
    await page.goto('/photo-upload');
    await fill(page);
    await page.getByRole('button', { name: 'Enrol employee' }).click();
    await expect(page.getByTestId('enrol-duplicate')).toContainText('already exists in this group');
    await page.getByLabel(/^Photo/).setInputFiles(JPEG);
    await page.getByRole('button', { name: 'Enrol employee' }).click();
    await expect(page.getByTestId('enrol-unavailable')).toContainText('not available right now');
  });

  test('TC-TEN03-005-J35: with no active group the page says so and shows no form', async ({ page }) => {
    // @tc TC-TEN03-005-J35
    await asRole(page, 'tenant_admin');
    await stubGroups(page, { items: [{ site_id: 'grp_off', name: 'Annex', state: 'deactivated', employee_count: 0 }] });
    await page.goto('/photo-upload');
    await expect(page.getByTestId('no-groups')).toContainText('Add one in Sites and Groups');
    await expect(page.getByTestId('enrol-form')).toHaveCount(0);
  });

  test('TC-TEN03-005-E31: an ended session opens the Session ended page', async ({ page }) => {
    // @tc TC-TEN03-005-E31
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(401, { error: { code: 'UNAUTHORIZED' } })));
    await page.goto('/photo-upload');
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fphoto-upload/);
  });
});

const JOB_ID = '33333333-3333-4333-8333-333333333333';
const job = (state: string, processed: number, rows: unknown[] = []) => ({ job_id: JOB_ID, state, total: 3, processed, accepted: processed, refused: 0, rows });
const LIST = { name: 'list.csv', mimeType: 'text/csv', buffer: Buffer.from(['employee_id,name,group', 'E-1,Asha Rao,Main gate', 'E-2,Bilal Khan,Main gate', 'E-3,Chitra Menon,Main gate'].join('\n')) };
const photoFile = (id: string) => ({ name: `${id}.jpg`, mimeType: 'image/jpeg', buffer: Buffer.from([0xff, 0xd8, 0xff, 0xe0, 1, 2, 3, 4]) });
const REPORT_ROWS = [
  { row_no: 1, employee_id: 'E-1', name: 'Asha Rao', result: 'accepted', reason_code: null, hint: null },
  { row_no: 2, employee_id: 'E-2', name: 'Bilal Khan', result: 'refused', reason_code: 'FACE_TOO_SMALL', hint: 'Move closer and take the photo again.' },
  { row_no: 3, employee_id: 'E-3', name: 'Chitra Menon', result: 'accepted', reason_code: null, hint: null },
];

test.describe('Employee Photo Upload - Many employees', () => {
  test('TC-TEN03-006-J40: photos and a list start one upload; the page follows it and shows the report', async ({ page }) => {
    // @tc TC-TEN03-006-J40
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    let sent: { body: Record<string, unknown>; key: string | undefined } | null = null;
    await page.route('**/admin/v1/bulk-uploads', (route) => {
      sent = { body: route.request().postDataJSON(), key: route.request().headers()['idempotency-key'] };
      return route.fulfill(json(201, job('queued', 0)));
    });
    let reads = 0;
    await page.route(`**/admin/v1/bulk-uploads/${JOB_ID}`, (route) => {
      reads += 1;
      return route.fulfill(json(200, reads < 2 ? job('running', 1) : job('done', 3, REPORT_ROWS)));
    });
    await page.goto('/photo-upload');
    await page.getByRole('tab', { name: 'Many employees' }).click();
    await expect(page.getByText('Photos plus a list of employee ID, name and group')).toBeVisible();
    await page.getByLabel(/^Photos/).setInputFiles([photoFile('E-1'), photoFile('E-2'), photoFile('E-3')]);
    await page.getByLabel(/^List/).setInputFiles(LIST);
    await expect(page.getByTestId('photo-count')).toHaveText('3 photos chosen');
    await page.screenshot({ path: 'tests/screenshots/photo-upload-j40-chosen.png' });
    await page.getByRole('button', { name: 'Start upload' }).click();
    await expect(page.getByRole('heading', { name: 'Bulk upload - 3 photos' })).toBeVisible();
    await expect(page.getByTestId('job-state')).toHaveText('Finished', { timeout: 15000 });
    await expect(page.getByTestId('job-counts')).toHaveText('3 of 3 checked - 3 accepted - 0 refused');
    await expect(page.getByTestId('report-row')).toHaveCount(3);
    await expect(page.getByTestId('report-row').nth(1)).toContainText('Refused');
    await expect(page.getByTestId('report-row').nth(1)).toContainText('FACE_TOO_SMALL');
    await expect(page.getByTestId('report-row').nth(1)).toContainText('Move closer');
    expect(page.url()).toContain(`?job=${JOB_ID}`);
    expect(sent!.key).toMatch(/^photo-/);
    expect(sent!.body.list_csv).toBe(LIST.buffer.toString());
    expect((sent!.body.photos as { name: string }[]).map((p) => p.name)).toEqual(['E-1.jpg', 'E-2.jpg', 'E-3.jpg']);
    await page.screenshot({ path: 'tests/screenshots/photo-upload-j40-report.png' });
  });

  test('TC-TEN03-007-J41: an upload opened again from its address shows its report', async ({ page }) => {
    // @tc TC-TEN03-007-J41
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route(`**/admin/v1/bulk-uploads/${JOB_ID}`, (route) => route.fulfill(json(200, job('done', 3, REPORT_ROWS))));
    await page.goto(`/photo-upload?job=${JOB_ID}`);
    await expect(page.getByRole('tab', { name: 'Many employees' })).toHaveAttribute('aria-selected', 'true');
    await expect(page.getByTestId('report-row')).toHaveCount(3);
    await expect(page.getByRole('button', { name: 'Start another upload' })).toBeVisible();
  });

  test('TC-TEN03-007-J42: an unknown upload says it was not found', async ({ page }) => {
    // @tc TC-TEN03-007-J42
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route(`**/admin/v1/bulk-uploads/${JOB_ID}`, (route) => route.fulfill(failure(404, 'UPLOAD_JOB_NOT_FOUND', '')));
    await page.goto(`/photo-upload?job=${JOB_ID}`);
    await expect(page.getByTestId('job-not-found')).toContainText('This upload was not found.');
  });

  test('TC-TEN03-006-J43: more than 500 photos is told on the page and nothing is sent', async ({ page }) => {
    // @tc TC-TEN03-006-J43
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    let calls = 0;
    await page.route('**/admin/v1/bulk-uploads', (route) => {
      calls += 1;
      return route.fulfill(json(201, job('queued', 0)));
    });
    await page.goto('/photo-upload');
    await page.getByRole('tab', { name: 'Many employees' }).click();
    await page.getByLabel(/^Photos/).setInputFiles(Array.from({ length: 501 }, (_, i) => ({ name: `E-${i}.jpg`, mimeType: 'image/jpeg', buffer: Buffer.from([0xff, 0xd8, 0xff, 1]) })));
    await page.getByLabel(/^List/).setInputFiles(LIST);
    await page.getByRole('button', { name: 'Start upload' }).click();
    await expect(page.getByTestId('bulk-too_many')).toContainText('Too many photos for one upload: 501 chosen');
    expect(calls).toBe(0);
    await page.screenshot({ path: 'tests/screenshots/photo-upload-j43-too-many.png' });
  });

  test('TC-TEN03-006-J44: a file that is not a picture, and a refusal of the server, each give their own message', async ({ page }) => {
    // @tc TC-TEN03-006-J44
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route('**/admin/v1/bulk-uploads', (route) => route.fulfill(failure(400, 'TOO_MANY_PHOTOS', '')));
    await page.goto('/photo-upload');
    await page.getByRole('tab', { name: 'Many employees' }).click();
    await page.getByLabel(/^Photos/).setInputFiles([{ name: 'E-1.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('not a picture') }]);
    await page.getByLabel(/^List/).setInputFiles(LIST);
    await page.getByRole('button', { name: 'Start upload' }).click();
    await expect(page.getByTestId('bulk-not_photos')).toContainText('not JPEG or PNG');
    await page.getByLabel(/^Photos/).setInputFiles([photoFile('E-1')]);
    await page.getByRole('button', { name: 'Start upload' }).click();
    await expect(page.getByTestId('bulk-too_many')).toContainText('500 at most');
  });

  test('TC-TEN03-007-E41: an ended session while following opens the Session ended page', async ({ page }) => {
    // @tc TC-TEN03-007-E41
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route(`**/admin/v1/bulk-uploads/${JOB_ID}`, (route) => route.fulfill(json(401, { error: { code: 'UNAUTHORIZED' } })));
    await page.goto(`/photo-upload?job=${JOB_ID}`);
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fphoto-upload/);
  });
});
