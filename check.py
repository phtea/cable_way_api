from analyzer import check_cableway
from db import save_check

from logger import build_logger
logger = build_logger(
    "cron",
    "cron.log",
)

def main():
    result = check_cableway()

    save_check(
        status=result["status"],
        motion_score=result["motion_score"],
        reason=result["reason"],
    )

    logger.info(result)

if __name__ == "__main__":
    main()
