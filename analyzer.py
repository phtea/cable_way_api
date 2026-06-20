import subprocess
from pathlib import Path

import cv2

from config import (
    URL,
    FRAME_1_PATH,
    FRAME_2_PATH,
    SECONDS_BETWEEN_FRAMES,
    MOTION_THRESHOLD,
    ROI_X1,
    ROI_X2,
    ROI_Y1,
    ROI_Y2,
)

# Loggers
from logger import build_logger
logger = build_logger(
    "cron",
    "cron.log",
)

# TODO: add retries
def grab_two_frames():
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel", "error",
        "-rw_timeout", "15000000",
        "-user_agent", "Mozilla/5.0",
        "-live_start_index", "-1",
        "-i", URL,
        "-vf", f"fps=1/{SECONDS_BETWEEN_FRAMES}",
        "-frames:v", "2",
        "frame%d.jpg",
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=SECONDS_BETWEEN_FRAMES + 30,
    )

    if result.returncode != 0:
        logger.error(result.stderr)
        return False

    return Path(FRAME_1_PATH).exists() and Path(FRAME_2_PATH).exists()


def calc_motion_score(frame1_path: str, frame2_path: str) -> float:
    img1 = cv2.imread(frame1_path)
    img2 = cv2.imread(frame2_path)

    if img1 is None or img2 is None:
        return 0

    roi1 = img1[ROI_Y1:ROI_Y2, ROI_X1:ROI_X2]
    roi2 = img2[ROI_Y1:ROI_Y2, ROI_X1:ROI_X2]

    gray1 = cv2.cvtColor(roi1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(roi2, cv2.COLOR_BGR2GRAY)

    diff = cv2.absdiff(gray1, gray2)
    blur = cv2.GaussianBlur(diff, (5, 5), 0)

    _, thresh = cv2.threshold(blur, 25, 255, cv2.THRESH_BINARY)

    motion_pixels = cv2.countNonZero(thresh)
    total_pixels = thresh.shape[0] * thresh.shape[1]

    debug = img2.copy()
    cv2.rectangle(debug, (ROI_X1, ROI_Y1), (ROI_X2, ROI_Y2), (0, 0, 255), 3)
    cv2.imwrite("debug_roi.jpg", debug)

    return motion_pixels / total_pixels


def check_cableway():
    ok = grab_two_frames()

    if not ok:
        return {
            "status": "unknown",
            "motion_score": 0,
            "reason": "cannot_grab_frames",
        }

    score = calc_motion_score(FRAME_1_PATH, FRAME_2_PATH)

    if score > MOTION_THRESHOLD:
        status = "running"
        reason = "motion_detected"
    else:
        status = "stopped"
        reason = "low_motion"

    return {
        "status": status,
        "motion_score": round(score, 6),
        "reason": reason,
    }
