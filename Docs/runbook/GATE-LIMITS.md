# Gate limits for each group

Version 0.1 - written 11 December 2026 (release R122). Audience: a tenant Administrator or the person who supports one.

A group (a gate or entrance, the `group_id` of the device calls) can have its own limits for the guidance the person sees at the camera (the inspect-frame call). A group with no limits of its own uses the tenant's saved face size and head angle, then the platform standard.

| Limit | Standard | Allowed range |
|---|---|---|
| `min_height_pct` face height as a share of the picture | 18 | 5 to 60 |
| `min_height_px` face height in pixels (whole number) | 80 | 40 to 300 |
| `max_centre_offset_pct` how far from the centre | 32 | 10 to 50 |
| `max_yaw`, `max_pitch`, `max_roll` head angles in degrees | 22, 22, 20 | 5 to 45 each |
| `dominance_ratio` how much larger the front face must be | 1.8 | 1.2 to 4.0 |
| `min_confidence` face detection confidence | 0.72 | 0.5 to 0.95 |

## Routes (tenant Administrator only; a Viewer, a platform person and a device key get 403)
- `GET /admin/v1/policy/groups` lists the groups with their own limits, the standard values and the ranges.
- `PUT /admin/v1/policy/groups/{group_id}` with `{"limits": {"max_yaw": 30}}` saves the set (the whole set replaces the old one; a limit left out goes back to the standard). A value outside its range, an unknown name, a text or a fractional pixel count gives 400 naming the field, nothing is saved and the refusal is audited.
- `DELETE /admin/v1/policy/groups/{group_id}` goes back to the standard (404 when the group had none).

Every changed limit writes one audit entry: who, the group, the limit, the old and the new value. A change reaches the device API within 30 seconds.

Since R125 the photo gate of enrol, verify and identify also uses a group's limits (face height, centre offset and the three head angles) on top of the tenant's values; the stand-alone live-person call has no group and uses the tenant's. The limits are set on the console page Match Strictness and Policy, in the card "Gate limits for each group" (leave a box empty for the standard value).
