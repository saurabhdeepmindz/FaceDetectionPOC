/**
 * @file     stories/console/SecretShownOnce.stories.tsx
 * @module   Front-end shared pieces
 * @description
 *   Example states of SecretShownOnce for a component gallery (Storybook format, no package needed to read it).
 *   In plain words: the dialog as it looks when a new API key has just been made.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/stories/console/SecretShownOnce.stories.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-013
 * @subtask  ST-SEC01-013-FE-01
 */
import { SecretShownOnce } from '../../src/components/console/SecretShownOnce';

// A made-up value for the picture. It is not a real key.
const EXAMPLE = 'fdk_example_AAAAAAAA.BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB';

export default { title: 'Console/SecretShownOnce', component: SecretShownOnce };

export const NewApiKey = () => <SecretShownOnce secret={EXAMPLE} onClose={() => {}} />;

export const NewApiKeyWithLabel = () => <SecretShownOnce secret={EXAMPLE} label="terminal key" onClose={() => {}} />;
