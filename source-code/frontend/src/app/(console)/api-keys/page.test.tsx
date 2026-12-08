/**
 * @file     src/app/(console)/api-keys/page.test.tsx
 * @module   ApiKeys
 * @description
 *   Tests of the API keys page file.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-06
 * @contract C-TEN05-01
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }) }));
vi.mock('../../../features/api-keys', () => ({
  API_KEYS_PATH: '/api-keys',
  KeysRoute: ({ onSessionEnded }: { onSessionEnded: () => void }) => <button data-testid="route" onClick={onSessionEnded} />,
}));

import ApiKeysScreen from './page';

describe('API keys page file', () => {
  it('shows the route (TC-TEN05-001-J25)', () => {
    expect(render(<ApiKeysScreen />).getByTestId('route')).toBeTruthy();
  });

  it('an ended session returns to this page (TC-TEN05-001-E25)', () => {
    render(<ApiKeysScreen />).getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/session-ended?return_to=' + encodeURIComponent('/api-keys'));
  });
});
