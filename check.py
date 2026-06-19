from analyzer import check_cableway
from db import save_check


def main():
    result = check_cableway()

    save_check(
        status=result["status"],
        motion_score=result["motion_score"],
        reason=result["reason"],
    )

    print(result)


if __name__ == "__main__":
    main()
