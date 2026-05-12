import logging
import sys
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("cron.log"),
        logging.StreamHandler(sys.stdout),
    ],
)
log = logging.getLogger(__name__)


def main():
    log.info("Job started")

    try:
        # --- your logic here ---
        now = datetime.now()
        log.info("Current time: %s", now.isoformat())
        # -----------------------

        log.info("Job completed successfully")
        sys.exit(0)

    except Exception as e:
        log.exception("Job failed: %s", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
