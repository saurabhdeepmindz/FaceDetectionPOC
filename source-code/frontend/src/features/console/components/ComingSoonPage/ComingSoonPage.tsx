/**
 * @file     src/features/console/components/ComingSoonPage/ComingSoonPage.tsx
 * @module   Console
 * @description
 *   The page of a menu item whose screens are built in a later release.
 *   In plain words: `render` shows the page title and one plain sentence that it is not built yet; it shows no data.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/console/components/ComingSoonPage/ComingSoonPage.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-12
 */
import { Alert } from '../../../../components/ui/Alert';

export interface ComingSoonPageProps {
  title: string;
}

/**
 * @class ComingSoonPage
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-12
 * In plain words: `render` shows the title and "This page is built in a later release"; nothing is fetched and no figure is shown.
 */
export function ComingSoonPage({ title }: ComingSoonPageProps) {
  return (
    <section data-testid="coming-soon">
      <h1>{title}</h1>
      <Alert kind="info" title="This page is built in a later release">
        The menu item is here so the whole console can be walked through; its screens follow in their own releases.
      </Alert>
    </section>
  );
}
