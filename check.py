from analyzer import check_cableway
from db import save_check
from datetime import datetime

def main():
    result = check_cableway()

    save_check(
        status=result["status"],
        motion_score=result["motion_score"],
        reason=result["reason"],
    )

    # TODO: add normal logging system
    print(f"[{datetime.now().isoformat()}] {result}")

if __name__ == "__main__":
    main()
