"""Tests of the capture agent with a fake transport and a fake camera: no network, no camera."""
import base64
import io
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fdapi_agent.agent import CaptureAgent  # noqa: E402
from fdapi_agent.api_client import ApiClient, ApiError, checked_base, identify_body  # noqa: E402
from fdapi_agent.cli import main  # noqa: E402
from fdapi_agent.credential_store import CredentialStore  # noqa: E402
from fdapi_agent.frame_source import FolderSource, FrameSource, FrameSourceError  # noqa: E402


class Server:
    def __init__(self, identify=None, status=None):
        self.calls, self.identify, self.status = [], identify, status or {}

    def __call__(self, method, url, headers, body, timeout):
        self.calls.append((method, url, dict(headers), json.loads(body) if body else None))
        path = url.split("//", 1)[1].split("/", 1)[1]
        if path in self.status:
            return self.status[path], json.dumps({"error": {"code": "X", "message": "No."}}).encode()
        if path.endswith("devices/pair"):
            return 200, json.dumps({"device_key": "fdd_secret", "device_id": "d1", "name": "Gate PC"}).encode()
        if path.endswith("sessions/challenge"):
            return 200, json.dumps({"request_id": "r1", "data": {"challenge_id": "c" * 20, "expires_at": "x"}}).encode()
        return 200, json.dumps(self.identify or {"request_id": "r2", "data": {"matched": False, "liveness": {"is_live": True}}}).encode()


class Camera(FrameSource):
    def __init__(self, fail=False):
        self.fail, self.closed = fail, False

    def burst(self, count, gap_seconds):
        if self.fail:
            raise FrameSourceError("Camera 0 could not be opened.")
        return [b"jpeg%d" % i for i in range(count)]

    def close(self):
        self.closed = True


MATCH = {"request_id": "r2", "data": {"matched": True, "best_match": {"external_user_id": "emp-7", "similarity": 0.91}, "best_similarity": 0.91, "liveness": {"is_live": True}}}


def agent(server, camera=None, photos=1):
    return CaptureAgent(ApiClient(None, "https://api.example.org", "fdd_secret", server), camera or Camera(), "main", photos=photos, gap_seconds=0)


class TestCheck:
    def test_challenge_then_burst_then_identify_with_the_key_only_in_the_header(self):
        server = Server(MATCH)
        result = agent(server, photos=3).check_once()
        assert result.status == "recognised" and result.employee_id == "emp-7" and result.score == 0.91
        assert [c[1].rsplit("/v1", 1)[1] for c in server.calls] == ["/sessions/challenge", "/faces/identify"]
        assert all(c[2]["X-API-Key"] == "fdd_secret" for c in server.calls)
        body = server.calls[1][3]
        assert body["challenge_id"] == "c" * 20 and body["group_id"] == "main" and len(body["frames"]) == 3
        assert "fdd_secret" not in json.dumps(body)
        assert base64.b64decode(body["frames"][0]) == b"jpeg0"

    def test_a_non_match_is_not_recognised_and_a_failed_live_check_says_so(self):
        assert agent(Server()).check_once().message == "Not recognised."
        live = {"request_id": "r", "data": {"matched": False, "liveness": {"is_live": False}}}
        assert "live-person" in agent(Server(live)).check_once().message

    def test_an_unreadable_answer_is_never_a_pass(self):
        for odd in ({"data": {"matched": "yes"}}, {"data": None}, {}, {"data": {"matched": True, "best_match": {}}}):
            assert agent(Server(odd)).check_once().status == "not_recognised"

    def test_a_camera_that_cannot_open_is_an_error_with_a_plain_message(self):
        result = agent(Server(), Camera(fail=True)).check_once()
        assert result.status == "error" and "could not be opened" in result.message

    @pytest.mark.parametrize("status,words", [(401, "not allowed"), (403, "not allowed"), (429, "Too many"), (503, "not ready")])
    def test_refusals_are_told_in_words(self, status, words):
        result = agent(Server(status={"v1/faces/identify": status})).check_once()
        assert result.status == "error" and words in result.message

    def test_a_missing_key_is_not_paired(self):
        client = ApiClient(None, "https://api.example.org", None, Server())
        with pytest.raises(ApiError) as caught:
            client.challenge()
        assert caught.value.kind == "not_paired"


