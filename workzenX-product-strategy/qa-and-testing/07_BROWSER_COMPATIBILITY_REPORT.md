# Browser compatibility report

Date: 2026-12-23
Target: packaged static export served over HTTP.

| Browser | Version evidence | Desktop 1280 | Tablet 768 | Mobile 390 | Status |
| --- | --- | --- | --- | --- | --- |
| Google Chrome | 157.0.8103.50, headless, `/usr/bin/google-chrome` | Tested | Tested | Tested | Passed for executed checks after correction |
| Firefox | Package install was not available | Not Tested | Not Tested | Not Tested | Not Tested |
| Chromium | Separate binary not present | Not Tested | Not Tested | Not Tested | Not Tested |
| WebKit | Not present | Not Tested | Not Tested | Not Tested | Not Tested |

## Chrome results after the second correction

- Cold reload of the static export: 2004 ms. No console errors. No failed asset requests.
- Guided Continue completed catalog publication through timesheet approval and reporting.
- Refresh kept the loaded attendance scenario.
- Reset restored the starting state in the earlier Chrome pass.
- Direct navigation over HTTP returned 200.
- Tablet 768 and mobile 390 showed Clock in with no horizontal overflow.
- Opening the export through `file://` was Not Applicable. Assets use `/_next/` paths, so HTTP hosting is required.

These timings are local prototype observations. They are not production scalability results.
