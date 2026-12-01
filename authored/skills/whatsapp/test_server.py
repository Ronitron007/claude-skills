# Run: uv run --with "mcp>=2.3,<3" --with pytest pytest -p no:cacheprovider authored/skills/whatsapp/test_server.py
import importlib.util
from datetime import datetime
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location("whatsapp_server", Path(__file__).with_name("server.py"))
server = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(server)

STAMP = "20261202-020521"


class _FrozenClock(datetime):
    @classmethod
    def now(cls, tz=None):
        return cls(2026, 12, 2, 2, 5, 21)


@pytest.fixture
def media(tmp_path, monkeypatch):
    """Stub the bridge so download_media runs offline. Returns a dict to fill: event_id -> (content, bytes)."""
    events: dict[str, tuple[dict, bytes]] = {}

    def fake_api(method, path, body=None, raw=False):
        if "/media/download/" in path:
            mid = path.rsplit("/", 1)[1]
            return next(data for content, data in events.values() if content["url"].endswith("/" + mid))
        event_id = server.urllib.parse.unquote(path.rsplit("/event/", 1)[1])
        return {"content": events[event_id][0]}

    monkeypatch.setattr(server, "_authorized", lambda contact: {"phone": "15550100000", "name": "Instinct"})
    monkeypatch.setattr(server, "_chat", lambda pn: {"room": "!room:cadbury.local"})
    monkeypatch.setattr(server, "_api", fake_api)
    monkeypatch.setattr(server, "MEDIA_DIR", tmp_path)
    monkeypatch.setattr(server, "datetime", _FrozenClock)
    return events


LONG = "x" * 60
CASES = {
    "empty captions, files": ("m.file", "", ""),
    "empty captions, images": ("m.image", "", ""),
    "identical captions": ("m.image", "cover.jpg", "cover.jpg"),
    "captions equal after sanitizing": ("m.file", "a b", "a/b"),
    "long captions with one 60-char prefix": ("m.file", LONG + "-one.pdf", LONG + "-two.pdf"),
    "non-ASCII captions": ("m.image", "नमस्ते", "ఫోటో"),
}


@pytest.mark.parametrize(("msgtype", "body1", "body2"), CASES.values(), ids=CASES.keys())
def test_two_downloads_in_one_second_give_two_files(media, msgtype, body1, body2):
    media["$one"] = ({"msgtype": msgtype, "body": body1, "url": "mxc://cadbury.local/one"}, b"first file")
    media["$two"] = ({"msgtype": msgtype, "body": body2, "url": "mxc://cadbury.local/two"}, b"second file")

    first = Path(server.download_media("Instinct", "$one")["path"])
    second = Path(server.download_media("Instinct", "$two")["path"])

    assert first != second
    assert first.read_bytes() == b"first file"
    assert second.read_bytes() == b"second file"
    assert first.name.startswith(STAMP + "-") and second.name.startswith(STAMP + "-")


def test_existing_file_is_never_replaced(media, tmp_path):
    taken = tmp_path / f"{STAMP}-media.jpg"
    taken.write_bytes(b"saved earlier")
    media["$one"] = ({"msgtype": "m.image", "body": "", "url": "mxc://cadbury.local/one"}, b"new photo")

    out = Path(server.download_media("Instinct", "$one")["path"])

    assert taken.read_bytes() == b"saved earlier"
    assert out.read_bytes() == b"new photo"
    assert out.suffix == ".jpg"
