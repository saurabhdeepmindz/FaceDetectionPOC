"""
Command line of the agent.
  fdapi-agent pair  --admin-url https://console.example.org --code ABCD-1234
  fdapi-agent check --recognition-url https://api.example.org --group main        (one person)
  fdapi-agent watch --recognition-url https://api.example.org --group main        (press Enter for each person, q to stop)
  fdapi-agent forget                                                              (removes the stored key from this PC)
"""
from __future__ import annotations

import argparse
import getpass
import os
import sys
from collections.abc import Callable, Sequence

from fdapi_agent import __version__
from fdapi_agent.agent import CaptureAgent, CheckResult
from fdapi_agent.api_client import ApiClient, ApiError
from fdapi_agent.credential_store import CredentialStore, CredentialStoreError
from fdapi_agent.flash_screen import FlashScreen, FlashScreenError, TkFlashScreen
from fdapi_agent.frame_source import FolderSource, FrameSource, FrameSourceError, UsbCameraSource

SourceFactory = Callable[[argparse.Namespace], FrameSource]


def photos_default() -> int:
    """The photos for each check when `--photos` is not given: FDAPI_PHOTOS_PER_CHECK (1 to 5) or 1 (ABC's terminal sends one photo). A bad value is ignored."""
    try:
        wanted = int(os.environ.get("FDAPI_PHOTOS_PER_CHECK", "1"))
    except ValueError:
        return 1
    return wanted if 1 <= wanted <= 5 else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fdapi-agent", description="FaceDetectAPI capture agent for a USB camera.")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    pair = sub.add_parser("pair", help="exchange the pairing code from the console for this PC's device key")
    pair.add_argument("--admin-url", required=True)
    pair.add_argument("--recognition-url", required=True, help="kept with the key so later commands need no address")
    pair.add_argument("--code", help="the pairing code; asked for when left out")
    for name in ("check", "watch"):
        run = sub.add_parser(name, help="one check" if name == "check" else "one check each time Enter is pressed")
        run.add_argument("--recognition-url", help="defaults to the address stored at pairing")
        run.add_argument("--group", required=True, help="the group to look in (as set in the console)")
        run.add_argument("--camera", type=int, default=0)
        run.add_argument("--photos", type=int, default=photos_default(), choices=range(1, 6), help="photos taken for each check (1 to 5); the default is 1 or the value of FDAPI_PHOTOS_PER_CHECK")
        run.add_argument("--flash", action="store_true", help="show four colours on this screen while the photos are taken (the server then checks that the face takes on each colour)")
        run.add_argument("--from-folder", help="use the .jpg files of a folder instead of the camera (demo)")
    sub.add_parser("forget", help="remove the stored device key")
    return parser


def _source(args: argparse.Namespace) -> FrameSource:
    return FolderSource(args.from_folder) if args.from_folder else UsbCameraSource(args.camera)


def _show(result: CheckResult, out) -> None:
    score = f" (similarity {result.score:.2f})" if result.score is not None else ""
    ref = f"  [request {result.request_id}]" if result.request_id else ""
    print(f"{result.message}{score}  {result.seconds:.1f}s{ref}", file=out)


def main(argv: Sequence[str] | None = None, store: CredentialStore | None = None, client_factory: Callable[..., ApiClient] = ApiClient,
         source_factory: SourceFactory = _source, flash_factory: Callable[[], FlashScreen] = TkFlashScreen, ask: Callable[[str], str] = getpass.getpass, out=None, read_line: Callable[[], str] = input) -> int:
    out = out or sys.stdout
    args = build_parser().parse_args(argv)
    store = store or CredentialStore()
    try:
        if args.command == "forget":
            store.forget()
            print("The device key was removed from this PC. Revoke the device in the console as well.", file=out)
            return 0
        if args.command == "pair":
            code = args.code or ask("Pairing code: ")
            answer = client_factory(args.admin_url, None).pair(code)
            record = {"device_key": answer["device_key"], "recognition_url": args.recognition_url, "device_id": str(answer.get("device_id", "")), "name": str(answer.get("name", ""))}
            if isinstance(answer.get("signing_secret"), str):
                record["signing_secret"] = answer["signing_secret"]  # kept beside the key; later calls are signed
            store.save(record)
            print(f"Paired as '{answer.get('name', '')}'. The key is kept in {store.where}.", file=out)
            return 0
        record = store.load()
        if record is None:
            print("This PC is not paired. Run: fdapi-agent pair", file=out)
            return 2
        extra = {"signing_secret": record["signing_secret"]} if record.get("signing_secret") else {}
        client = client_factory(None, args.recognition_url or record.get("recognition_url"), record["device_key"], **extra)
        source = source_factory(args)
        agent = CaptureAgent(client, source, args.group, photos=args.photos, say=lambda text: print(text, file=out), flash=flash_factory() if args.flash else None)
        try:
            if args.command == "check":
                result = agent.check_once()
                _show(result, out)
                return 0 if result.status != "error" else 1
            print("Press Enter for each person, q then Enter to stop.", file=out)
            while read_line().strip().lower() != "q":
                _show(agent.check_once(), out)
            return 0
        finally:
            source.close()
    except (ApiError, FrameSourceError, CredentialStoreError, FlashScreenError) as error:
        print(str(error), file=out)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
