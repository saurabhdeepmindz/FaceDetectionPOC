# The capture agent for a USB camera (R72)

Version 0.1 - written 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Audience: the person who installs the agent on a gate PC, and the Tenant Administrator who pairs it.

The agent is a small Python program in `source-code/capture-agent/` (readme there). It does the same steps for every person: ask the device API for a one-time challenge, take the photos (one by default; `--photos 1` to `5`, or the environment value `FDAPI_PHOTOS_PER_CHECK`; the server's own minimum is `FDAPI_RECOGNITION_PHOTOS_PER_CHECK`, R124), send them with the challenge, show the result.

## What you need
- A PC (Windows or Linux) with a USB camera and Python 3.10 or newer.
- The address of the device API (recognition API) and of the console. Both must be `https://` (plain `http://` works only on the same PC, for a test).
- A Tenant Administrator in the console.

## Steps
1. Install: `pip install ./capture-agent[camera,store]` (OpenCV for the camera, `keyring` for the operating system's credential store).
2. In the console open **Devices**, choose **Add device**, type **USB camera**, give it a name. The page shows a **pairing code once** (valid 15 minutes).
3. On the PC: `fdapi-agent pair --admin-url https://<console> --recognition-url https://<device-api>` and type the code. The agent prints the device name and where it kept the key; **it never prints the key**.
4. Check one person: `fdapi-agent check --group <group>`. For a queue: `fdapi-agent watch --group <group>` (Enter for each person, `q` to stop).
5. The Devices page now shows the device as active with its **last seen** time, and the check log names the device.

## Lost or replaced PC
Revoke the device in the console (Devices > Revoke). The key stops working within about a minute. On the old PC, if you still have it: `fdapi-agent forget`. Pair the new PC with a new device.

## What the person at the gate sees
`Recognised: <employee id> (similarity 0.93)`, `Not recognised.`, `Not recognised. The live-person check did not pass.`, or a plain sentence about the problem (camera, network, not allowed, too many checks). A result the agent cannot read is never shown as a pass.

## Limits of this version
- It prints the result on the screen of the PC; it does not open a door or call another system.
- No live preview; the person looks at the camera when asked.
- The device API runs on stand-ins until the real models arrive, so the answers are for the flow, not for accuracy.
- Client certificates and signed requests (other credential kinds) come later.
