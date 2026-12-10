/**
 * @file     tests/e2e/platform-models.spec.ts
 * @module   Platform models and parameters
 * @description
 *   Browser tests of the Models and Parameters page of the platform console.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-12
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const VIEW = {
  mode: 'real',
  models: [
    { role: 'Finds the face and its five landmark points', name: 'YuNet', file: 'face_detection_yunet_2023mar.onnx', version: '2023 March', licence: 'MIT', source: 'OpenCV Zoo', sha256: '8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4' },
    { role: 'Makes the face template', name: 'AuraFace-v1 (glintr100)', file: 'glintr100.onnx', version: 'auraface-v1-r100-512d', licence: 'Apache-2.0', source: 'fal / AuraFace-v1', sha256: 'a7933ea5330113b01c9b60351d8f4c33003f145d8470ac5f0e52ee2effe25c60' },
  ],
  groups: [{ title: 'Match', items: [{ name: 'Default match threshold', value: 0.42, meaning: 'Cosine similarity at or above this counts as the same person.' }] }],
  note: 'These are the platform defaults.',
};

test.describe('Platform models and parameters', () => {
  test('TC-PLT05-001-J33: a platform administrator reads the models and the parameters', async ({ page }) => {
    // @tc TC-PLT05-001-J33
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/platform/models', (route) => route.fulfill(json(200, VIEW)));
    await page.goto('/platform/models');
    await expect(page.getByRole('heading', { name: 'Models and Parameters', level: 1 })).toBeVisible();
    await expect(page.getByTestId('mode-text')).toContainText('Real models');
    await expect(page.getByTestId('model-row')).toHaveCount(2);
    await expect(page.getByTestId('model-row').first()).toContainText('YuNet');
    await expect(page.getByTestId('parameter-row').first()).toContainText('0.42');
    await expect(page.getByRole('link', { name: 'Models and Parameters' })).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/platform-models-j33-page.png', fullPage: true });
  });

  test('TC-PLT05-001-E33: a refused read shows a plain line and no table', async ({ page }) => {
    // @tc TC-PLT05-001-E33
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/platform/models', (route) => route.fulfill(json(500, { error: { code: 'X' } })));
    await page.goto('/platform/models');
    await expect(page.getByTestId('load-failed')).toBeVisible();
    await expect(page.getByTestId('model-row')).toHaveCount(0);
  });
});
