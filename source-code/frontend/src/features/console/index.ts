/**
 * @file     src/features/console/index.ts
 * @module   Console
 * @description
 *   Public exports of the console feature.
 *   In plain words: the layout route, the coming-soon page and the menu items.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/console/index.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-12
 */
export { ComingSoonPage } from './components/ComingSoonPage';
export { ConsoleLayoutRoute } from './components/ConsoleLayoutRoute';
export { NAV_ITEMS, navFor } from './constants/consoleNav';
export type { NavItem } from './constants/consoleNav';
