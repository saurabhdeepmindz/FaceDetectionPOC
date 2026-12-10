/**
 * @file     src/features/console/constants/consoleNav.ts
 * @module   Console
 * @description
 *   The menu items of each role.
 *   In plain words: `navFor(role)` gives the side-menu items the role may see, in the order of the high-fidelity pages; the server still decides every page and action.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/console/constants/consoleNav.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-10
 */
import type { AuthRole } from '../../auth/types/auth.types';

export interface NavItem {
  id: string;
  label: string;
  href: string;
  /** Roles that see the item. */
  roles: readonly AuthRole[];
}

const PLATFORM: readonly AuthRole[] = ['platform_super_admin', 'platform_support'];
const TENANT: readonly AuthRole[] = ['tenant_admin', 'tenant_viewer'];

/** The workspace label of each role (the HF "Workspace" chip). */
export const WORKSPACE_LABEL: Record<AuthRole, string> = {
  platform_super_admin: 'Platform Super Admin',
  platform_support: 'Platform Support',
  tenant_admin: 'Tenant Administrator',
  tenant_viewer: 'Tenant Viewer',
};

/** Items from the high-fidelity IA: platform side (HF-PLT) then tenant side (HF-TEN). The create-tenant page keeps its own address. */
export const NAV_ITEMS: readonly NavItem[] = [
  {
    id: 'platform-overview',
    label: 'Platform Overview',
    href: '/platform/overview',
    roles: PLATFORM,
  },
  {
    id: 'tenant-list',
    label: 'Tenant List and Status',
    href: '/platform/tenants',
    roles: PLATFORM,
  },
  {
    id: 'create-tenant',
    label: 'Create Tenant',
    href: '/tenants/createtenant',
    roles: ['platform_super_admin'],
  },
  {
    id: 'platform-usage',
    label: 'Platform Usage Report',
    href: '/platform/usage',
    roles: PLATFORM,
  },
  {
    id: 'platform-models',
    label: 'Models and Parameters',
    href: '/platform/models',
    roles: PLATFORM,
  },
  {
    id: 'parameter-approvals',
    label: 'Parameter Approvals',
    href: '/platform/parameter-approvals',
    roles: PLATFORM,
  },
  {
    id: 'platform-parameter-history',
    label: 'Parameter History',
    href: '/platform/parameter-history',
    roles: PLATFORM,
  },
  {
    id: 'parameter-direct',
    label: 'Change a Parameter Directly',
    href: '/platform/parameter-direct',
    roles: PLATFORM,
  },
  {
    id: 'platform-administrators',
    label: 'Platform Administrator Users',
    href: '/platform/administrators',
    roles: PLATFORM,
  },
  {
    id: 'action-log',
    label: 'Action Log',
    href: '/platform/action-log',
    roles: PLATFORM,
  },
  {
    id: 'sign-in-settings',
    label: 'Sign-in Settings',
    href: '/platform/sign-in-settings',
    roles: PLATFORM,
  },
  { id: 'dashboard', label: 'Dashboard', href: '/dashboard', roles: TENANT },
  {
    id: 'employees',
    label: 'Employee List',
    href: '/employees',
    roles: TENANT,
  },
  {
    id: 'photo-upload',
    label: 'Employee Photo Upload',
    href: '/photo-upload',
    roles: TENANT,
  },
  { id: 'sites', label: 'Sites and Groups', href: '/sites', roles: TENANT },
  {
    id: 'api-keys',
    label: 'API Keys',
    href: '/api-keys',
    roles: ['tenant_admin'],
  },
  {
    id: 'policy',
    label: 'Match Strictness and Policy',
    href: '/policy',
    roles: ['tenant_admin'],
  },
  {
    id: 'accuracy',
    label: 'Accuracy and Speed Dashboard',
    href: '/accuracy',
    roles: TENANT,
  },
  { id: 'parameters', label: 'Parameters', href: '/parameters', roles: TENANT },
  { id: 'parameter-history', label: 'Parameter History', href: '/parameter-history', roles: TENANT },
  { id: 'devices', label: 'Devices', href: '/devices', roles: TENANT },
  { id: 'audit', label: 'Audit Log Viewer', href: '/audit', roles: TENANT },
  { id: 'usage', label: 'Tenant Usage', href: '/usage', roles: TENANT },
  { id: 'reports', label: 'Reports', href: '/reports', roles: ['tenant_admin'] },
  {
    id: 'reset-requests',
    label: 'Reset Requests',
    href: '/reset-requests',
    roles: ['platform_super_admin', 'tenant_admin'],
  },
  {
    id: 'users',
    label: 'Tenant Users and Roles',
    href: '/users',
    roles: ['tenant_admin'],
  },
];

/** The items of one role; an unknown role (or none) gets no item. */
export function navFor(role: AuthRole | null | undefined): NavItem[] {
  return role ? NAV_ITEMS.filter((item) => item.roles.includes(role)) : [];
}
