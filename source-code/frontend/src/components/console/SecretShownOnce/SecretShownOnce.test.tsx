/**
 * @file     src/components/console/SecretShownOnce/SecretShownOnce.test.tsx
 * @module   Front-end shared pieces
 * @description
 *   Unit tests of SecretShownOnce: shown once, copy button, dropped on close, never stored.
 *   In plain words: the secret appears once and is gone from the page and from every storage after closing.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-013
 * @subtask  ST-SEC01-013-FE-01
 */
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { SecretShownOnce } from './SecretShownOnce';

const SHOWN_VALUE = 'fdk_live_Zk3p9Qv2.Xr7TnW4aLm8Yb1Dc5HsJe6Uo0VgNi';

afterEach(() => {
  vi.restoreAllMocks();
  window.localStorage.clear();
  window.sessionStorage.clear();
});

describe('SecretShownOnce', () => {
  it('shows the secret once, in a dialog that says it cannot be shown again', () => {
    render(<SecretShownOnce secret={SHOWN_VALUE} onClose={() => {}} />);
    expect(screen.getByRole('dialog')).toBeTruthy();
    expect(screen.getByTestId('secret-value').textContent).toBe(SHOWN_VALUE);
    expect(screen.getByRole('dialog').textContent).toContain('only time it is shown');
  });

  it('copies the value to the clipboard and says so', async () => {
    const user = userEvent.setup();
    const write = vi.spyOn(navigator.clipboard, 'writeText');
    render(<SecretShownOnce secret={SHOWN_VALUE} onClose={() => {}} />);
    await user.click(screen.getByTestId('secret-copy'));
    expect(write).toHaveBeenCalledWith(SHOWN_VALUE);
    expect(screen.getByTestId('secret-copy-status').textContent).toContain('Copied');
  });

  it('says so when the copy fails, and still shows the value', async () => {
    const user = userEvent.setup();
    vi.spyOn(navigator.clipboard, 'writeText').mockRejectedValue(new Error('denied'));
    render(<SecretShownOnce secret={SHOWN_VALUE} onClose={() => {}} />);
    await user.click(screen.getByTestId('secret-copy'));
    expect(screen.getByTestId('secret-copy-status').textContent).toContain('by hand');
    expect(screen.getByTestId('secret-value').textContent).toBe(SHOWN_VALUE);
  });

  it('drops the value when closed: nothing of it stays on the page', async () => {
    const user = userEvent.setup();
    const onClose = vi.fn();
    const { container } = render(<SecretShownOnce secret={SHOWN_VALUE} onClose={onClose} />);
    await user.click(screen.getByTestId('secret-close'));
    expect(onClose).toHaveBeenCalledTimes(1);
    expect(screen.queryByTestId('secret-shown-once')).toBeNull();
    expect(container.textContent).not.toContain(SHOWN_VALUE);
    expect(document.body.innerHTML).not.toContain(SHOWN_VALUE);
  });

  it('does not show the value again when the parent passes the same prop after closing', async () => {
    const user = userEvent.setup();
    const { rerender, container } = render(<SecretShownOnce secret={SHOWN_VALUE} onClose={() => {}} />);
    await user.click(screen.getByTestId('secret-close'));
    rerender(<SecretShownOnce secret={SHOWN_VALUE} onClose={() => {}} />);
    expect(container.textContent).toBe('');
  });

  it('never writes the value to storage, a cookie or the address', async () => {
    const user = userEvent.setup();
    const setLocal = vi.spyOn(Storage.prototype, 'setItem');
    render(<SecretShownOnce secret={SHOWN_VALUE} onClose={() => {}} />);
    await user.click(screen.getByTestId('secret-copy'));
    await user.click(screen.getByTestId('secret-close'));
    expect(setLocal).not.toHaveBeenCalled();
    expect(window.localStorage.length + window.sessionStorage.length).toBe(0);
    expect(document.cookie).not.toContain('fdk_live');
    expect(window.location.href).not.toContain('fdk_live');
  });

  it('shows markup in the label as text, not as elements', () => {
    const { container } = render(<SecretShownOnce secret={SHOWN_VALUE} label={'<img src=x onerror=alert(1)>'} onClose={() => {}} />);
    expect(container.querySelector('img')).toBeNull();
    expect(container.textContent).toContain('<img src=x onerror=alert(1)>');
  });

  it('the source has no storage, cookie or raw HTML call', () => {
    const source = readFileSync(resolve(process.cwd(), 'src/components/console/SecretShownOnce/SecretShownOnce.tsx'), 'utf8')
      .split('\n')
      .filter((line) => !/^\s*(\*|\/\/|\/\*)/.test(line))
      .join('\n');
    for (const banned of ['localStorage', 'sessionStorage', 'document.cookie', 'indexedDB', 'dangerouslySetInnerHTML', 'innerHTML']) {
      expect(source).not.toContain(banned);
    }
  });
});
