"""Run inside disposable offline containers only. Never point at a real archive."""

import io
import json
import os
import re
import secrets
import subprocess
import sys
import time
import urllib.request as http
import zipfile
from pathlib import Path
from urllib.error import HTTPError

gw = sys.argv[1] == "gw"
base = "http://127.0.0.1:" + ("5000/api" if gw else "8000")
headers = {} if gw else {"X-Requested-With": "lineagebox"}
raw = Path("/tmp/orchard.ged").read_bytes()


def call(path, data=None, extra=None):
    req = http.Request(base + path, data=data, headers={**headers, **(extra or {})})
    try:
        with http.urlopen(req, timeout=90) as r:
            return r.status, r.read()
    except HTTPError as e:
        return e.code, b""


def login(role):
    from gramps_webapi.__main__ import cli

    password = secrets.token_urlsafe(32)
    user = "trial" + secrets.token_hex(4)
    cli.main(
        args=["user", "add", user, password, "--role", str(role)], standalone_mode=False
    )
    status, body = call(
        "/token/",
        json.dumps({"username": user, "password": password}).encode(),
        {"Content-Type": "application/json"},
    )
    print("login", role, status)
    return {"Authorization": "Bearer " + json.loads(body)["access_token"]}


def measure(data):
    text = data.decode("utf-8-sig").replace("\r", "")
    print(
        "people",
        len(re.findall(r"^0 @.+@ INDI$", text, re.MULTILINE)),
        "family",
        len(re.findall(r"^0 @.+@ FAM$", text, re.MULTILINE)),
        "present",
        [
            s
            for s in (
                "Zoë",
                "Eli",
                "ABT 1902",
                "Example Bay",
                "Folio 17",
                "Imaginary parish",
                "portrait.png",
                "_POSITION",
                "TEST42",
                "example.invalid",
            )
            if s in text
        ],
        "structured crop",
        bool(re.search(r"^\d+ _POSITION", text, re.MULTILINE)),
    )


for _ in range(60):
    try:
        call("/people/" if gw else "/family/export")
        break
    except OSError:
        time.sleep(1)

photo = Path("/tmp/media/portrait.png")
if gw:
    os.environ.update(
        dict(
            p.decode().split("=", 1)
            for p in Path("/proc/1/environ").read_bytes().split(b"\0")
            if p
        )
    )
    print("anonymous people", call("/people/")[0])
    headers.update(login(5))
    print(
        "export formats",
        [i.get("extension") for i in json.loads(call("/exporters/")[1])],
    )
else:
    if photo.exists():
        assert (
            call(
                "/api/folders/watch",
                b'{"path":"local"}',
                {"Content-Type": "application/json"},
            )[0]
            == 200
        )
        for action in ("scan", "ingest"):
            subprocess.run(
                [sys.executable, "-m", "lineagebox", action],
                check=True,
                stdout=subprocess.DEVNULL,
            )
    print("anonymous export", call("/family/export")[0])
for i in range(2):
    if gw:
        print(
            "import",
            call(
                "/importers/ged/file", raw, {"Content-Type": "application/octet-stream"}
            )[0],
        )
    else:
        status, body = call("/api/family/import?name=orchard.ged", raw)
        print("preview", status)
        if body:
            print("apply", call("/api" + json.loads(body)["go"] + "/apply", b"")[0])
    for url in (
        ["/exporters/ged/file", "/exporters/ged7/file"]
        if gw
        else ["/family/export?version=5.5.1", "/family/export?version=7.0"]
    ):
        status, data = call(url)
        print(url, status)
        if status == 200:
            measure(data)
            if i == 0 and ("ged/file" in url or "5.5.1" in url):
                Path("/tmp/transfer.ged").write_bytes(data)
if gw:
    if photo.exists():
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as archive:
            archive.write(photo, "media/portrait.png")
        print(
            "media upload",
            call(
                "/media/archive/upload/zip",
                buf.getvalue(),
                {"Content-Type": "application/zip"},
            )[0],
        )
    media = json.loads(call("/media/")[1])
    for m in media:
        status, content = call("/media/" + m["handle"] + "/file")
        print(
            "media status",
            status,
            "original bytes",
            photo.exists() and content == photo.read_bytes(),
        )
    print("exclude living")
    measure(call("/exporters/ged/file?living=ExcludeAll")[1])
    guest = login(0)
    for endpoint in ["/people/", "/exporters/ged/file"]:
        status, body = call(endpoint, extra=guest)
        print("guest", endpoint, status, "Eli visible", b"Eli" in body)
else:
    status, data = call("/family/export?photos=true")
    print(
        "bundle",
        status,
        len(zipfile.ZipFile(io.BytesIO(data)).namelist()) if data else 0,
    )
    if data:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            print(
                "original bytes",
                photo.exists()
                and any(
                    archive.read(k) == photo.read_bytes() for k in archive.namelist()
                ),
            )
    print("private export")
    measure(call("/family/export?private=true")[1])
