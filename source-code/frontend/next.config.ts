/**
 * @file     next.config.ts
 * @module   Front-end shared pieces
 * @description
 *   Console configuration: sends the project security headers on every page; no-store on pages other than static files; passes `/admin/v1/*` to the API origin (`ADMIN_API_ORIGIN`).
 *   In plain words: the console tells browsers how to treat its pages; the nonce content policy is added by `src/proxy.ts`.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/next.config.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-021
 * @subtask  ST-SEC01-021-FE-01
 */
import type { NextConfig } from 'next';

import { buildApiRewrites } from './src/lib/api-rewrites';
import { buildSecurityHeaders } from './src/lib/security-headers';

const API_ORIGIN = process.env.ADMIN_API_ORIGIN ?? 'http://127.0.0.1:8000';
const PAGES = '/((?!_next/static|_next/image|favicon.ico).*)';

const nextConfig: NextConfig = {
  poweredByHeader: false,
  output: 'standalone', // a small self-contained server for the container image (frontend/Dockerfile)
  async rewrites() {
    return buildApiRewrites(API_ORIGIN);
  },
  async headers() {
    return [
      { source: '/:path*', headers: buildSecurityHeaders() },
      { source: PAGES, headers: [{ key: 'Cache-Control', value: 'no-store' }] },
    ];
  },
};

export default nextConfig;
