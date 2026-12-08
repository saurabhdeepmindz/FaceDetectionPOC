/**
 * @file     src/components/layout/ConsoleShell/ConsoleShell.tsx
 * @module   Layout
 * @description
 *   The console frame: side menu, top bar and the page.
 *   In plain words: `render` shows the brand, the menu of the role with the open page marked, the top bar with the workspace and Sign out, and the page in the content area.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/components/layout/ConsoleShell/ConsoleShell.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-11
 * @contract C-LGN01-05
 */
import { useState } from 'react';
import type { ReactNode } from 'react';

import type { AuthRole } from '../../../features/auth/types/auth.types';
import { WORKSPACE_LABEL, navFor } from '../../../features/console/constants/consoleNav';

export interface ConsoleShellProps {
  /** The role the screen state holds; null while it is not known (the menu is then empty, the server still decides). */
  role: AuthRole | null;
  /** The address of the open page. */
  path: string;
  onSignOut: () => void;
  children: ReactNode;
}

/**
 * @class ConsoleShell
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-11
 * @contract C-LGN01-05
 * In plain words: `app` grid with the `side` menu (brand, workspace label, the items of the role, the open one marked with aria-current) and the `main` area (top bar with the workspace
 * and a Sign out button, then the page). The menu button opens and closes the side menu on a narrow screen.
 */
export function ConsoleShell({ role, path, onSignOut, children }: ConsoleShellProps) {
  const [open, setOpen] = useState(false);
  const items = navFor(role);
  const workspace = role ? WORKSPACE_LABEL[role] : 'Workspace';
  return (
    <div className="app" data-testid="console-shell">
      <aside className={`side${open ? ' open' : ''}`} id="side" data-testid="console-side">
        <a className="brand" href="/">
          <span className="logo" aria-hidden="true">FD</span>
          <span>
            <b>FaceDetectAPI</b>
            <small>Administration console</small>
          </span>
        </a>
        <nav className="nav" aria-label={`${workspace} navigation`}>
          <div className="nav-label">{workspace}</div>
          {items.map((item) => (
            <a key={item.id} className={`nav-item${item.href === path ? ' active' : ''}`} href={item.href} aria-current={item.href === path ? 'page' : undefined}>
              <span>{item.label}</span>
            </a>
          ))}
        </nav>
      </aside>
      <div className="main">
        <header className="topbar" data-testid="console-topbar">
          <button className="btn btn-text menu-btn" type="button" aria-label="Open menu" aria-expanded={open} onClick={() => setOpen((v) => !v)}>
            Menu
          </button>
          <div className="ctx fixed" data-testid="console-workspace">
            <small>Workspace</small>
            <b>{workspace}</b>
          </div>
          <button className="btn btn-outline sm" type="button" onClick={onSignOut}>
            Sign out
          </button>
        </header>
        <main id="main" className="content" data-testid="console-content">
          {children}
        </main>
      </div>
    </div>
  );
}