class TestPhotosPerCheck:
    def test_one_photo_goes_as_image_and_several_as_frames(self):
        from fdapi_agent.api_client import identify_body
        one, many = identify_body([b"a"], "c" * 20, "g"), identify_body([b"a", b"b"], "c" * 20, "g")
        assert "image" in one and "frames" not in one and "frames" in many and "image" not in many

    def test_the_default_is_one_photo_and_the_environment_can_change_it(self, monkeypatch):
        from fdapi_agent.cli import photos_default
        monkeypatch.delenv("FDAPI_PHOTOS_PER_CHECK", raising=False)
        assert photos_default() == 1
        for given, wanted in (("3", 3), ("0", 1), ("9", 1), ("x", 1)):
            monkeypatch.setenv("FDAPI_PHOTOS_PER_CHECK", given)
            assert photos_default() == wanted

    def test_a_single_photo_check_takes_one_picture(self):
        server = Server()
        agent(server, Camera()).check_once()
        assert server.calls[-1][3]["image"] and "frames" not in server.calls[-1][3]


class TestSignedCalls:
    def test_a_device_with_a_signing_secret_sends_a_signature_and_never_the_key(self):
        server = Server()
        client = ApiClient(None, "https://api.example.org", "fdd_abc.secretpart", server, signing_secret="s3cret")
        client.challenge()
        headers = server.calls[0][2] if isinstance(server.calls[0], tuple) else {}
        assert headers.get("X-Device-Key-Id") == "fdd_abc" and len(headers.get("X-Signature", "")) == 64
        assert "X-API-Key" not in headers and "secretpart" not in str(headers)


def turn_error(direction="turn_left", token="t" * 32):
    return json.dumps({"request_id": "r", "error": {"code": "HEAD_TURN_CHALLENGE_REQUIRED", "message": "m", "details": {"challenge_token": token, "direction": direction}}}).encode()


class TurnServer(Server):
    """identify answers with the head-turn challenge; challenge-complete answers `complete`."""

    def __init__(self, complete=None, challenge=None, complete_status=200):
        super().__init__()
        self.complete, self.challenge, self.complete_status = complete or MATCH, challenge or turn_error(), complete_status

    def __call__(self, method, url, headers, body, timeout):
        path = url.split("//", 1)[1].split("/", 1)[1]
        if path.endswith("faces/identify"):
            self.calls.append((method, url, dict(headers), json.loads(body)))
            return 422, self.challenge
        if path.endswith("challenge-complete"):
            self.calls.append((method, url, dict(headers), json.loads(body)))
            return self.complete_status, json.dumps(self.complete).encode() if self.complete_status == 200 else json.dumps({"error": {"code": self.complete.get("code", "X"), "message": "No."}}).encode()
        return super().__call__(method, url, headers, body, timeout)


def turning_agent(server, said):
    return CaptureAgent(ApiClient(None, "https://api.example.org", "fdd_secret", server), Camera(), "main", gap_seconds=0, say=said.append, settle_seconds=0)


