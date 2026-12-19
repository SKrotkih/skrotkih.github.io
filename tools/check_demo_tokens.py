#!/usr/bin/env python3
"""Checks that the App Store and Google Play review demo tokens (ADR 36) still work.

Each demo file holds a refresh token (XOR "emdalex-demo" + Base64, `token_x`). The script
exchanges it at Google's token endpoint with the client it belongs to and prints only the
status and scopes, never a token. Exit code 1 if any token is refused (expired or revoked).

Client IDs come from the environment (GitHub Actions secrets; locally: export them):
  STREAMS_IOS_CLIENT_ID     -> demo/review-7k3m9q.json
  STUDIO_IOS_CLIENT_ID      -> studio/demo/review-7k3m9q.json
  STREAMS_ANDROID_CLIENT_ID -> demo/android-5t8w2k.json
  STUDIO_ANDROID_CLIENT_ID  -> studio/demo/android-5t8w2k.json
A file whose client ID is not set is skipped.
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = b"emdalex-demo"
TOKENS = [
    ("Streams iOS", "demo/review-7k3m9q.json", "STREAMS_IOS_CLIENT_ID"),
    ("Studio iOS", "studio/demo/review-7k3m9q.json", "STUDIO_IOS_CLIENT_ID"),
    ("Streams Android", "demo/android-5t8w2k.json", "STREAMS_ANDROID_CLIENT_ID"),
    ("Studio Android", "studio/demo/android-5t8w2k.json", "STUDIO_ANDROID_CLIENT_ID"),
]
YOUTUBE_SCOPE = "https://www.googleapis.com/auth/youtube.force-ssl"


def refresh_token(path):
    with open(os.path.join(ROOT, path)) as f:
        raw = base64.b64decode(json.load(f)["token_x"])
    return bytes(b ^ KEY[i % len(KEY)] for i, b in enumerate(raw)).decode()


def check(client_id, token):
    data = urllib.parse.urlencode({
        "client_id": client_id,
        "refresh_token": token,
        "grant_type": "refresh_token",
    }).encode()
    try:
        with urllib.request.urlopen("https://oauth2.googleapis.com/token", data, timeout=30) as r:
            body = json.load(r)
    except urllib.error.HTTPError as e:
        body = json.load(e)
        return False, f"{e.code} {body.get('error')}: {body.get('error_description')}"
    if YOUTUBE_SCOPE not in body.get("scope", "").split():
        return False, "no YouTube scope in the grant"
    return True, "OK (" + body.get("scope", "") + ")"


def main():
    failed = 0
    checked = 0
    for name, path, env in TOKENS:
        client_id = os.environ.get(env)
        if not client_id:
            print(f"{name}: skipped, {env} not set")
            continue
        checked += 1
        try:
            ok, detail = check(client_id, refresh_token(path))
        except Exception as e:  # missing file, bad JSON, network
            ok, detail = False, f"{type(e).__name__}: {e}"
        print(f"{name}: {detail}")
        if not ok:
            failed += 1
            if os.environ.get("GITHUB_ACTIONS"):
                print(f"::error title=Demo token refused::{name} ({path}): {detail}")
    if checked == 0:
        print("No client IDs set: nothing checked.")
        return 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
