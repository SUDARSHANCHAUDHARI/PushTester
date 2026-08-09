#!/usr/bin/env python3
"""
push_tester.py — PushTester (SudarshanTechLabs)   [UNVERIFIED — needs FCM creds]

Sends a test push via Firebase Cloud Messaging (legacy HTTP API) to a device token, for
verifying notification handling. Server key comes from the FCM_SERVER_KEY env var — never
passed on the command line. Stdlib only (urllib).

APNs direct sending needs a .p8 auth key + JWT and is out of scope for v1 (use FCM, which
proxies to APNs for iOS).

Usage:
  FCM_SERVER_KEY=… python3 push_tester.py <device_token> --title "Hi" --body "Test"
  python3 push_tester.py --about
"""
import os
import sys
import json
import argparse
import urllib.request

ABOUT = ("\n  PushTester v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="PushTester — send a test FCM push")
    ap.add_argument("token", help="device registration token")
    ap.add_argument("--title", default="Test")
    ap.add_argument("--body", default="Test push from PushTester")
    a = ap.parse_args()

    key = os.environ.get("FCM_SERVER_KEY")
    if not key:
        print("set FCM_SERVER_KEY in the environment (never pass keys on the CLI)")
        sys.exit(2)

    payload = json.dumps({
        "to": a.token,
        "notification": {"title": a.title, "body": a.body},
    }).encode()
    req = urllib.request.Request(
        "https://fcm.googleapis.com/fcm/send", data=payload,
        headers={"Authorization": f"key={key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            resp = json.loads(r.read().decode())
    except Exception as e:
        print(f"send failed: {e}"); sys.exit(1)
    ok = resp.get("success", 0) == 1
    print("  ✓ sent" if ok else f"  ✗ FCM response: {resp}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
