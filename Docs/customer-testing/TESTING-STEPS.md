# FaceDetectAPI - testing steps for the tenant

Version 0.2 - 10 December 2026. For the tenant administrator and the technical person who tests. Product: FaceDetectAPI (FDAPI). Customer: ABC (placeholder).

## 1. What you will do
You will sign in to the console, make an API key, enrol three people with photos, check them (verify), find them (identify), and see that wrong or poor pictures are refused. About 90 minutes (steps 21, 22 and 23 are optional).

| What | Address |
|---|---|
| Console (sign in, keys, dashboard) | https://console-production-57a0ab39.up.railway.app |
| Device API (the calls) | https://recognition-api-production-85723788.up.railway.app |
| Swagger page of the API | https://recognition-api-production-85723788.up.railway.app/docs |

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
*Expected:* The page lists the calls; you can try them there instead of the helper.


### C. Prepare

**Step 7.** Download the pack (`fdapi_test.py` and your photos in one folder). Set the key and address: PowerShell `$env:FDAPI_KEY = "fdk_..."` and `$env:FDAPI_URL = "https://recognition-api-production-85723788.up.railway.app"`; Linux, Mac or Git Bash `export FDAPI_KEY="fdk_..."` and `export FDAPI_URL="https://recognition-api-production-85723788.up.railway.app"`.  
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
*Expected:* Your calls are counted; matched and not matched appear.

**Step 20.** Note the time each call took (the helper prints it) and any call that surprised you.  
*Expected:* Usually a few seconds per call on this test service (the first call after a quiet period can be slower).

**Step 21.** Frame guidance: ask whether one picture is good enough before sending it: `python fdapi_test.py inspect --mode verify p1_x.jpg`, then the same with the very small face photo.  
*Expected:* A good picture: `ready: True`. The small face: `ready: False`, code `ROAMING_TOO_FAR` and the hint `Step closer.`

**Step 22.** Live-person check on its own (after we switched it on, P9): `python fdapi_test.py liveness p1_x.jpg p1_y.jpg p1_z.jpg`  
*Expected:* Outcome `live`, `is_live: True`. Without the switch: HTTP 403, `FEATURE_NOT_ENABLED`.

**Step 23.** Reports (optional): in the console open **Reports**. Choose *Checks by day*, a **From** and **To** date of today (a period is at most 31 days), leave **Gate** as All gates, press **Download CSV**, and open the file.  
*Expected:* A CSV file with counts and times of your test calls and no photos, names or keys. The file name holds the report type and the dates.


### I. Report

**Step 24.** Fill the Done column of the checklist (`TESTING-CHECKLIST.xlsx`), add notes for anything that failed, and send it to us together with the request_id of any failed call (the helper prints it).  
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

## 5. Tips for good results
- Take the three photos one after another, a moment apart, with the same camera.
- Do not crop or resize one photo of a set differently from the others.
- A photo of a printed photo or a screen is expected to be refused or marked not live. This is the protection working.
- Keep the key secret. If it leaks, open **API Keys** and revoke it.

## 6. If something goes wrong
Send us: the step number, the full answer text, and the `request_id`. Do not send the key.
