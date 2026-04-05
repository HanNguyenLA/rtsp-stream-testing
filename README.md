# RTSP Video Streaming - Test Project

## Overview
Test project for RTSP video streaming system, including functional testing and performance testing.

## What's inside
- **TestPlan_RTSP.pdf** — Test plan document (objective, scope, environment, pass/fail criteria)
- **TestCases_RTSP.pdf** — Test cases with actual results (6 test cases, all PASS)
- **test_rtsp_basic.py** — Python automation script for RTSP stream testing

## Test Coverage
| TC ID  | Test Case                      | Type        | Status |
|--------|--------------------------------|-------------|--------|
| TC-001 | Basic RTSP Connection          | Functional  | PASS   |
| TC-002 | RTSP Handshake & SDP Verify    | Functional  | PASS   |
| TC-003 | Actual FPS Measurement         | Performance | PASS   |
| TC-004 | First Frame Latency            | Performance | PASS   |
| TC-005 | Packet Loss Analysis           | Performance | PASS   |
| TC-006 | Jitter & Max Delta Analysis    | Performance | PASS   |

## Tools Used
- **FFmpeg** — Video source generator
- **MediaMTX** — RTSP server
- **VLC** — Stream viewer
- **Wireshark** — Packet capture & RTP analysis
- **Python (OpenCV)** — Automated test script

## How to Run Test Script
```bash
# Default URL (localhost)
python test_rtsp_basic.py

# Custom RTSP URL
python test_rtsp_basic.py rtsp://192.168.1.100:554/stream
```