class TestHeadTurn:
    def test_a_challenge_is_followed_once_with_the_token_and_a_longer_burst(self):
        server, said = TurnServer(), []
        result = turning_agent(server, said).check_once()
        assert result.status == "recognised" and result.employee_id == "emp-7"
        assert [c[1].rsplit("/v1", 1)[1] for c in server.calls] == ["/sessions/challenge", "/faces/identify", "/faces/challenge-complete"]
        body = server.calls[2][3]
        assert body["challenge_token"] == "t" * 32 and len(body["frames"]) == 5 and set(body) == {"challenge_token", "frames"}
        assert server.calls[2][2]["X-API-Key"] == "fdd_secret" and "fdd_secret" not in json.dumps(body)

    def test_the_person_is_told_the_side_in_plain_words(self):
        said = []
        turning_agent(TurnServer(), said).check_once()
        assert len(said) == 1 and "left" in said[0]
        said = []
        turning_agent(TurnServer(challenge=turn_error("turn_right")), said).check_once()
        assert "right" in said[0]

    @pytest.mark.parametrize("direction,token", [("up", "t" * 32), ("turn_left", "short"), ("turn_left", "bad token!!" + "x" * 20), (None, "t" * 32)])
    def test_an_unreadable_challenge_is_an_error_and_nothing_is_sent(self, direction, token):
        server = TurnServer(challenge=turn_error(direction, token))
        result = turning_agent(server, []).check_once()
        assert result.status == "error" and all("challenge-complete" not in c[1] for c in server.calls)

    def test_a_failed_turn_is_not_recognised_and_is_not_retried(self):
        server = TurnServer(complete={"code": "HEAD_TURN_CHALLENGE_FAILED"}, complete_status=422)
        result = turning_agent(server, []).check_once()
        assert result.status == "not_recognised" and "head turn" in result.message
        assert sum("challenge-complete" in c[1] for c in server.calls) == 1

    def test_a_second_challenge_is_not_followed(self):
        server = TurnServer(complete={"code": "HEAD_TURN_CHALLENGE_REQUIRED"}, complete_status=422)
        result = turning_agent(server, []).check_once()
        assert result.status == "error" and sum("challenge-complete" in c[1] for c in server.calls) == 1

    def test_an_ended_token_asks_for_a_new_try(self):
        result = turning_agent(TurnServer(complete={"code": "INVALID_OR_REPLAYED_CHALLENGE"}, complete_status=422), []).check_once()
        assert result.status == "error" and "ran out" in result.message

    def test_a_non_matching_completion_is_not_recognised(self):
        result = turning_agent(TurnServer(complete={"request_id": "r", "data": {"matched": False, "liveness": {"is_live": True}}}), []).check_once()
        assert result.status == "not_recognised"

    def test_the_command_line_prints_the_instruction(self, tmp_path):
        store, server, out = CredentialStore(tmp_path, use_keyring=False), TurnServer(), io.StringIO()
        store.save({"device_key": "fdd_secret", "recognition_url": "https://api.example.org"})
        main(["check", "--group", "main"], store=store, client_factory=lambda a, r, k=None: ApiClient(a, r, k, server), source_factory=lambda a: Camera(), out=out)
        assert "turn your head" in out.getvalue().lower() and "Recognised: emp-7" in out.getvalue()


class TestAddress:
    def test_https_or_localhost_only(self):
        assert checked_base("https://a.example.org/") == "https://a.example.org"
        assert checked_base("http://127.0.0.1:8000") == "http://127.0.0.1:8000"
        for bad in ("http://a.example.org", "ftp://x", "a.example.org", "file:///etc/passwd"):
            with pytest.raises(ApiError):
                checked_base(bad)


class TestTransportGuard:
    def test_the_real_transport_refuses_other_schemes(self):
        from fdapi_agent.api_client import urllib_transport

        for bad in ("file:///etc/passwd", "ftp://x/y", "http://example.org/x"):
            with pytest.raises(ApiError):
                urllib_transport("GET", bad, {}, None, 1.0)


