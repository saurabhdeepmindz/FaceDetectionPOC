# Finding: nearest search at 100,000 faces - found, fixed, re-measured (7 December 2026)

Run: PostgreSQL 16 + pgvector, one tenant, 100,000 faces, HNSW index (m 16, ef_construction 64), top_k 3, 200 probes, server execution time (EXPLAIN ANALYZE, no network).

| Step | Recall | Search time (median) |
|---|---|---|
| First run (before the fix) | 1.0 (a full scan, so exact) | 618 ms - target under 5 ms not met |
| After fix 1 and 2 (below), ef_search 40, uniform random test faces | 0.47 | 4.8 ms |
| Same, structured test faces, ef_search 40 | 0.973 | 3.5 ms |
| **Final: ef_search 80, structured test faces** | **0.9933** | **3.02 ms** (mean 3.17, p95 4.34) |

Targets (AC-API-02-10): recall at least 0.99, search under 5 ms - both met on this data.

## What was wrong and what was changed
1. **The tenant lock hid the index.** The shared policy `tenant_id::text = current_setting(...)` casts the column to text; PostgreSQL then did not use the HNSW index (full scan). Migration `0012` replaces the policy on `face_templates` with `tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid`. Same lock: nothing bound gives no rows. The row-level test (S06) still passes.
2. **The query shape.** The join and the group filter made the planner start from `employees`. The index search now reads the nearest faces of the tenant first (pool of 50), then keeps those of the group and active people; if fewer than top_k are found the pool grows 4 times at a time (to 20,000), then the exact query runs. Exact-scan groups (under 5,000 faces) keep the old query.
3. **Search settings.** `hnsw.iterative_scan = strict_order` (the relaxed order could cut the true nearest from the pool) and `ef_search` 40 to 80 (measured: 40 gives 0.975, 80 gives 0.995, 150 gives 0.998 but 4.6 ms).

## Honest limits of this evidence
- The test faces are stand-ins. Uniform random 512-number faces cannot be searched by any graph index (recall 0.47 even at ef_search 800); real embeddings have structure, so the test builds faces from 32 free values plus noise. **Real photos from ABC must confirm recall and time** (open item, to-do section 4).
- A probe is the stored face plus noise (cosine about 0.7); recall counts only faces at or above the platform minimum threshold 0.30, since a stranger's rank is never a match.
- Reference machine: a Windows laptop with Docker, not the reference server.
