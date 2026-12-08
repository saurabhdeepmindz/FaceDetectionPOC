/**
 * @file     src/features/auth/components/QrCodeImage/QrCodeImage.tsx
 * @module   Sign-in
 * @description
 *   Draws the set-up address as a QR picture here.
 *   In plain words: `render` makes an svg picture of the address with a local encoder; no outside call, and the address is not in the page text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/QrCodeImage/QrCodeImage.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-04
 * @contract C-LGN01-08
 * @owasp   A02 AC-SEC-LGN-01-08
 */
import qrcode from 'qrcode-generator';

export interface QrCodeImageProps {
  /** The otpauth address to draw. */
  value: string;
}

const QUIET = 4;
const LABEL = 'Set-up code for your authenticator app';

/** The dark modules of the address as one svg path of unit squares (empty when the address cannot be drawn). */
export function qrPath(value: string): { path: string; size: number } {
  const code = qrcode(0, 'M');
  code.addData(value);
  code.make();
  const count = code.getModuleCount();
  let path = '';
  for (let row = 0; row < count; row += 1) {
    for (let col = 0; col < count; col += 1) {
      if (code.isDark(row, col)) path += `M${col + QUIET} ${row + QUIET}h1v1h-1z`;
    }
  }
  return { path, size: count + QUIET * 2 };
}

/**
 * @class QrCodeImage
 * @story US-LGN01-019
 * @subtask ST-LGN01-019-FE-04
 * @owasp A02 AC-SEC-LGN-01-08
 * In plain words: `render` shows an svg (role image, one label) with a white quiet zone; the address is drawn, never printed, and nothing is sent anywhere. An address that cannot be drawn shows nothing.
 */
export function QrCodeImage({ value }: QrCodeImageProps) {
  let drawn: { path: string; size: number };
  try {
    drawn = qrPath(value);
  } catch {
    return null;
  }
  return (
    <svg
      role="img"
      aria-label={LABEL}
      data-testid="qr-image"
      viewBox={`0 0 ${drawn.size} ${drawn.size}`}
      width={176}
      height={176}
      shapeRendering="crispEdges"
      style={{ display: 'block', margin: '0 auto', border: '1px solid var(--stroke-200)', borderRadius: 'var(--radius-md)', background: '#fff' }}
    >
      <rect width={drawn.size} height={drawn.size} fill="#fff" />
      <path d={drawn.path} fill="#000" />
    </svg>
  );
}
