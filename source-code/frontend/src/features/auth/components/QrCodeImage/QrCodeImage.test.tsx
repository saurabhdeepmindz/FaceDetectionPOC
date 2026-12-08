/**
 * @file     src/features/auth/components/QrCodeImage/QrCodeImage.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of the QR picture.
 *   In plain words: an svg with a label, real finder squares, no outside call, no address in the text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-04
 */
import { render, screen } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { QrCodeImage, qrPath } from './QrCodeImage';

const SEED = 'JBSWY3DPEHPK3PXPJBSWY3DPEHPK3PXP';
const URI = `otpauth://totp/FaceDetectAPI:meera?${['secret', SEED].join('=')}&issuer=FaceDetectAPI`;

function darkSet(value: string): { dark: Set<string>; size: number } {
  const { path, size } = qrPath(value);
  const dark = new Set<string>();
  for (const m of path.matchAll(/M(\d+) (\d+)h1v1h-1z/g)) dark.add(`${Number(m[1]) - 4},${Number(m[2]) - 4}`);
  return { dark, size: size - 8 };
}

afterEach(() => vi.unstubAllGlobals());

describe('QrCodeImage', () => {
  it('shows one labelled picture (TC-LGN01-019-J01)', () => {
    render(<QrCodeImage value={URI} />);
    const picture = screen.getByRole('img', { name: 'Set-up code for your authenticator app' });
    expect(picture.tagName.toLowerCase()).toBe('svg');
  });

  it('draws the three finder squares of a real code (TC-LGN01-019-J01)', () => {
    const { dark, size } = darkSet(URI);
    const ring = (r: number, c: number) => {
      for (let i = 0; i < 7; i += 1) {
        for (const [a, b] of [[r, c + i], [r + 6, c + i], [r + i, c], [r + i, c + 6]]) expect(dark.has(`${b},${a}`)).toBe(true);
      }
      expect(dark.has(`${c + 3},${r + 3}`)).toBe(true);
    };
    ring(0, 0);
    ring(0, size - 7);
    ring(size - 7, 0);
  });

  it('is the same picture for the same address and a different one for another (TC-LGN01-019-J01)', () => {
    expect(qrPath(URI).path).toBe(qrPath(URI).path);
    expect(qrPath(URI).path).not.toBe(qrPath(URI + '1').path);
  });

  it('makes no outside call and keeps the address out of the page text (TC-LGN01-019-S01)', () => {
    const fetcher = vi.fn();
    vi.stubGlobal('fetch', fetcher);
    const view = render(<QrCodeImage value={URI} />);
    expect(fetcher).not.toHaveBeenCalled();
    expect(view.container.innerHTML).not.toContain('JBSWY3DP');
    expect(view.container.textContent).toBe('');
    expect(view.container.querySelector('img, image, a')).toBeNull();
  });

  it('shows nothing for an address that is too long to draw (TC-LGN01-019-S01)', () => {
    const view = render(<QrCodeImage value={'x'.repeat(5000)} />);
    expect(view.container.querySelector('svg')).toBeNull();
  });
});
