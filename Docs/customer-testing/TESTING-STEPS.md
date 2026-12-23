# FaceDetectAPI - testing steps for the tenant

Version 0.5 - 23 December 2026 (release R133: sections 8 and 9 added, steps 8.1 to 8.8 and 9.1 to 9.6; steps 1 to 36 are unchanged). Version 0.4 of 16 December 2026 added steps 30 to 35 for the Dashboard panels. For the tenant administrator and the technical person who tests. Product: FaceDetectAPI (FDAPI). Customer: ABC (placeholder).

## 1. What you will do
You will sign in to the console, make an API key, enrol three people with photos, check them (verify), find them (identify), and see that wrong or poor pictures are refused. About 2 hours (steps 21, 22, 23 and 24 to 35 are optional).

| What | Address |
|---|---|
| Console (sign in, keys, dashboard) | https://console-production-57a0ab39.up.railway.app |
| Device API (the calls) | https://recognition-api-production-85723788.up.railway.app |
| Swagger page of the API | https://recognition-api-production-85723788.up.railway.app/docs (the plain address without `/docs` also opens this page) |

This is a **test service**. Results here (speed and accuracy) show how the service works; they are not the figures of your production setup.

## 2. What we need from you first (prerequisites)

| # | What | Details |
|---|---|---|
| P1 | **Name the tenant administrator** | One person from your side who will sign in as the tenant administrator and tell us their e-mail address. We send a one-time sign-in link to that address by e-mail (check the junk folder too); it is valid for 7 days and works once. |
| P2 | **A computer with a current browser** | Chrome or Edge, with internet access to both addresses in section 1 (check that your office network or proxy does not block them). |
| P3 | **An authenticator app** | Microsoft Authenticator or Google Authenticator on the administrator's phone. It is needed at the first sign-in. |
| P4 | **Python 3.8 or newer on the computer used for the test** | Only for the small helper `fdapi_test.py` we supply (it needs no installation of packages). Check with `python --version`. If you cannot use Python, use the Swagger page in step 6 instead. |
| P5 | **At least 3 test people who agree** | Each gives consent to be photographed for this test. The photos are used only for the test. The test service runs on a shared cloud platform, not in the India production environment; do not use anyone's data without their consent. |
| P6 | **Photos for each test person** | Three photos of the face one after another from the same camera or phone (the same size and orientation), for enrolment; and a second set of three taken a few minutes later, for checking. Face to the camera, whole face visible, no mask or sunglasses, even light, the face taking about a third of the picture height or more. JPEG or PNG, each under 12 MB, longest side up to about 1300 pixels (reduce larger pictures). |
| P7 | **Three kinds of 'bad' photos** | One with a very small face (a person far away), one blank or very dark picture, and two photos of different sizes. They show that the service refuses what it should. |
| P8 | **Names to use** | An employee id for each person (for example E-001, E-002, E-003) and one site or group id (for example site-1). Use the same group id throughout. |
| P9 | **Ask us to switch on the live-person capability (only for step 22)** | Step 22 uses the standalone live-person check, which is an option of your tenant. Tell us when you want it and we switch it on; until then that call answers `FEATURE_NOT_ENABLED`. The frame-guidance call (step 21) needs no switch. |
| P10 | **About your real gate terminal (not needed for this test)** | Tell us its make and model, whether it sends one photo or a burst, and how many. This decides the next phase. |

Before you start, send us the administrator's e-mail address (P1). We then e-mail the one-time sign-in link.

## 3. The steps
Tick each step in `TESTING-CHECKLIST.xlsx` (column *Done*) as you finish it.


### A. Sign in

