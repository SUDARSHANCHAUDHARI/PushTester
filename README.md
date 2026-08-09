<h1 align="center">PushTester</h1>

<p align="center">Sends a test push via Firebase Cloud Messaging (legacy HTTP API) to a device token, for verifying notification…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Sends a test push via Firebase Cloud Messaging (legacy HTTP API) to a device token, for verifying notification handling. Server key comes from the FCM_SERVER_KEY env var — never passed on the command line. Stdlib only (urllib). APNs direct sending needs a .p8 auth key + JWT and is out of scope for v1 (use FCM, which proxies to APNs for iOS).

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
FCM_SERVER_KEY=… python3 push_tester.py <device_token> --title "Hi" --body "Test"
python3 push_tester.py --about
```

## Requirements

- an FCM server key in `FCM_SERVER_KEY`

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**PushTester** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