class TestCommandLine:
    def _store(self, tmp_path):
        return CredentialStore(tmp_path, use_keyring=False)

    def test_pair_keeps_the_key_and_never_prints_it(self, tmp_path):
        out, server, store = io.StringIO(), Server(), self._store(tmp_path)
        code = main(["pair", "--admin-url", "https://console.example.org", "--recognition-url", "https://api.example.org", "--code", "ABCD-1234"], store=store,
                    client_factory=lambda a, r, k=None: ApiClient(a, r, k, server), out=out)
        assert code == 0 and "Gate PC" in out.getvalue() and "fdd_secret" not in out.getvalue()
        assert store.load()["device_key"] == "fdd_secret"
        assert server.calls[0][3] == {"code": "ABCD-1234"} and "X-API-Key" not in server.calls[0][2]

    def test_check_without_pairing_says_how(self, tmp_path):
        out = io.StringIO()
        assert main(["check", "--group", "main"], store=self._store(tmp_path), out=out) == 2
        assert "fdapi-agent pair" in out.getvalue()

    def test_check_uses_the_stored_key_and_closes_the_camera(self, tmp_path):
        store, server, camera, out = self._store(tmp_path), Server(MATCH), Camera(), io.StringIO()
        store.save({"device_key": "fdd_secret", "recognition_url": "https://api.example.org"})
        code = main(["check", "--group", "main"], store=store, client_factory=lambda a, r, k=None: ApiClient(a, r, k, server), source_factory=lambda a: camera, out=out)
        assert code == 0 and "Recognised: emp-7" in out.getvalue() and camera.closed

    def test_watch_runs_one_check_per_enter_until_q(self, tmp_path):
        store, server, out = self._store(tmp_path), Server(MATCH), io.StringIO()
        store.save({"device_key": "fdd_secret", "recognition_url": "https://api.example.org"})
        lines = iter(["", "", "q"])
        main(["watch", "--group", "main"], store=store, client_factory=lambda a, r, k=None: ApiClient(a, r, k, server), source_factory=lambda a: Camera(), out=out, read_line=lambda: next(lines))
        assert out.getvalue().count("Recognised: emp-7") == 2

    def test_forget_removes_the_key(self, tmp_path):
        store = self._store(tmp_path)
        store.save({"device_key": "fdd_secret"})
        assert main(["forget"], store=store, out=io.StringIO()) == 0 and store.load() is None


class TestStoreAndFolder:
    def test_a_damaged_record_is_an_error_not_a_crash(self, tmp_path):
        (tmp_path / "device.json").write_text("{not json", encoding="utf8")
        with pytest.raises(Exception, match="damaged"):
            CredentialStore(tmp_path, use_keyring=False).load()

    def test_the_folder_source_goes_round(self, tmp_path):
        (tmp_path / "a.jpg").write_bytes(b"A")
        (tmp_path / "b.jpg").write_bytes(b"B")
        assert FolderSource(tmp_path).burst(3, 0) == [b"A", b"B", b"A"]
        with pytest.raises(FrameSourceError):
            FolderSource(tmp_path / "empty")

    def test_body_builder(self):
        assert identify_body([b"x"], "c" * 20, "g") == {"image": "eA==", "challenge_id": "c" * 20, "group_id": "g"}
        assert identify_body([b"x", b"y"], "c" * 20, "g")["frames"] == ["eA==", "eQ=="]


# ---- R117: flash colours
from fdapi_agent.flash_screen import FlashScreenError, NullFlashScreen  # noqa: E402

SEQUENCE = ["red", "green", "blue", "yellow"]


class FlashServer(Server):
    """The challenge route answers a flash request (`?flash=true`) with colours; identify records the frames."""

    def __init__(self, identify=None, sequence=None, status=None):
        super().__init__(identify, status)
        self.sequence = SEQUENCE if sequence is None else sequence

    def __call__(self, method, url, headers, body, timeout):
        if "sessions/challenge?flash=true" in url:
            self.calls.append((method, url, dict(headers), None))
            data = {"challenge_id": "fl-" + "c" * 24, "expires_at": "x"}
            if self.sequence is not False:
                data["flash_sequence"] = self.sequence
            return 200, json.dumps({"request_id": "r1", "data": data}).encode()
        return super().__call__(method, url, headers, body, timeout)


class Screen(NullFlashScreen):
    def __init__(self):
        self.shown, self.closed = [], 0

    def show(self, colour):
        super().show(colour)
        self.shown.append(colour)

    def close(self):
        self.closed += 1


