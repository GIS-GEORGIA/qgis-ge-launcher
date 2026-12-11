"""Upload the built ZIP to a store and submit it for review.

Usage:  python tools/publish.py chrome dist/qgis-ge-launcher-<version>.zip
        python tools/publish.py edge   dist/qgis-ge-launcher-<version>.zip
        python tools/publish.py chrome --check    # test the credentials only

Credentials come from environment variables (GitHub Actions secrets in CI).
If none of a store's variables are set, the store is skipped. See
docs/PUBLISHING.md for how to obtain them. Opera has no publishing API.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

CHROME_ITEM_ID = "jgkiimlahompefhiafnopccehdbmcego"
CHROME_API = "https://chromewebstore.googleapis.com"
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"
EDGE_API = "https://api.addons.microsoftedge.microsoft.com"

CHROME_VARS = ["CHROME_CLIENT_ID", "CHROME_CLIENT_SECRET",
               "CHROME_REFRESH_TOKEN", "CHROME_PUBLISHER_ID"]
EDGE_VARS = ["EDGE_CLIENT_ID", "EDGE_API_KEY", "EDGE_PRODUCT_ID"]

POLL_SECONDS = 5
POLL_ATTEMPTS = 60


class PublishError(Exception):
    pass


def request(method, url, headers=None, body=None):
    """Return (response headers, decoded JSON or {})."""
    req = urllib.request.Request(url, data=body, method=method,
                                 headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=300) as res:
            raw, res_headers = res.read(), res.headers
    except urllib.error.HTTPError as err:
        detail = err.read().decode("utf-8", "replace")[:2000]
        raise PublishError(f"{method} {url} -> HTTP {err.code}\n{detail}") from None
    except urllib.error.URLError as err:
        raise PublishError(f"{method} {url} -> {err.reason}") from None
    try:
        data = json.loads(raw) if raw.strip() else {}
    except ValueError:
        data = {}
    return res_headers, data


def credentials(names):
    """All values, or None when the store is not configured at all."""
    values = {n: os.environ.get(n, "").strip() for n in names}
    missing = [n for n, v in values.items() if not v]
    if len(missing) == len(names):
        return None
    if missing:
        raise PublishError("missing: " + ", ".join(missing))
    return values


def chrome(env, package, check_only):
    form = urllib.parse.urlencode({
        "client_id": env["CHROME_CLIENT_ID"],
        "client_secret": env["CHROME_CLIENT_SECRET"],
        "refresh_token": env["CHROME_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }).encode()
    _, token = request("POST", GOOGLE_TOKEN_URL,
                       {"Content-Type": "application/x-www-form-urlencoded"}, form)
    auth = {"Authorization": f"Bearer {token['access_token']}"}
    item = f"publishers/{env['CHROME_PUBLISHER_ID']}/items/{CHROME_ITEM_ID}"
    status_url = f"{CHROME_API}/v2/{item}:fetchStatus"

    if check_only:
        _, status = request("GET", status_url, auth)
        published = status.get("publishedItemRevisionStatus", {}).get("state")
        print(f"Chrome credentials work. Published revision: {published}")
        return

    _, up = request("POST", f"{CHROME_API}/upload/v2/{item}:upload",
                    {**auth, "Content-Type": "application/zip"}, package)
    state = up.get("uploadState")
    for _attempt in range(POLL_ATTEMPTS):
        if state not in ("IN_PROGRESS", "UPLOAD_IN_PROGRESS"):
            break
        time.sleep(POLL_SECONDS)
        _, status = request("GET", status_url, auth)
        state = status.get("lastAsyncUploadState")
    if state != "SUCCEEDED":
        raise PublishError(f"upload did not succeed: {state} {json.dumps(up)}")
    print("Chrome: package uploaded")

    _, pub = request("POST", f"{CHROME_API}/v2/{item}:publish", auth, b"")
    if pub.get("state") not in ("PENDING_REVIEW", "PUBLISHED",
                                "PUBLISHED_TO_TESTERS", "STAGED"):
        raise PublishError(f"publish failed: {json.dumps(pub)}")
    print(f"Chrome: submitted, state {pub['state']}")


def edge_wait(url, headers, what):
    for _attempt in range(POLL_ATTEMPTS):
        _, op = request("GET", url, headers)
        if op.get("status") == "Succeeded":
            return
        if op.get("status") != "InProgress":
            raise PublishError(f"{what} failed: {json.dumps(op)}")
        time.sleep(POLL_SECONDS)
    raise PublishError(f"{what} timed out")


def operation_id(headers):
    location = headers.get("Location", "")
    if not location:
        raise PublishError("Edge returned no operation ID")
    return location.rstrip("/").rsplit("/", 1)[-1]


def edge(env, package, check_only):
    if check_only:
        raise PublishError("Edge has no read-only call to test credentials with")
    auth = {"Authorization": f"ApiKey {env['EDGE_API_KEY']}",
            "X-ClientID": env["EDGE_CLIENT_ID"]}
    base = f"{EDGE_API}/v1/products/{env['EDGE_PRODUCT_ID']}/submissions"

    headers, _ = request("POST", f"{base}/draft/package",
                         {**auth, "Content-Type": "application/zip"}, package)
    edge_wait(f"{base}/draft/package/operations/{operation_id(headers)}",
              auth, "upload")
    print("Edge: package uploaded")

    notes = json.dumps({"notes": "Automated release. No account needed to test."})
    headers, _ = request("POST", base,
                         {**auth, "Content-Type": "application/json"}, notes.encode())
    edge_wait(f"{base}/operations/{operation_id(headers)}", auth, "publish")
    print("Edge: submitted for review")


STORES = {"chrome": (chrome, CHROME_VARS), "edge": (edge, EDGE_VARS)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("store", choices=STORES)
    parser.add_argument("zip", nargs="?", type=pathlib.Path)
    parser.add_argument("--check", action="store_true",
                        help="test the credentials, upload nothing (Chrome only)")
    args = parser.parse_args()
    if not args.check and not (args.zip and args.zip.is_file()):
        parser.error("give the path to an existing ZIP, or use --check")

    run, names = STORES[args.store]
    try:
        env = credentials(names)
        if env is None:
            # "::notice::" shows up as an annotation on the GitHub Actions run.
            print(f"::notice::{args.store}: no credentials set, skipped")
            return 0
        run(env, None if args.check else args.zip.read_bytes(), args.check)
    except PublishError as err:
        print(f"error: {args.store}: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
