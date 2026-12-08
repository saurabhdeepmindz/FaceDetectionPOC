# Summary R27 / S54 - live-person back-ends (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | copy of the closing run of S53 |
| 2 MiniFASNet back-end | built; tested with fake model sessions (real model files not installed) |
| 3 Burst signals back-end | built in numpy; the optical flow needs OpenCV (not installed): tested with a stand-in flow |
| 4-5 Unit tests of burst and single-photo checks | done (J01 to J04, J01 to J03) |
| 6 Infrared statistics back-end | built; face finder injected (OpenCV cascade when installed) |
| 7 Closing regression | 2407 passed, 3 xfailed, 0 failed |
| 8 Release gate R27 | see RELEASE.md |
