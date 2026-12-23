# LLD change list EPIC-API-03 R133 v0.1 (23 December 2026)

Change request CR-FDAPI-0003. Stories US-API03-030. The base design is LLD-EPIC-API-03-live-person-check-v0.1.md; it is not rewritten. This file is the change list for release R133 (sprints S258 and S259) and the code headers of the new files point to it.

### R133 - US-API03-030

#### What changed, file by file

| File | Change |
|---|---|
| `config/policy.py` (new) | `PolicySettings` (prefix `FDAPI_POLICY_`): `liveness_floor_pct` (default 45, allowed 30 to 58, read at start; outside the range stops the start) and the property `liveness_floor` (hundredths). |
| `libs/parameters/policies/parameter_catalogue_policy.py` | the entry `liveness_threshold_pct` has low = the floor, default 58, high 95. |
| `libs/policy/policies/platform_limits_policy.py` and `policy_values_model.py` | the policy ranges use the same floor as the lowest live-person pass mark. |

#### Contract change

None. The lowest accepted value of `liveness_threshold_pct` is 45 (was 58); the default stays 58.

#### Data change

None. A platform setting only.

#### Sequence of a check with the tenant limits

1. The platform starts and reads `FDAPI_POLICY_LIVENESS_FLOOR_PCT`.
2. A tenant (or the platform administrator) asks for a pass mark; values from the floor up to 0.95 are accepted.
3. The check uses the tenant's saved pass mark, or 0.58 when none is saved.

#### Tests

Test case ids: TC-API03-030-P01, TC-API03-030-P02, TC-API03-030-S01, TC-API03-030-P03, TC-API03-030-P04. Results: see `Docs/releases/R133/RELEASE.md`.
