# Device access design - how many kinds of device sign in to FDAPI

Version 0.1 - written 8 December 2026. Status: **Recommendation for the owner's review** (nothing is built). Customer: ABC (placeholder).
Scope: the **device side** of FDAPI (`/v1/...`, today `X-API-Key`). The administrator console sign-in is a different path and does not change.

## 1. The question
The first device is a **camera connected by USB** (to a PC or kiosk at the gate). Other devices will follow (a vendor biometric terminal, an IP camera, a phone, a turnstile controller). How should FDAPI let each kind of device identify itself, so that adding the next kind does not mean changing the check pipeline?

## 2. What exists today (R-built code)
- One credential kind: an **API key** `X-API-Key: <key_id>.<secret>`, issued by a Tenant Administrator, one tenant, one scope (device or administrator); only a SHA-256 hash is stored; a revoked key is refused within the cache time.
- Several devices can share one key. The check log therefore knows the **tenant** (and gate by group) but not **which device**.
- The device API is not yet wired to the real pipeline (stand-ins), so this is the right moment to settle the shape.

## 3. Recommendation in one paragraph
Keep **one canonical device contract** (challenge, 3-photo burst, result). Put every difference between devices **at the edge** behind two small interfaces: an **Authenticator** (who is calling) and a **Payload adapter** (how this device's message becomes the canonical check). Every authenticator returns the same **`DevicePrincipal`** (tenant, device id, device type, scope, site/group, capabilities), so everything after the front door is identical for a USB camera, a vendor terminal or a phone. Add a **Device registry** so each physical device has its own identity, can be paired, rotated and revoked on its own, and appears by name in the check log.

## 4. Design patterns and where each one is used
| Pattern | Used for | In FDAPI |
|---|---|---|
| **Ports and adapters** (hexagonal) | Keep the core independent of any device | The check pipeline only knows `CheckRequest` and `CheckResult`. Devices are adapters outside it. |
| **Strategy** | One way to prove identity per credential kind | `DeviceAuthenticator` with `ApiKeyAuthenticator` (exists), `PairedDeviceAuthenticator`, `ClientCertAuthenticator`, `SignedRequestAuthenticator`, `ClientCredentialsAuthenticator` |
| **Chain of responsibility** | Pick the right strategy without a big `if` | The front door asks each authenticator "is this yours?" (by header or scheme) in a fixed order; the first that recognises the call decides; none = 401 |
| **Registry / factory** | Add a device type by registering it, not by editing code | `DeviceTypeRegistry`: `usb_camera`, `vendor_terminal`, `ip_camera`, `mobile`, each with a profile |
| **Adapter (anti-corruption layer)** | Vendor payloads differ | `PayloadAdapter.to_check(request) -> CheckRequest`; the canonical contract is the only thing the pipeline sees |
| **Value object** | One result of authentication | `DevicePrincipal` (immutable) |
| **Capability descriptor** | Devices differ in what they can do | `DeviceProfile`: photos per burst, infrared yes/no, can do the challenge, tiers allowed (Tier 1, 2, 3) |
| **Template method** (client side) | Same capture sequence for every camera | The agent runs challenge, burst, post; only the frame source differs |

```mermaid
flowchart LR
  subgraph Edge["At the device"]
    A1[USB camera + capture agent]
    A2[Vendor terminal]
    A3[IP camera / phone]
  end
  A1 --> FD
  A2 --> FD
  A3 --> FD
  subgraph FDAPI["FDAPI front door (device API)"]
    FD[Authenticator chain<br/>API key, paired device, client cert, signed request]
    PA[Payload adapter by device type]
    FD --> PA
  end
  PA -->|CheckRequest + DevicePrincipal| P[Check pipeline - unchanged]
  P --> R[(Check log with device id)]
  REG[(Device registry)] --- FD
  ADM[Console: Devices page] --> REG
```

## 5. Credential kinds (what a device can use to sign in)
| Kind | Good for | Notes |
|---|---|---|
| **API key** (exists) | Quick start, integrators, any device that can send a header | Shared by default; keep it, but allow one key per device |
| **Paired device key** (recommended first new kind) | **USB camera on a PC**, any agent we ship | Admin registers the device in the console and gets a **one-time pairing code** (valid 15 minutes). The agent exchanges the code for its own **device key** (stored in the OS credential store). Rotatable and revocable per device. |
| **Client certificate (mutual TLS)** | Managed terminals on the customer LAN | Strongest; needs a certificate process |
| **Signed request (HMAC)** | Vendor devices that cannot send our header format | Device holds a secret, signs timestamp + body; replay window 5 minutes plus our single-use challenge |
| **OAuth2 client credentials** | Customer back-end systems (not cameras) | Short-lived tokens |

Phase 1 recommendation: **API key (existing) + paired device key**. The others are added later by registering one more strategy; nothing else changes.

## 6. The USB camera, concretely
A USB camera has no network identity, so something on the PC must talk to FDAPI. Two ways, both use the same contract:
1. **Capture agent (recommended)**: a small program installed on the gate PC, with a `FrameSource` interface (`UsbCameraSource` today; `RtspSource`, `VendorSdkSource` later). It pairs once, then for each person runs challenge, burst of 3 photos, post, and shows or passes on the result. The device key never leaves the PC's credential store.
2. **Browser capture page**: a page of ours opened on the gate PC using the browser's camera access. No install, but weaker trust in the device and it needs a signed-in page; suitable for a pilot.

Either way the camera is the same device type (`usb_camera`, Tier 2, 3 photos, no infrared unless the camera has it).

## 7. Device registry (new)
A **Device** has: id, tenant, name, type, site/group, status (pending, active, revoked), created by, paired at, last seen, credential kind, key id. Console: a **Devices** page under Sites and Groups for the Tenant Administrator: add device (shows the pairing code once), rename, move to a group, revoke, list with last seen. Every step is audited (who, when).
Benefits: the check log shows **which device**; one lost PC is revoked without touching the others; per-device request limit; a quiet device raises a "not seen for N hours" flag.

## 8. Security points
- A device credential is **one tenant, one scope** (device calls only); it can never call an administrator route.
- Secrets are shown once, stored hashed (keys) or in the OS store (agent); never logged; revocation is checked on every call with the same short cache as today.
- Replay: the existing **single-use challenge** (45 seconds) stays; signed requests add a timestamp window.
- The tenant always comes from the credential, never from the body.
- Tier is limited by the device profile: a device that cannot burst is marked **Tier 1** in the result (weaker), as in the HLD.
- Rate limit per device as well as per tenant.

## 9. What changes in the existing system
| Part | Change | Size |
|---|---|---|
| Device API front door | Authenticator chain replacing the single key check; `DevicePrincipal` in place of the tenant-and-scope pair | Medium |
| Database | `devices` table; `device_id` nullable on the check log and the key table (old rows stay valid) | Medium |
| Console | Devices page (list, add with pairing code, revoke) | Medium |
| Agent | New small client (outside the console code base) | Medium to High |
| Pipeline | none | none |

## 10. Suggested epic and order
**EPIC-API-10 Device registry and access** (new): stories (a) device type registry and profiles, (b) authenticator chain with the existing key as the first strategy, (c) devices table and the register/pair/revoke API, (d) paired device key strategy, (e) Devices page, (f) check log shows the device, (g) per-device limits and last seen, (h) capture agent for a USB camera, (i) signed-request strategy (later), (j) client-certificate strategy (later), (k) test pack. Roughly three releases for (a) to (g), the agent in parallel with the real models.

## 11. Questions for ABC and the owner
1. Which terminal does ABC use (OI-002, Q-002)? If it is a vendor terminal, which sign-in does it support (header, certificate, signature)?
2. For USB cameras: what runs the gate PC (Windows, Linux) and who installs the agent? Is a browser page acceptable for the pilot?
3. How many devices per tenant (so the limits and the Devices page are sized)?
4. Should one key per device be **required** for new tenants (suggested after the paired key exists), or stay optional?
5. May an unknown device ever be accepted (suggested: never; every device is registered first)?
