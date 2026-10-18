<h1 align="center">PushTester</h1>

<p align="center">Sends a test push via the Firebase Cloud Messaging HTTP v1 API to a device token, for verifying notification…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Sends a test push via the Firebase Cloud Messaging HTTP v1 API to a device token, for verifying notification handling. An OAuth2 access token comes from the FCM_ACCESS_TOKEN env var — never passed on the command line. Stdlib only (urllib). APNs direct sending needs a .p8 auth key + JWT and is out of scope for v1 (use FCM, which proxies to APNs for iOS).

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="PushTester screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/PushTester.git
cd PushTester
```

## Usage

```bash
gcloud auth activate-service-account --key-file=service-account.json
export FCM_ACCESS_TOKEN="$(gcloud auth print-access-token)"
python3 push_tester.py <device_token> --project <firebase-project-id> --title "Hi" --body "Test"
python3 push_tester.py --about
```

## Requirements

- an OAuth2 access token with the `firebase.messaging` scope in `FCM_ACCESS_TOKEN` (for example from `gcloud auth print-access-token` after activating a service account that can send FCM messages)
- the Firebase project id, via `--project` or `FCM_PROJECT_ID`

The legacy `/fcm/send` API with server keys is shut down; this tool uses HTTP v1.

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**PushTester** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
