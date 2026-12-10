/**
 * @file    index.ts
 * @module  TenantsFeature
 *
 * @description
 * Public exports of the tenants feature. In plain words: the only file other features may import from.
 *
 * @author  Deepmindz
 * @version 0.1.0
 * @since   2026-12-05
 *
 * @status  built
 */
export { CreateTenantRoute } from './components/CreateTenantRoute';
export { TenantListRoute } from './components/TenantListRoute';
export type { TenantListRouteProps } from './components/TenantListRoute';
export { TenantDetailRoute } from './components/TenantDetailRoute';
export type { TenantDetailRouteProps } from './components/TenantDetailRoute';
export type { CreateTenantRouteProps } from './components/CreateTenantRoute';
export type { CreatedTenant, TenantListItem, TenantStatus } from './types/tenant.types';
export { PlatformOverviewRoute } from './components/PlatformOverviewRoute';
export type { PlatformOverviewRouteProps } from './components/PlatformOverviewRoute';
