/**
 * @file     src/app/(public)/forgot-password/page.tsx
 * @module   Sign-in
 * @description
 *   Person asks for a password or app reset on the forgot-password page.
 *   In plain words: the public page the Forgot password and I cannot use my app links open; `?kind=second_factor` starts at the app choice.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-01
 * @contract C-LGN01-10
 */
'use client';

import { useRouter, useSearchParams } from 'next/navigation';
import { Suspense } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { PublicShell } from '../../../components/layout/PublicShell';
import { ForgotPasswordRoute } from '../../../features/auth/components/ForgotPasswordRoute';
import { isResetKind } from '../../../features/auth/schemas/resetRequestSchema';

function Forgot() {
  const router = useRouter();
  const asked = useSearchParams().get('kind');
  return <ForgotPasswordRoute onBack={() => router.push(ROUTES.login)} initialKind={isResetKind(asked) ? asked : undefined} />;
}

/**
 * @class page
 * @story US-LGN01-020
 * @subtask ST-LGN01-020-FE-01
 * In plain words: the public page of the reset request inside the public shell; Back to sign in returns to the login page.
 */
export default function ForgotPasswordPage() {
  return (
    <PublicShell>
      <Suspense>
        <Forgot />
      </Suspense>
    </PublicShell>
  );
}
