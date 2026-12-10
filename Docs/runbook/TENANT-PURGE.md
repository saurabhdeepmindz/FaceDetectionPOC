# Purge of an offboarded tenant after its keep period

Added in R99. **Off by default. Deletion cannot be undone.**

## What happens
An hourly job in the admin API looks for tenants that are offboarded, whose keep date (`usage_retain_until`, 12 months by default, set per tenant) has passed and that were not purged before. For each, the database function `purge_offboarded_tenant` deletes the tenant's records in one transaction and sets `tenants.purged_at`.

Deleted: people, face data, devices, keys, groups, limits and settings, usage, check history, evaluation records, upload records, accounts with their sessions and second factors.

Kept: the tenant row (with `purged_at`), the audit trail, the deletion records.

## Safety
- The function itself refuses a tenant that is live, suspended, not yet due or already purged.
- Only the platform database role may run it. No table got a wider delete right.
- The audit row `tenant_data_purged` holds the tenant and a row count, nothing personal.

## Switching it on
Set `TENANT_PURGE_ENABLED=true` on the admin API service and redeploy. Before that, check which tenants are due:

```sql
SELECT id, status, usage_retain_until FROM tenants
WHERE status = 'offboarded' AND usage_retain_until <= now() AND purged_at IS NULL;
```

Switch it off again by setting the value to `false`.
