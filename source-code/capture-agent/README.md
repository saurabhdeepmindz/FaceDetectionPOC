# FaceDetectAPI capture agent (USB camera)

A small Python program for the gate PC. It pairs once with the **pairing code** shown in the console (Devices page), keeps its own **device key** in the operating system's credential store, and for each person runs: one-time challenge, the photos (one by default; `--photos 1` to `5` or the environment value `FDAPI_PHOTOS_PER_CHECK`), one identify call, the result on screen. If the server finds the burst borderline it asks for one **head turn**: the agent prints which way to turn, waits a second, takes 5 photos 0.4 second apart while the head turns, and sends them once with the one-time token (R107).

The device key can only make device calls (`recognize` scope). It cannot reach any administrator route. If the PC is lost, revoke the device in the console; the key stops working within about a minute.

## Install (Windows or Linux PC with a USB camera)
1. Python 3.10 or newer.
2. `pip install ./capture-agent[camera,store]` (OpenCV for the camera, `keyring` for the credential store). Without `keyring` the key is kept in a private file in your user folder and the agent says so.

## Use
1. In the console (Tenant Administrator): **Devices > Add device**, type `USB camera`. Copy the pairing code (valid 15 minutes, shown once).
2. On the PC: `fdapi-agent pair --admin-url https://<console-address> --recognition-url https://<device-api-address>` and type the code.
3. One person: `fdapi-agent check --group <group>`. A queue of people: `fdapi-agent watch --group <group>` (press Enter for each person, `q` to stop).
4. Without a camera, to try it: `--from-folder <folder with .jpg files>`.
5. To remove the key from this PC: `fdapi-agent forget` (then revoke the device in the console).

### Flash colours (optional)
`fdapi-agent check --group <group> --flash` asks the server for four colours, fills this PC's screen with each one in turn and takes one photo while it is lit. The server checks that the face took on each colour, which a recording or a held picture does not do. It needs a screen and tkinter (included with Python on Windows); use it where the person stands in front of the screen. Without `--flash` nothing changes.

## Rules it keeps
- Only `https://` addresses (plain `http://` only for `localhost`).
- The key is sent only in the `X-API-Key` header, never printed, logged or put on the command line.
- A result it cannot read is shown as "not recognised", never as a pass.
- Each check asks for a fresh challenge (valid 45 seconds, used once).
- A head-turn request is followed once, only if its token and direction are in the expected form; a failed turn is shown as "not recognised" and never retried; a second request is not followed.

## Not in this version
Showing the person a live preview; opening a door; client certificates or signed requests (later credential kinds); other cameras (RTSP, vendor SDKs: add a class that implements `FrameSource`).

## Tests
`python -m pytest capture-agent/tests` (no camera or network needed). The server's own tests check that the agent's request body is accepted by the real request schema.
