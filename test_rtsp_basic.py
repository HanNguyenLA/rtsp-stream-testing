
#Test RTSP Stream - Basic checks
# - Kiem tra ket noi RTSP
# - Do FPS thuc te
# - Do latency (thoi gian tu luc connect den luc nhan frame dau tien)

import cv2
import time
import sys

RTSP_URL = "rtsp://localhost:8554/test"
TEST_DURATION = 10  # seconds


def test_connection(url):
    #Test ket noi den RTSP stream
    print(f"[TEST] Ket noi den: {url}")
    cap = cv2.VideoCapture(url)

    if not cap.isOpened():
        print("[FAIL] Khong the ket noi RTSP stream")
        return None

    print("[PASS] Ket noi thanh cong")
    return cap


def test_first_frame_latency(cap):
    #Do thoi gian nhan frame dau tien
    start = time.time()
    ret, frame = cap.read()
    latency = (time.time() - start) * 1000  # ms

    if not ret or frame is None:
        print("[FAIL] Khong nhan duoc frame")
        return

    height, width = frame.shape[:2]
    print(f"[PASS] Frame dau tien: {width}x{height}, latency: {latency:.0f}ms")


def test_fps(cap, duration):
    #Do FPS thuc te trong khoang thoi gian
    print(f"[TEST] Do FPS trong {duration}s...")
    frame_count = 0
    start = time.time()

    while time.time() - start < duration:
        ret, frame = cap.read()
        if not ret:
            break
        frame_count += 1

    elapsed = time.time() - start
    fps = frame_count / elapsed if elapsed > 0 else 0
    print(f"[PASS] Frames: {frame_count}, Time: {elapsed:.1f}s, FPS: {fps:.1f}")

    if fps < 20:
        print(f"[WARN] FPS thap hon expected (30), chi dat {fps:.1f}")


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else RTSP_URL

    # Test 1: Ket noi
    cap = test_connection(url)
    if cap is None:
        sys.exit(1)

    # Test 2: Latency frame dau tien
    test_first_frame_latency(cap)

    # Test 3: Do FPS
    test_fps(cap, TEST_DURATION)

    cap.release()
    print("\n--- DONE ---")


if __name__ == "__main__":
    main()
