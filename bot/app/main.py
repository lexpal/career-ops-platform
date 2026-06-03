import logging
import os
import time


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(name)s:%(message)s")

    api_base_url = os.getenv("API_BASE_URL", "http://api:8000")
    sleep_seconds = int(os.getenv("BOT_IDLE_SLEEP_SECONDS", "3600"))

    logging.info("Telegram adapter placeholder started; API target is %s", api_base_url)

    if not os.getenv("TELEGRAM_BOT_TOKEN"):
        logging.warning("TELEGRAM_BOT_TOKEN is not set; adapter will idle.")

    while True:
        time.sleep(sleep_seconds)


if __name__ == "__main__":
    main()