class OneShotCamera(Camera):
    def __init__(self, screen):
        super().__init__()
        self.screen, self.seen_colours = screen, []

    def burst(self, count, gap_seconds):
        self.seen_colours.append(self.screen.shown[-1] if self.screen.shown else None)
        return super().burst(count, gap_seconds)


def flashing(server, screen=None, camera=None):
    screen = screen or Screen()
    camera = camera or OneShotCamera(screen)
    return CaptureAgent(ApiClient(None, "https://api.example.org", "fdd_secret", server), camera, "main", gap_seconds=0, flash=screen, flash_settle_seconds=0), screen, camera


class TestFlash:
    def test_one_photo_is_taken_while_each_colour_is_shown_and_all_are_sent_with_the_challenge(self):
        server = FlashServer(MATCH)
        agent_, screen, camera = flashing(server)
        result = agent_.check_once()
        assert result.status == "recognised" and screen.shown == SEQUENCE and screen.closed == 1
        assert camera.seen_colours == SEQUENCE  # each photo was taken with its own colour on the screen
        body = server.calls[1][3]
        assert body["challenge_id"].startswith("fl-") and len(body["frames"]) == 4
        assert server.calls[0][1].endswith("/v1/sessions/challenge?flash=true") and server.calls[0][2]["X-API-Key"] == "fdd_secret"

    def test_without_a_flash_screen_nothing_changes(self):
        server = Server(MATCH)
        agent(server).check_once()
        assert not any("flash" in c[1] for c in server.calls)

    @pytest.mark.parametrize("sequence", [False, [], ["red"], ["red", 5], "red", ["red", "pink"]])
    def test_an_answer_without_usable_colours_is_an_error_and_no_photo_is_sent(self, sequence):
        server = FlashServer(MATCH, sequence=sequence)
        agent_, screen, _ = flashing(server)
        result = agent_.check_once()
        assert result.status == "error" and all("faces/identify" not in c[1] for c in server.calls)

    def test_a_screen_that_cannot_open_is_an_error_with_a_plain_message(self):
        class Broken(Screen):
            def show(self, colour):
                raise FlashScreenError("No screen is available for the flash colours.")

        agent_, _, _ = flashing(FlashServer(MATCH), screen=Broken())
        result = agent_.check_once()
        assert result.status == "error" and "No screen" in result.message

    def test_the_screen_is_closed_even_when_the_camera_fails(self):
        screen = Screen()
        agent_, _, _ = flashing(FlashServer(MATCH), screen=screen, camera=Camera(fail=True))
        assert agent_.check_once().status == "error" and screen.closed == 1

    def test_a_head_turn_after_a_flash_burst_still_works(self):
        class FlashTurn(TurnServer, FlashServer):
            pass

        server = FlashTurn()
        screen = Screen()
        agent_ = CaptureAgent(ApiClient(None, "https://api.example.org", "fdd_secret", server), Camera(), "main", gap_seconds=0, flash=screen, flash_settle_seconds=0, settle_seconds=0, say=lambda _t: None)
        assert agent_.check_once().status == "recognised"
        assert server.calls[-1][1].endswith("/faces/challenge-complete") and len(server.calls[-1][3]["frames"]) == 5

    def test_the_command_line_flag_builds_the_screen_only_when_asked(self, tmp_path):
        built = []
        out = io.StringIO()
        store = CredentialStore(tmp_path / "cred.json") if "path" in CredentialStore.__init__.__code__.co_varnames else CredentialStore()
        store.save({"device_key": "fdd_secret", "recognition_url": "https://api.example.org"})
        for flag in ([], ["--flash"]):
            main(["check", "--group", "main", *flag], store=store, client_factory=lambda a, r, k=None: ApiClient(a, r, k, FlashServer(MATCH)),
                 source_factory=lambda args: Camera(), flash_factory=lambda: built.append(1) or Screen(), out=out)
        assert built == [1]
