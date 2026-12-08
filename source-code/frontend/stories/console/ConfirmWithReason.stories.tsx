/**
 * @file     stories/console/ConfirmWithReason.stories.tsx
 * @module   Front-end shared pieces
 * @description
 *   Example states of ConfirmWithReason for a component gallery (Storybook format, no package needed to read it).
 *   In plain words: the dialog as it looks for a restricted action, and when the server refuses.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/stories/console/ConfirmWithReason.stories.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-010
 * @subtask  ST-SEC01-010-FE-01
 */
import { ConfirmWithReason } from '../../src/components/console/ConfirmWithReason';
import { ApiError } from '../../src/lib/api-error';

export default { title: 'Console/ConfirmWithReason', component: ConfirmWithReason };

export const RemoveUser = () => (
  <ConfirmWithReason title="Remove this user" confirmLabel="Remove" onConfirm={async () => {}} onCancel={() => {}} />
);

export const ServerRefuses = () => (
  <ConfirmWithReason
    title="Remove this user"
    onConfirm={async () => {
      throw new ApiError(409, 'CONFLICT', 'The user was changed by someone else.', 'Reload the page and try again.');
    }}
    onCancel={() => {}}
  />
);
