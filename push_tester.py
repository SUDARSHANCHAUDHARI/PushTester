#!/usr/bin/env python3
"""
push_tester.py — PushTester (SudarshanTechLabs)   [UNVERIFIED — needs FCM creds]

Sends a test push via the Firebase Cloud Messaging HTTP v1 API to a device token, for
verifying notification handling. Stdlib only (urllib).

Auth: an OAuth2 access token (scope https://www.googleapis.com/auth/firebase.messaging)
comes from the FCM_ACCESS_TOKEN env var — never passed on the command line. Signing the
service-account JWT needs a crypto library, so this tool takes a ready token instead. Get one with:
  gcloud auth activate-service-account --key-file=service-account.json
  export FCM_ACCESS_TOKEN="$(gcloud auth print-access-token)"
The Firebase project id comes from --project or the FCM_PROJECT_ID env var.

APNs direct sending needs a .p8 auth key + JWT and is out of scope for v1 (use FCM, which
proxies to APNs for iOS).

Usage:
  FCM_ACCESS_TOKEN=… python3 push_tester.py <device_token> --project my-app --title "Hi" --body "Test"
  python3 push_tester.py --about
"""
import os
import sys
import json
import argparse
import urllib.error
import urllib.parse
import urllib.request

ABOUT = ("\n  PushTester v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="PushTester — send a test FCM push")
    ap.add_argument("token", help="device registration token")
    ap.add_argument("--project", default=os.environ.get("FCM_PROJECT_ID"),
                    help="Firebase project id (default: FCM_PROJECT_ID env var)")
    ap.add_argument("--title", default="Test")
    ap.add_argument("--body", default="Test push from PushTester")
    a = ap.parse_args()

    access_token = os.environ.get("FCM_ACCESS_TOKEN")
    if not access_token:
        print("set FCM_ACCESS_TOKEN in the environment (never pass tokens on the CLI); "
              "get one with: gcloud auth print-access-token")
        sys.exit(2)
    if not a.project:
        print("set --project or FCM_PROJECT_ID to your Firebase project id")
        sys.exit(2)

    payload = json.dumps({"message": {
        "token": a.token,
        "notification": {"title": a.title, "body": a.body},
    }}).encode()
    # quote so a project id with / ? # cannot change the request path
    project = urllib.parse.quote(a.project, safe=":")
    req = urllib.request.Request(
        f"https://fcm.googleapis.com/v1/projects/{project}/messages:send", data=payload,
        headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            resp = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        print(f"  ✗ FCM response {e.code}: {e.read().decode(errors='replace')}"); sys.exit(1)
    except Exception as e:
        print(f"send failed: {e}"); sys.exit(1)
    # v1 returns {"name": "projects/<id>/messages/<msg id>"} on success
    ok = isinstance(resp, dict) and "name" in resp
    print(f"  ✓ sent {resp['name']}" if ok else f"  ✗ FCM response: {resp}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
