import os

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError(
        "TELEGRAM_BOT_TOKEN is not set. Set it before you start the bot, "
        "for example: export TELEGRAM_BOT_TOKEN=your-token"
    )

OUTPUT_DIR = "output"
QUERY_FILE = "queries.txt"
DOCKER_IMAGE = "gosom/google-maps-scraper"
