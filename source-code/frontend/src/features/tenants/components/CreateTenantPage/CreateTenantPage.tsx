/**
 * @file     src/features/tenants/components/CreateTenantPage/CreateTenantPage.tsx
 * @module   Tenant administration
 * @description
 *   CreateTenantPage: render, onSubmit, onCancel.
 *   In plain words: the form in four sections; it shows the wrong fields and the banners, and hands a submit to its parent.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/components/CreateTenantPage/CreateTenantPage.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-03
 * @contract C-PLT01-02
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Card } from '../../../../components/ui/Card';
import { Input } from '../../../../components/ui/Input';
import { Select } from '../../../../components/ui/Select';
import { DELIVERY_OPTIONS, REGIONS, TENANT_TEXT } from '../../constants/tenant.constants';
import { EMPTY_FORM } from '../../schemas/tenantSchema';
import type { FieldErrors, TenantFormValues } from '../../schemas/tenantSchema';
import type { CreateTenantState } from '../../hooks/useCreateTenant';

export interface CreateTenantPageProps {
  state: CreateTenantState;
  busy: boolean;
  onSubmit: (values: TenantFormValues) => void;
  onCancel: () => void;
}

const T = TENANT_TEXT;
/** The field grid of the high-fidelity page (inline there too, so no fourth stylesheet is needed). */
const GRID = { display: 'grid', gridTemplateColumns: 'repeat(auto-fit,minmax(240px,1fr))', gap: 16, alignItems: 'start' } as const;

function bannerOf(state: CreateTenantState): { title: string; body: string; kind: 'danger' } | null {
  switch (state.kind) {
    case 'invalid':
      return { ...T.bannerInvalid, kind: 'danger' };
    case 'duplicate':
      return { ...T.bannerDuplicate, kind: 'danger' };
    case 'failed':
      return { ...T.bannerFailed, kind: 'danger' };
    case 'forbidden':
      return { ...T.bannerForbidden, kind: 'danger' };
    default:
      return null;
  }
}

/** The messages under the fields: the local check while the person edits, the server's after a submit. */
function errorsOf(state: CreateTenantState, values: TenantFormValues): FieldErrors {
  if (state.kind === 'invalid') return state.fields;
  if (state.kind === 'duplicate') {
    const who = state.otherName ? ` by ${state.otherName}` : '';
    return { shortCode: `The short code ${values.shortCode.trim()} is already used${who}. Choose another.` };
  }
  return {};
}

/**
 * @class CreateTenantPage
 * @story US-PLT01-010
 * @subtask ST-PLT01-010-FE-03
 * @owasp A03 AC-SEC-PLT-05-03
 * In plain words: `render` shows the four sections; `onSubmit` hands the typed values to the parent (the check and the call are the parent's hook);
 * `onCancel` leaves without saving. An on-premise tenant has no region: the region field is off and empty. Everything typed is shown as text, never as markup.
 */
export function CreateTenantPage({ state, busy, onSubmit, onCancel }: CreateTenantPageProps) {
  const [values, setValues] = useState<TenantFormValues>(EMPTY_FORM);
  const set = (field: keyof TenantFormValues) => (value: string) => setValues((v) => ({ ...v, [field]: value }));
  const errors = errorsOf(state, values);
  const banner = bannerOf(state);
  const onPremise = values.deliveryType === 'on_premise';

  return (
    <div data-testid="create-tenant">
      <nav className="crumbs" aria-label="Breadcrumb">
        {T.crumbs.map((c, i) => (
          <span key={c}>
            {i > 0 ? <span aria-hidden="true"> / </span> : null}
            {c}
          </span>
        ))}
      </nav>
      <div className="page-head">
        <div>
          <h1>{T.title}</h1>
          <p>{T.intro}</p>
        </div>
      </div>
      {banner ? (
        <div style={{ marginBottom: 16 }}>
          <Alert kind={banner.kind} title={banner.title} testId="create-tenant-banner">
            {banner.body}
          </Alert>
        </div>
      ) : null}
      <form
        noValidate
        style={{ display: 'grid', gap: 24 }}
        onSubmit={(e) => {
          e.preventDefault();
          if (!busy) onSubmit(values);
        }}
      >
        <Card>
          <h2>{T.sections.company}</h2>
          <div style={GRID}>
            <Input label={T.labels.name} required value={values.name} error={errors.name} help={T.help.name} onChange={(e) => set('name')(e.target.value)} />
            <Input label={T.labels.shortCode} required value={values.shortCode} error={errors.shortCode} help={T.help.shortCode} onChange={(e) => set('shortCode')(e.target.value)} />
            <Input label={T.labels.primaryContact} required value={values.primaryContact} error={errors.primaryContact} help={T.help.primaryContact} onChange={(e) => set('primaryContact')(e.target.value)} />
          </div>
        </Card>
        <Card>
          <h2>{T.sections.delivery}</h2>
          <p>{T.deliveryHint}</p>
          <div style={GRID}>
            <Select label={T.labels.deliveryType} required value={values.deliveryType} options={DELIVERY_OPTIONS} error={errors.deliveryType} onChange={set('deliveryType')} />
            <Select
              label={T.labels.region}
              required={!onPremise}
              disabled={onPremise}
              value={onPremise ? '' : values.region}
              options={onPremise ? [{ value: '', label: '' }] : REGIONS}
              error={onPremise ? undefined : errors.region}
              help={T.help.region}
              onChange={set('region')}
            />
          </div>
        </Card>
        <Card>
          <h2>{T.sections.limits}</h2>
          <p>{T.limitsHint}</p>
          <div style={GRID}>
            <Input label={T.labels.requestsPerMinute} required type="number" inputMode="numeric" value={values.requestsPerMinute} error={errors.requestsPerMinute} onChange={(e) => set('requestsPerMinute')(e.target.value)} />
            <Input label={T.labels.monthlyAllowance} required type="number" inputMode="numeric" value={values.monthlyAllowance} error={errors.monthlyAllowance} help={T.help.allowance} onChange={(e) => set('monthlyAllowance')(e.target.value)} />
          </div>
        </Card>
        <Card>
          <h2>{T.sections.admin}</h2>
          <div style={GRID}>
            <Input label={T.labels.adminName} required value={values.adminName} error={errors.adminName} onChange={(e) => set('adminName')(e.target.value)} />
            <Input label={T.labels.adminEmail} required type="email" value={values.adminEmail} error={errors.adminEmail} help={T.help.adminEmail} onChange={(e) => set('adminEmail')(e.target.value)} />
          </div>
        </Card>
        <div style={{ display: 'flex', gap: 8 }}>
          <Button type="submit" busy={busy}>
            {T.submit}
          </Button>
          <Button variant="neutral" onClick={onCancel}>
            {T.cancel}
          </Button>
        </div>
      </form>
    </div>
  );
}
