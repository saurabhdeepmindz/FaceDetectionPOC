/**
 * @file     src/features/tenants/schemas/tenantSchema.ts
 * @module   Tenant administration
 * @description
 *   tenantSchema: parse.
 *   In plain words: the form checks the same rules as the server before sending, and shows a message under each wrong field; the server stays the control.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/schemas/tenantSchema.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-04
 * @contract C-PLT01-02
 */
import { z } from 'zod';

import { ALLOWANCE_RANGE, REGIONS, RPM_RANGE, SHORT_CODE_MAX, SHORT_CODE_MIN, TENANT_TEXT } from '../constants/tenant.constants';

const E = TENANT_TEXT.errors;
// eslint-disable-next-line no-control-regex -- control characters (line breaks too) are exactly what is refused
const CONTROL = /[\u0000-\u001f\u007f]/;
const SHORT_CODE = new RegExp(`^[A-Za-z0-9]{${SHORT_CODE_MIN},${SHORT_CODE_MAX}}$`);
const EMAIL = /^[^\s@,;<>()[\]\\]+@[^\s@,;<>()[\]\\]+\.[^\s@,;<>()[\]\\]{2,}$/;

export type TenantFormValues = {
  name: string;
  shortCode: string;
  primaryContact: string;
  deliveryType: string;
  region: string;
  requestsPerMinute: string;
  monthlyAllowance: string;
  adminName: string;
  adminEmail: string;
};
export type TenantField = keyof TenantFormValues;
export type FieldErrors = Partial<Record<TenantField, string>>;

/** The body of POST /admin/v1/tenants (the names the server reads). */
export type CreateTenantBody = {
  name: string;
  short_code: string;
  primary_contact: string;
  delivery_type: 'cloud_hosted' | 'on_premise';
  region: string | null;
  requests_per_minute: number;
  monthly_allowance: number;
  admin_name: string;
  admin_email: string;
};

export const EMPTY_FORM: TenantFormValues = {
  name: '', shortCode: '', primaryContact: '', deliveryType: 'cloud_hosted', region: REGIONS[0].value,
  requestsPerMinute: '60', monthlyAllowance: '300000', adminName: '', adminEmail: '',
};

const text = (empty: string) => z.string().trim().min(1, empty).max(200, E.plain).refine((v) => !CONTROL.test(v), E.plain);
const whole = (range: readonly [number, number], message: string) =>
  z.string().trim().regex(/^[0-9]{1,9}$/, message).transform(Number).refine((n) => n >= range[0] && n <= range[1], message);

const formSchema = z
  .object({
    name: text(E.name),
    shortCode: z.string().trim().min(1, E.shortCode).regex(SHORT_CODE, E.shortCodeForm),
    primaryContact: text(E.primaryContact),
    deliveryType: z.enum(['cloud_hosted', 'on_premise'], { message: E.deliveryType }),
    region: z.string(),
    requestsPerMinute: whole(RPM_RANGE, E.rpm),
    monthlyAllowance: whole(ALLOWANCE_RANGE, E.allowance),
    adminName: text(E.adminName),
    adminEmail: z.string().trim().max(254, E.adminEmail).regex(EMAIL, E.adminEmail).refine((v) => !CONTROL.test(v), E.plain),
  })
  .strict()
  .superRefine((v, ctx) => {
    const known = REGIONS.some((r) => r.value === v.region);
    if (v.deliveryType === 'cloud_hosted' && !known) ctx.addIssue({ code: 'custom', path: ['region'], message: E.region });
  });

export type ParseResult = { ok: true; body: CreateTenantBody } | { ok: false; errors: FieldErrors };

/**
 * @class tenantSchema
 * @story US-PLT01-010
 * @subtask ST-PLT01-010-FE-04
 * @owasp A03 AC-SEC-PLT-05-02
 * In plain words: `parseTenantForm(values)` gives the body to send, or a message for every wrong field (all of them at once). An on-premise tenant sends no region;
 * a cloud-hosted tenant needs a known one. Text is trimmed and refused when it holds a control character.
 */
export function parseTenantForm(values: TenantFormValues): ParseResult {
  const parsed = formSchema.safeParse(values);
  if (!parsed.success) {
    const errors: FieldErrors = {};
    for (const issue of parsed.error.issues) {
      const field = issue.path[0] as TenantField | undefined;
      if (field && errors[field] === undefined) errors[field] = issue.message;
    }
    return { ok: false, errors };
  }
  const v = parsed.data;
  return {
    ok: true,
    body: {
      name: v.name, short_code: v.shortCode, primary_contact: v.primaryContact, delivery_type: v.deliveryType,
      region: v.deliveryType === 'cloud_hosted' ? v.region : null,
      requests_per_minute: v.requestsPerMinute, monthly_allowance: v.monthlyAllowance, admin_name: v.adminName, admin_email: v.adminEmail,
    },
  };
}

export const tenantSchema = { parse: parseTenantForm } as const;