**Step 1.** Open the one-time link in the e-mail we sent you (a link starting with https://console-production-57a0ab39.up.railway.app/set-password?token=...). Do not forward it.  
*Expected:* A page asks you to choose a password.

**Step 2.** Choose your own password. When asked, scan the QR code with your authenticator app and type the 6-digit code.  
*Expected:* The second factor is registered and you reach the sign-in page.

**Step 3.** Sign in at https://console-production-57a0ab39.up.railway.app with your username (your e-mail address) and password, then the 6-digit code from the app.  
*Expected:* You see the Dashboard of your tenant.


### B. Key

**Step 4.** In the left menu open **API Keys**. Under *Make a key* give a label (for example Test), tick both **enrolment** and **recognition**, press **Make key**.  
*Expected:* A key appears once, starting with `fdk_`.

**Step 5.** Copy the key now and keep it safe (a password manager). It cannot be shown again. Never put it in chat or e-mail.  
*Expected:* The key is stored by you. (If lost, make a new one and revoke the old.)

**Step 6.** Optional: open https://recognition-api-production-85723788.up.railway.app/docs (the Swagger page). Press **Authorize**, paste the key, and look at the calls under *faces*. Use **enroll**, **verify** and **identify** for the main test; **inspect-frame** and **liveness** are optional (steps 21 and 22). The challenge call is not part of this test.  
*Expected:* The page lists the calls; you can try them there instead of the helper. If Swagger does not work for you, use section 7: it gives the exact address and body of every step for Postman or curl.


### C. Prepare

**Step 7.** Download the pack (`fdapi_test.py`, the photo helper `img2b64.py` and your photos in one folder; photos go in a folder `photos`, see 7.0a). Set the key and address: PowerShell `$env:FDAPI_KEY = "fdk_..."` and `$env:FDAPI_URL = "https://recognition-api-production-85723788.up.railway.app"`; Linux, Mac or Git Bash `export FDAPI_KEY="fdk_..."` and `export FDAPI_URL="https://recognition-api-production-85723788.up.railway.app"`.  
*Expected:* `python fdapi_test.py -h` prints the help.


### D. Enrol

**Step 8.** Enrol person 1 with the three enrolment photos: `python fdapi_test.py enroll --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg`  
*Expected:* HTTP 200, outcome `enrolled`, `liveness` shows `is_live: True`.

**Step 9.** Enrol persons 2 and 3 the same way (E-002, E-003, their own photos).  
*Expected:* Both answer `enrolled`.


### E. Verify

**Step 10.** Check person 1 with the second photo set: `python fdapi_test.py verify --user E-001 --group site-1 p1_x.jpg p1_y.jpg p1_z.jpg`  
*Expected:* Outcome `matched`, `matched: True`, a `similarity` above the `threshold_used` (0.42). Write the similarity in your notes.

**Step 11.** Check person 2's photos against person 1's id: `python fdapi_test.py verify --user E-001 --group site-1 p2_x.jpg p2_y.jpg p2_z.jpg`  
*Expected:* Outcome `not_matched` (a different person is not accepted). Write the similarity.

**Step 12.** Check an id that was never enrolled: `python fdapi_test.py verify --user E-999 --group site-1 p1_x.jpg p1_y.jpg p1_z.jpg`  
*Expected:* HTTP 422 with code `USER_NOT_ENROLLED`.


### F. Identify

**Step 13.** Ask who a photo set is, within the group: `python fdapi_test.py identify --group site-1 p3_x.jpg p3_y.jpg p3_z.jpg`  
*Expected:* Outcome `matched`, `best_match` is E-003 with a high similarity.

**Step 14.** Identify a person who is not enrolled (a fourth person, if you have one).  
*Expected:* Outcome `not_matched`.


### G. Refusals

**Step 15.** Send the very small face photos to verify (prerequisite P7, the first kind).  
*Expected:* Refused with `ROAMING_TOO_FAR` (the face is too small or too far).

**Step 16.** Send the blank or very dark picture (twice) to verify.  
*Expected:* Refused with `NO_FACE` (or `TOO_DARK`).

**Step 17.** Send two photos of different sizes in one call.  
*Expected:* HTTP 400 with `INVALID_IMAGE`.

**Step 18.** Use a wrong key (change one character of FDAPI_KEY) in any call.  
*Expected:* HTTP 401, `UNAUTHORIZED`. Put the correct key back.


### H. Look-back

**Step 19.** In the console open **Dashboard** and **Tenant Usage**. Press refresh if needed.  
*Expected:* Your calls are counted; matched and not matched appear. (The new panels of the Dashboard are tried in steps 30 to 35.)

**Step 20.** Note the time each call took (the helper prints it) and any call that surprised you.  
*Expected:* Usually a few seconds per call on this test service (the first call after a quiet period can be slower).

**Step 21.** Frame guidance: ask whether one picture is good enough before sending it: `python fdapi_test.py inspect --mode verify p1_x.jpg`, then the same with the very small face photo.  
*Expected:* A good picture: `ready: True`. The small face: `ready: False`, code `ROAMING_TOO_FAR` and the hint `Step closer.`

**Step 22.** Live-person check on its own (after we switched it on, P9): `python fdapi_test.py liveness p1_x.jpg p1_y.jpg p1_z.jpg`  
*Expected:* Outcome `live`, `is_live: True`. Without the switch: HTTP 403, `FEATURE_NOT_ENABLED`.

**Step 23.** Reports (optional): in the console open **Reports**. Choose *Checks by day*, a **From** and **To** date of today (a period is at most 31 days), leave **Gate** as All gates, press **Download CSV**, and open the file.  
*Expected:* A CSV file with counts and times of your test calls and no photos, names or keys. The file name holds the report type and the dates.


### I. Newer features (optional)

**Step 24.** Same face under another id (duplicate guard): enrol person 1's second photo set under a new id: python fdapi_test.py enroll --user E-004 --name "Person Four" --group site-1 p1_x.jpg p1_y.jpg p1_z.jpg  
*Expected:* On real models: HTTP 422 with code DUPLICATE_FACE_DETECTED and nothing is saved. The test service runs the real models (checked 16 December 2026), so the duplicate should be refused; write down exactly what you see (the code or enrolled).

**Step 25.** Look-alike flag: repeat step 13 and look in the full answer for ambiguous_match.  
*Expected:* The field ambiguous_match is present. It is false for a clear match; it is true only when a second person is almost as close as the best match (you will not see it without two look-alikes).

**Step 26.** In the console open Accuracy and Speed Dashboard.  
*Expected:* You see the tenant's settings in force and the timing of each step. Without a stored evaluation run it says No evaluation run yet (the accuracy figures need a run on your own pictures, which comes later).

**Step 27.** Read the same figures with the key: in the Swagger page press Authorize with your key, open the telemetry group and try GET /v1/telemetry/summary, /v1/telemetry/parameters, /v1/telemetry/evaluations and /v1/telemetry/steps.  
*Expected:* Each answers HTTP 200 with figures of your tenant only and no photos, names or keys. Without the key: HTTP 401.

**Step 28.** Report made later: in the console open Reports. Choose Summary of the period and leave both dates empty (or choose at most 31 days). Under Reports made later press Make this report later.  
*Expected:* A row appears as Waiting, then Done within about a minute (the list refreshes by itself). Dates over 31 days are refused with a message that says so.

**Step 29.** On the Done row press Download, then open the file. Then, under Schedules, choose Every day, 7 days, press Add schedule, and remove it again with Remove.  
*Expected:* A CSV with counts and times only, saved through a link that works for 10 minutes. The schedule shows its next run (02:00 India time) and disappears when removed.

Not part of this test (they need a gate terminal or the capture agent, or a switch that only the platform owner sets): the head-turn and flash-colour challenges, identifying several faces in one photo, and the monthly allowance (it warns at 80 per cent and stops at 100 per cent of your tenant's limit; ask us to set a small limit if you want to see it).


**Step 30.** Dashboard, new figures: open **Dashboard** after your test calls (steps 8 to 18). Look at the tiles and at **Security decision mix**.  
*Expected:* The tile **Enrolled profiles** shows the number of people you enrolled (3, or 4 if step 24 saved a fourth). The tile **Roaming filtered** counts the small-face refusals of step 15. **Security decision mix** is a ring with Matched, Not matched, Refused, Roaming filtered and Spoof blocked; each count is also written next to its colour.

**Step 31.** Recent checks with the person: scroll to **Recent checks**.  
*Expected:* One row for each verify or identify call you made, newest first: the time (India time), the **person** (name and outside ID), the status (Verified, No match, Refused), the detail such as `93% match - verify` or the reason code (for example `ROAMING_TOO_FAR`), and the response time. The identify call of step 13 shows E-003 with a high match. The refusal of step 15 shows the reason and no match percentage. Press a row to see the request id, group and number of photos. Checks made before 16 December 2026 show *Not recognised* (they have no person).

**Step 32.** Filters and search: press **Passed**, then **Roaming**, then **All**. Then type `E-003` (or a name) in the search box and press **Search**.  
*Expected:* **Passed** lists only the matched checks, **Roaming** only the roaming refusals of step 15, **Spoof** none unless a photo was marked not live. The search lists only that person's checks. A search with odd characters (for example a quote mark) is refused with a message and nothing is sent.

**Step 33.** Registered directory: scroll to **Registered directory**.  
*Expected:* The people you enrolled, with name, outside ID, group and state. The search box finds one by name or ID. **Add person** opens the Employee List page. Check that no photo is shown anywhere.

**Step 34.** Delete a person from the directory (use person 4 from step 24, or a person you can afford to lose): press **Delete** on the row, read the question, press **Keep** once, then press **Delete** again and **Yes, erase**.  
*Expected:* **Keep** changes nothing. **Yes, erase** removes the person from the directory with the note "The person was erased." Open **Recent checks** again: the earlier checks of that person now say *Not recognised*, because erasing clears the outside ID from the check record. A verify for that ID answers `USER_NOT_ENROLLED`.

**Step 35.** Viewer (optional, needs a second account that we make for you as a Viewer): sign in as the Viewer and open **Dashboard**.  
*Expected:* The same panels are readable, but there is **no Add person and no Delete** button, and the page says you are a Viewer.

Settings that only the platform owner changes, so they are not tested here: the idle sign-out time (now 60 minutes), the photos per check (one by default; a call with fewer photos than the setting is refused with `INVALID_IMAGE`), and the gate limits you may set for your own groups on **Match Strictness and Policy** (card *Gate limits for each group*; a value outside the allowed range stops the whole save). The nine tenant values of the same page are tested in section 8.


### J. Report

**Step 36.** Fill the Done column of the checklist (`TESTING-CHECKLIST.xlsx`), add notes for anything that failed, and send it to us together with the request_id of any failed call (the helper prints it).  
*Expected:* We receive the checklist.

## 4. What the answers mean

| You see | Meaning |
|---|---|
| `enrolled` | The person was saved (the template is made from the photos). |
| `matched` | The photos are the person asked for (verify), or the best match in the group (identify). |
| `not_matched` | No one in that check is close enough. |
| `similarity` | 0 to 1; higher is more alike. The face is accepted at or above `threshold_used` (0.42 by default). |
| `liveness` | `is_live: True` means the pictures look like a real person in front of the camera, not a photo of a photo. |
| `NO_FACE`, `ROAMING_TOO_FAR`, `TOO_BLURRY`, `TOO_DARK`, `HEAD_TURNED_AWAY` and similar | The picture is not good enough. The `hint` says what to change (step closer, hold still, more light). |
| `INVALID_IMAGE` | The picture could not be read, or the photos are of different sizes. |
| `UNAUTHORIZED` (401) | The key is wrong, revoked or missing. |
| 429 | Too many calls in a minute for the key; wait a minute. |
| `USER_NOT_ENROLLED` | That employee id has no saved face. |
| *Not recognised* (Recent checks) | The check has no person: it was refused before a match, it did not match anyone, it was made before 16 December 2026, or the person was erased. |
| `93% match` (Recent checks) | How close the best candidate (identify) or the asked person (verify) was, 0 to 100. It is a number, not a photo. |
| Roaming filtered | A refusal because of where the face stands (too far, off centre, head turned or tilted), counted apart from spoofs. |

## 5. Tips for good results
- Take the three photos one after another, a moment apart, with the same camera.
- Do not crop or resize one photo of a set differently from the others.
- A photo of a printed photo or a screen is expected to be refused or marked not live. This is the protection working.
- What the service keeps: your people as 512 numbers (not photos) and, for each check, the person's outside ID and the match score. Photos are never kept after the call. Erasing a person removes their numbers and clears their ID from earlier checks.
- Keep the key secret. If it leaks, open **API Keys** and revoke it.

## 6. If something goes wrong
Send us: the step number, the full answer text, and the `request_id`. Do not send the key.

## 7. Testing the API without Swagger (exact address and body for every step)

The API address is **https://recognition-api-production-85723788.up.railway.app**. Every call to `/v1/...` needs the header `X-API-Key: <your key>`. The calls that send photos need `Content-Type: application/json`. A photo is sent as **base64 text** inside the JSON (no line breaks, no `data:` prefix), written `<B64>` below. You do not have to make the base64 yourself: run the helper with `--save-body body.json` and it writes the exact body to a file and sends nothing; then send that file with Postman (Body, raw, JSON) or curl:

```
python fdapi_test.py verify --user E-001 --group site-1 --save-body body.json p1_x.jpg p1_y.jpg p1_z.jpg
curl -X POST "$FDAPI_URL/v1/faces/verify" -H "X-API-Key: $FDAPI_KEY" -H "Content-Type: application/json" --data @body.json
```

The same columns are in the checklist (`TESTING-CHECKLIST.xlsx`, columns E to J).

### 7.0 How a photo goes into a call

The photo is **not** put in the URL. The URL is fixed, for example `POST https://recognition-api-production-85723788.up.railway.app/v1/faces/verify`; the key goes in the header `X-API-Key`; the photos go in the **request body** as **base64 text inside JSON**, in `frames` (2 to 5 photos) or, for `inspect-frame` only, in `image` (one photo). Base64 writes the bytes of a JPEG or PNG as plain text: one long string per photo, no line breaks, no `data:image/jpeg;base64,` prefix.

Example body of a verify call (each string is one whole photo):

```json
{"external_user_id":"E-001","group_id":"site-1","frames":["/9j/4AAQSkZJRgABAQ...(photo 1)","/9j/4AAQSkZJRgABAQ...(photo 2)","/9j/4AAQSkZJRgABAQ...(photo 3)"]}
```

Example body of inspect-frame: `{"image":"/9j/4AAQSkZJRgABAQ...","mode":"verify"}`

Four ways to make and send it:

1. **The helper (easiest).** `python fdapi_test.py verify --user E-001 --group site-1 --save-body body.json a.jpg b.jpg c.jpg` writes `body.json` and sends nothing. Then `curl -X POST "https://recognition-api-production-85723788.up.railway.app/v1/faces/verify" -H "X-API-Key: $FDAPI_KEY" -H "Content-Type: application/json" --data @body.json`.
2. **Postman.** Method POST, the URL of the step. Headers: `X-API-Key` = your key and `Content-Type` = `application/json`. Body: raw, JSON, paste the contents of `body.json`. Send.
3. **By hand.** PowerShell: `[Convert]::ToBase64String([IO.File]::ReadAllBytes("a.jpg"))`; Linux, Mac, Git Bash: `base64 -w0 a.jpg`. Paste the result between the quotes in `frames`.
4. **Your own code (Python).**

```python
import base64, json, urllib.request
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
body = {"external_user_id": "E-001", "group_id": "site-1", "frames": [b64("a.jpg"), b64("b.jpg"), b64("c.jpg")]}
req = urllib.request.Request("https://recognition-api-production-85723788.up.railway.app/v1/faces/verify", json.dumps(body).encode(), {"X-API-Key": KEY, "Content-Type": "application/json"})
print(urllib.request.urlopen(req).read())
```

A **live photo** is not a different file: it is a burst of 2 to 5 photos taken one after another from the camera, all in `frames` (see 7.2). A gate terminal does the same in its own software. Swagger cannot pick a file, so use way 1 or 2. Answers: HTTP 200 with `matched` or `not_matched`, or a documented refusal; HTTP 400 `INVALID_IMAGE` means a photo was not plain base64 or two photos had different sizes; HTTP 401 means the key is missing or wrong.

### 7.0a Turning photos into base64 with the helper img2b64.py

The helper `img2b64.py` (in the same folder as `fdapi_test.py`; Python 3.8 or newer, standard library only) makes the base64 text of your photos, or the whole JSON body of a call. It needs no key and sends nothing. The same steps are in the sheet **Photos to base64** of `TESTING-CHECKLIST.xlsx` and at the top of the Swagger page.

**Where things go.** Put the photos (JPG, JPEG or PNG, each up to 12 MB) in a folder called `photos` next to the helper; the generated files are written to a folder called `base64` next to it (both folders are made for you if missing). You can use other places:

| Place | Default | How to change it |
|---|---|---|
| Your photos (input) | `photos` next to the helper | `--photos <folder>` or the setting `FDAPI_PHOTOS` |
| Generated files (output) | `base64` next to the helper | `--out <folder>` or the setting `FDAPI_BASE64` |
| One photo anywhere | - | give its full path instead of its name |

Example folder (`C:\fdapi-pack`): `img2b64.py`, `fdapi_test.py`, `photos\p1_a.jpg`, `photos\p1_b.jpg`, `photos\p1_c.jpg`; after running, `base64\p1_a.jpg.b64.txt` and so on.

**Steps**
1. Open a terminal in the pack folder; `python img2b64.py -h` prints the help.
2. One text file per photo: `python img2b64.py` (all photos of the folder) or `python img2b64.py p1_a.jpg p1_b.jpg`. Each file `base64\<photo>.b64.txt` is one long line starting `/9j/` (JPEG) or `iVBOR` (PNG).
3. Or the whole body of a call, with the photos inside:

| Call | Command | File written |
|---|---|---|
| Enrol | `python img2b64.py --body enroll --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg` | `base64\enroll-body.json` |
| Verify | `python img2b64.py --body verify --user E-001 --group site-1 b1.jpg b2.jpg b3.jpg` | `base64\verify-body.json` |
| Identify | `python img2b64.py --body identify --group site-1 c1.jpg c2.jpg c3.jpg` | `base64\identify-body.json` |
| Live-person check | `python img2b64.py --body liveness d1.jpg d2.jpg d3.jpg` | `base64\liveness-body.json` |
| Inspect one frame | `python img2b64.py --body inspect --mode verify e1.jpg` | `base64\inspect-body.json` |
| Finish a head turn | `python img2b64.py --body complete --token <challenge_token> t1.jpg t2.jpg t3.jpg` | `base64\complete-body.json` |

4. **Swagger:** open the call, click **Try it out**, authorize with your key, delete the text in **Edit Value**, paste the whole content of the `...-body.json` file, click **Execute**. **curl or Postman:** `curl -X POST "$FDAPI_URL/v1/faces/enroll" -H "X-API-Key: $FDAPI_KEY" -H "Content-Type: application/json" -H "Idempotency-Key: <new text>" --data @base64/enroll-body.json`.

Example run:

```
> python img2b64.py --body enroll --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg
Body written: C:\fdapi-pack\base64\enroll-body.json  (412874 bytes)
Send it to /v1/faces/enroll (Swagger: paste the file content into Edit Value; curl: --data @base64/enroll-body.json).
```

If the helper stops: *Photo not found* (copy the photo into the photos folder or give its full path); *not a JPEG or PNG picture* (export the picture as JPG or PNG); *takes pictures up to 12 MB* (make it smaller); *takes 2 to 5 photos* (inspect takes exactly 1); *also give --user ...* (add the named options).

### 7.1 Per step

Six columns for every step: the **Method** and the **Full URL** to use, the **Headers** to send, the **Body (JSON)**, the **Values and approach**, and **In plain words** what you are doing. The same table is in the checklist (`TESTING-CHECKLIST.xlsx`, columns E to J; Done and Notes are the last two columns).

| Step | Method | Full URL | Headers | Body (JSON) | Values and approach | In plain words |
|---|---|---|---|---|---|---|
| P1 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Only an e-mail address is needed. | Tell us who will be your administrator, so we can e-mail them a sign-in link. |
| P2 | None | - | (none) | (none) | Nothing to call. | Use a normal, up to date browser on a computer that can reach the test addresses. |
| P3 | None | - | (none) | (none) | Nothing to call. | Install a phone app that shows a 6-digit code; it is your second lock when you sign in. |
| P4 | None | - | (none) | (none) | python --version | Python is a small program the helper needs. Check by typing: python --version |
| P5 | None | - | (none) | (none) | Nothing to call. | Only photograph people who said yes. |
| P6 | None | - | (none) | (none) | Nothing to call. | Take a few photos of each person, one after another, same camera, same size. |
| P7 | None | - | (none) | (none) | Nothing to call. | Keep a few poor photos on purpose: a tiny face, a blank picture, two photos of different sizes. We use them to see the service say no. |
| P8 | None | - | (none) | (none) | IDs: letters, digits, - and _ . | Pick a short ID for each person (E-001, E-002 ...) and one site name (site-1). |
| P9 | None | - | (none) | (none) | Nothing to call. | Ask us to switch on the live-person option for your tenant, before step 22. |
| P10 | None | - | (none) | (none) | Nothing to call. | Tell us about your real gate camera; it is not part of this test. |
| 1 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Open the sign-in link from your e-mail. |
| 2 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Choose a password and link your phone app. |
| 3 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Sign in with your e-mail, password and the 6-digit code. |
| 4 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Make a key. A key is the password that your programs use to talk to the service. |
| 5 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Copy the key and keep it safe. It is shown only once. |
| 6 | Browser | https://recognition-api-production-85723788.up.railway.app/docs | (none) | (none) | Swagger shows the list of calls. If it does not work for you, ignore it and use the rows below: they give the exact address and body. | Optional: a web page that lists the calls. You do not need it. |
| 7 | GET | https://recognition-api-production-85723788.up.railway.app/health/live | (none) | (none) | No key needed. Answer: HTTP 200. Also set FDAPI_URL and FDAPI_KEY and run: python fdapi_test.py -h | Get the helper ready and check that the service is awake. |
| 8 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/enroll | X-API-Key: <your key>; Content-Type: application/json; Idempotency-Key: <new text for every enrol call> | {"external_user_id":"E-001","full_name":"Person One","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Register person 1: send their three photos so the service learns the face. |
| 9 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/enroll | X-API-Key: <your key>; Content-Type: application/json; Idempotency-Key: <new text for every enrol call> | {"external_user_id":"E-002","full_name":"Person Two","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | Repeat with E-003 and their own photos. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Register persons 2 and 3 in the same way. |
| 10 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/verify | X-API-Key: <your key>; Content-Type: application/json | {"external_user_id":"E-001","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | Use a NEW set of photos of person 1, not the ones used to enrol. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Ask: is this really person 1? Expect yes. |
| 11 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/verify | X-API-Key: <your key>; Content-Type: application/json | {"external_user_id":"E-001","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | frames are person 2's photos while external_user_id stays E-001. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Try to pass person 2 off as person 1. Expect no. |
| 12 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/verify | X-API-Key: <your key>; Content-Type: application/json | {"external_user_id":"E-999","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | E-999 was never enrolled. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Ask about someone who was never registered. Expect a clear 'not enrolled' answer. |
| 13 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/identify | X-API-Key: <your key>; Content-Type: application/json | {"group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | Optional: top_k, threshold. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Ask: who is this? No name given; the service searches the people of the site. |
| 14 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/identify | X-API-Key: <your key>; Content-Type: application/json | {"group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | Frames are photos of a person who is not enrolled. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Ask who an unknown person is. Expect 'no match'. |
| 15 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/verify | X-API-Key: <your key>; Content-Type: application/json | {"external_user_id":"E-001","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | frames are the very small face photos. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Send a photo where the face is tiny. Expect the service to refuse: too far. |
| 16 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/verify | X-API-Key: <your key>; Content-Type: application/json | {"external_user_id":"E-001","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | frames: the blank or dark picture, twice. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Send an empty or black picture. Expect: no face found. |
| 17 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/verify | X-API-Key: <your key>; Content-Type: application/json | {"external_user_id":"E-001","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | frames: two photos of different pixel sizes. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Send two photos of different sizes. Expect an 'invalid image' refusal. |
| 18 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/verify | X-API-Key: <your key with one character changed> | {"external_user_id":"E-001","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | Any call will do. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Use a wrong key on purpose. Expect HTTP 401 (not allowed). |
| 19 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Press refresh if needed. | Open Dashboard and Tenant Usage and see your test calls counted. |
| 20 | None | - | (none) | (none) | Nothing to call. | Note how many seconds each call took (the helper prints it). |
| 21 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/inspect-frame | X-API-Key: <your key>; Content-Type: application/json | {"image":"<B64>","mode":"verify"} | ONE photo, in the field image (not frames). mode is verify or enroll. Since R128 it uses the same limits as verify. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Ask the service: is this one picture good enough to send? It answers yes or no and tells you what to fix. |
| 22 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/liveness | X-API-Key: <your key>; Content-Type: application/json | {"frames":["<B64>","<B64>","<B64>"]} | 2 to 5 photos of a live face taken one after another. Needs the option switched on (P9), otherwise HTTP 403 FEATURE_NOT_ENABLED. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Ask: is a real, live person in front of the camera (not a photo of a photo)? |
| 23 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Console, Reports. | Download a small report of your calls as a file. |
| 24 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/enroll | X-API-Key: <your key>; Content-Type: application/json; Idempotency-Key: <new text for every enrol call> | {"external_user_id":"E-004","full_name":"Person Four","group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | Frames are person 1's second photo set. Expect HTTP 422 DUPLICATE_FACE_DETECTED. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Try to register the same face under a new ID. The service should refuse. |
| 25 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/identify | X-API-Key: <your key>; Content-Type: application/json | {"group_id":"site-1","frames":["<B64>","<B64>","<B64>"]} | Look for ambiguous_match in the answer. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Repeat step 13 and look for a flag that says two people look alike. |
| 26 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Look at the Accuracy and Speed Dashboard. |
| 27 | GET | https://recognition-api-production-85723788.up.railway.app/v1/telemetry/summary | X-API-Key: <your key> | (none) | Also GET .../v1/telemetry/parameters, .../v1/telemetry/evaluations, .../v1/telemetry/steps (same header, no body). Without the key: HTTP 401. | Read your own figures (counts and timings) with the key instead of the console. |
| 28 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Ask for a report to be made later and wait for it. |
| 29 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Download the finished report and try a daily schedule. |
| 30 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Look at the new tiles on the Dashboard. |
| 31 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Look at the list of recent checks and open a row. |
| 32 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Use the buttons and the search on the recent checks. |
| 33 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Look at the list of registered people. |
| 34 | DELETE | https://recognition-api-production-85723788.up.railway.app/v1/faces/E-003 | X-API-Key: <your key> | (none) | Console way: Dashboard, Delete, confirm (needs no key). API way needs a key with the erase scope; a normal key answers HTTP 403. | Remove a person and all their face data. The service asks first in the console. |
| 35 | Browser | https://console-production-57a0ab39.up.railway.app | (none) | (none) | Done in the browser, no API call. | Sign in as a viewer: you can read but not change. |
| 36 | None | - | (none) | (none) | Nothing to call. | Fill the Done column and send the sheet back to us. |
| Live photo 1 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/liveness | X-API-Key: <your key>; Content-Type: application/json | {"frames":["<B64>","<B64>","<B64>"]} | Same as step 22. <B64> is one photo written as base64 text (see the sheet How to send a photo). Easiest: add --save-body body.json to the helper and it writes the body for you. | Is a live person there? Send a short burst of photos. |
| Live photo 2 | POST | https://recognition-api-production-85723788.up.railway.app/v1/sessions/challenge | X-API-Key: <your key> | (none, or {}) | Add ?flash=true to the URL for a flash sequence. Answer holds data.challenge_id. Then put "challenge_id":"<that id>" in the body of liveness, verify or identify. Helper: python fdapi_test.py challenge | Ask the service for a one-time ticket for this capture session, then quote it in the next call. |
| Live photo 3 | POST | https://recognition-api-production-85723788.up.railway.app/v1/faces/challenge-complete | X-API-Key: <your key>; Content-Type: application/json | {"challenge_token":"<token from the refusal>","frames":["<B64>","<B64>","<B64>"]} | Only after a check was refused with HTTP 422 HEAD_TURN_CHALLENGE_REQUIRED. The token is in error.details.challenge_token. Send 2 to 5 NEW photos taken while the head turns, within about 35 seconds; the token works once. Helper: python fdapi_test.py complete --token <token> t1.jpg t2.jpg t3.jpg | The service asked the person to turn their head. Send the photos taken during the turn to finish the check. |

### 7.1a The enrol body, field by field (steps 8 and 9)

Swagger (`/docs`, section **faces**, `POST /v1/faces/enroll`) fills the body with `null` and the word `"string"`. That body does not work as it is: it has no photo and the three required fields hold the word "string". Replace each field as below. A field set to `null` is the same as leaving it out. The same table is in the sheet **Enrol body fields** of `TESTING-CHECKLIST.xlsx`.

| Parameter | Value to enter | Required? | In plain words |
|---|---|---|---|
| `frames` | `["<base64 of photo 1>", "<base64 of photo 2>", "<base64 of photo 3>"]` | One of `frames` or `image` | The enrolment photos of one person: 2 to 5 photos (the test uses 3), each written as base64 text. If both `frames` and `image` are sent, `frames` wins. |
| `image` | `null` (or one base64 text, when you send a single photo instead of `frames`) | One of `frames` or `image` | A single photo as base64 text; use it only when you do not send `frames`. |
| `ir_image` | `null` | No | An infrared photo from a second camera. The test PC has none, so leave it null. |
| `challenge_id` | `null` | No | The number of a live-person challenge (from `POST /v1/sessions/challenge`) when the photos were taken under it. Not used in the enrolment test. If used: 16 to 128 letters, digits, dash or underscore. |
| `external_user_id` | `E-001` (then `E-002`, `E-003`) | Yes | The employee id in your own system. 1 to 64 characters; starts with a letter or digit; then letters, digits and `. _ : @ -` only. The same id cannot be enrolled twice in a tenant. |
| `full_name` | `Person One` | Yes | The name as it should appear in lists. 1 to 200 characters of plain text. |
| `group_id` | `site-1` | Yes | The site or gate group. 1 to 64 characters: letters, digits, dash or underscore (no spaces). Use the same text for every person of the same site. |
| `metadata` | `null` (or for example `{"department": "Finance", "badge": "B-17"}`) | No | Extra details kept with the person: up to 20 entries; each name 1 to 40 characters (letters, digits `. _ -`); each value up to 200 characters; under 4000 bytes in all. |
| `require_liveness` | `null` (or `true` / `false`, without quotes) | No | `null` follows the tenant's own setting; `true` forces the live-person check for this enrolment; `false` skips it. It must be the word true or false, not the text "true". |

Ready to use (3 photos, no extras): `{"external_user_id": "E-001", "full_name": "Person One", "group_id": "site-1", "frames": ["<B64>", "<B64>", "<B64>"]}`. Replace each `<B64>` with one photo as base64 text. The headers are `X-API-Key`, `Idempotency-Key` (a new text for every enrol call) and `Content-Type: application/json`.

### 7.2 How to test a live photo

There are three ways; the first needs no extra call.

1. **Inside every check.** `verify` and `identify` look at the burst you send (2 to 5 photos taken one after another) and answer with the liveness result in the same reply. Nothing else to call.
2. **On its own:** `POST /v1/faces/liveness` with `{"frames":["<B64>","<B64>","<B64>"]}`. It answers `is_live` true or false. It needs the capability switched on for your tenant (otherwise 403 FEATURE_NOT_ENABLED).
3. **With a challenge.** `POST /v1/sessions/challenge` (add `?flash=true` for a flash sequence) answers a `challenge_id` that you pass as `"challenge_id"` in the body of liveness, verify or identify. If a check is refused with **422 HEAD_TURN_CHALLENGE_REQUIRED**, the answer holds a `challenge_token`; send `POST /v1/faces/challenge-complete` with `{"challenge_token":"...","frames":[2 to 5 new photos taken while the head turns]}` within about 35 seconds. The token works once and the answer is the answer of the check that was refused.

Helper: `python fdapi_test.py liveness a.jpg b.jpg c.jpg`, `python fdapi_test.py challenge`, `python fdapi_test.py complete --token <token> t1.jpg t2.jpg t3.jpg`.


## 8. Match Strictness and Policy page: the nine values (release R133)

For the tenant Administrator. The page is **Match Strictness and Policy** in the console. Since 23 December 2026 (release R133) it holds nine values in two groups. Your values are applied after your own test (section 9); see `Docs/releases/R133/CUSTOMER-RELEASE-NOTE-R133.html`.

| Group | Name on the page | Standard | Allowed range | Values prepared for your tenant |
|---|---|---|---|---|
| Matching and the live-person check | Match strictness | 0.42 | 0.30 to 0.60 | 0.50 |
| | Minimum face size (pixels) | 80 | 40 to 300 | 60 |
| | Largest head angle (degrees) | 25 | 5 to 45 | 35 |
| | Live-person pass mark | 0.58 | 0.45 to 0.95 | 0.50 |
| Photo quality limits | Smallest face height (percent of the picture) | 20 | 5 to 60 | 15 |
| | Largest distance from the centre (percent) | 25 | 10 to 50 | 35 |
| | Largest head turn left or right (degrees) | 25 | 5 to 45 | 35 |
| | Largest head nod up or down (degrees) | 20 | 5 to 45 | 35 |
| | Largest head roll (degrees) | 20 | 5 to 45 | 25 |

The lowest live-person pass mark is 0.45 (before R133 it was 0.58). It is a platform setting that only the platform owner changes.

**Step 8.1.** Sign in as the tenant Administrator and open **Match Strictness and Policy**.  
*Expected:* two groups, "Matching and the live-person check" (four fields) and "Photo quality limits" (five fields). Each field shows its allowed range. A Viewer sees the page as read-only or is refused.

**Step 8.2.** Before anything is saved, check that the page shows the standard values from the table above (the line "No change has been saved yet. The standard values are in use.").  
*Expected:* nine values equal to the Standard column.

**Step 8.3.** Press **Fill in the values for photos from phones**.  
*Expected:* the form fills with the values of the last column (0.50, 60, 35, 0.50, 15, 35, 35, 35, 25). The note says that nothing is sent until you ask for approval. Do not ask yet unless we agreed that you may.

**Step 8.4.** Change one value to a number outside its range (for example Smallest face height 70, or Live-person pass mark 0.40).  
*Expected:* the page names the field and stops; nothing is sent.

**Step 8.5.** Change one value inside its range, write a reason (3 to 300 characters) and press the button to ask for approval.  
*Expected:* a request is made and the page says it waits for the platform administrator. The values in use do not change yet.

**Step 8.6.** After the platform administrator approves (or sets) the values, reload the page.  
*Expected:* the page shows the new values and "Last changed on ... (IST)". The change reaches the device API within about 30 seconds. Who asked, who decided and the old and new values are recorded and listed in **Parameter history**.

**Step 8.7.** Send a photo that was refused before (for example head tilted up by about 30 degrees, or a face that fills about 17 percent of the picture height) once the new values are in use.  
*Expected:* it passes the photo checks. A blurry photo, a photo with two faces and a face under 60 pixels are still refused.

**Step 8.8.** To go back, ask us for the standard values.  
*Expected:* the page shows the standard values within about 30 seconds of our approval; people already enrolled stay enrolled.

## 9. Test for strangers and fake photos

Purpose: to show that the lower live-person pass mark (0.50) and the match line (0.50) accept no stranger and no fake photo. We switch these two values on for your tenant after you send us this result. Use only people who agreed to be photographed.

What you need: your key (steps 7 to 9), a group id, about 100 people who are **not enrolled** (strangers), about 50 **fake attempts**, and the helper `fdapi_test.py` (or the Swagger page).

**Strangers (about 100 people not enrolled)**

**Step 9.1.** Take two to five photos of each stranger, one after another, from the same phone. Send them as an identify: `python fdapi_test.py identify --group site-1 s001_a.jpg s001_b.jpg s001_c.jpg`.  
*Expected:* outcome `not_matched` for every stranger. Write down any person for whom the outcome is `matched` (a wrong accept) with the request_id.

**Step 9.2.** Send the same strangers as a verify against an enrolled person's ID (use one fixed enrolled person, or the next person in the list): `python fdapi_test.py verify --user E-001 --group site-1 s001_a.jpg s001_b.jpg s001_c.jpg`.  
*Expected:* outcome `not_matched` for every stranger. A look-alike family member is a useful test; write the result.

**Fake photos (about 50 attempts)**

**Step 9.3.** Print a photo of an enrolled person (normal paper, about the size of a face). Hold it in front of the camera and take two to five photos. Make about 25 attempts, with different people, different print sizes and different hands holding it. Send each as a verify for that person: `python fdapi_test.py verify --user E-001 --group site-1 f001_a.jpg f001_b.jpg f001_c.jpg`.  
*Expected:* every attempt is refused or marked not live (for example `is_live` false, or a refusal that names a spoof reason such as `SPOOF_DETECTED_MULTI_FRAME_PAD`, or a request to turn the head (`HEAD_TURN_CHALLENGE_REQUIRED`) that the fake photo cannot answer). None is `matched`.

**Step 9.4.** Show a photo of an enrolled person on a phone or tablet screen. Take two to five photos of the screen. Make about 25 attempts, with different screens and different brightness. Send each as a verify for that person.  
*Expected:* every attempt is refused or marked not live. None is `matched`.

**Step 9.5.** Optional, if the live-person capability is switched on for your tenant (prerequisite P9): send three fake photos to the stand-alone call `python fdapi_test.py liveness f001_a.jpg f001_b.jpg f001_c.jpg`.  
*Expected:* `is_live` is false.

**Step 9.6.** Control: send a few real live photos of enrolled people (for example 20 of those you enrolled) as verify.  
*Expected:* most pass. This shows the checks are not simply refusing everything.

**Pass criteria**

| What | Pass when |
|---|---|
| Strangers (steps 9.1, 9.2) | No stranger is accepted: 0 `matched` in about 100 people. |
| Printed photos (step 9.3) | None is accepted as live, and none is `matched`. |
| Phone or screen photos (step 9.4) | None is accepted as live, and none is `matched`. |

Send us the filled checklist (write the counts and any notes for steps 9.1 to 9.6 in the **Notes** column of the rows R133-9.1 to R133-9.6 of the checklist (version 2.0 of the checklist; its yellow rows are the new ones), or in a copy of the pass table above), the count of each kind of attempt and the request_id of any call that was accepted when it should not have been. If any stranger or fake photo is accepted, we do not switch on the lower live-person pass mark and we talk with you first.


## 10. Before and after switching on: cautions and a pilot (release R133)

Read section 10 of the customer release note (`Docs/releases/R133/CUSTOMER-RELEASE-NOTE-R133.md`) first. These steps are the last rows of the checklist (R133-10.1 to R133-10.3, yellow).

**Step 10.1.** Read the cautions and risks: head angle, face size and position, the live-person pass mark 0.50, the match line 0.50, and why stored photos are not proof that a person was present.  
*Expected:* you have read it and agree which gates may use the looser values.

**Step 10.2.** Choose a pilot: one gate or group for the first two weeks. Name the gates where a wrong acceptance matters most; they keep the standard values (or a stricter limit for that group).  
*Expected:* the pilot group and the strict gates are written in Notes.

**Step 10.3.** After the values are switched on, note each week for two weeks the share of people not found (Dashboard) and any person accepted who should not have been (with the request_id).  
*Expected:* you send us the numbers after two weeks. A wrong acceptance is reported at once and we set the standard values back within about 30 seconds.
