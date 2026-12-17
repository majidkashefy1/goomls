# Google Maps Leads Bot (goomls)

A Telegram bot that finds local business leads on Google Maps. Send it a query such as "coffee shop in Isfahan". The bot runs the open-source [gosom/google-maps-scraper](https://github.com/gosom/google-maps-scraper) Docker image, parses the results, sends back a list of businesses, and saves the full data to CSV.

## How it works

1. You send a search query to the bot in Telegram.
2. The bot writes the query to `queries.txt` and starts `gosom/google-maps-scraper` in Docker.
3. `parser.py` reads `output/results.csv` and picks the useful fields.
4. The bot shows the leads as a list and saves a clean copy to `output/clean.csv`.

## Files

| File | Purpose |
|---|---|
| `bot.py` | Telegram bot: `/start` menu, message handler, reply format |
| `scraper.py` | Runs the Google Maps scraper Docker image |
| `parser.py` | Turns `output/results.csv` into clean leads and CSV |
| `storage.py` | Small per-user state (waiting for query / idle) |
| `config.py` | Bot token, output folder, scraper image name |
| `queries.txt` | Last query sent to the scraper |

## Requirements

- Python 3.10+ and `python-telegram-bot`
- Docker
- A Telegram bot token from [@BotFather](https://t.me/BotFather)

## Run

1. Set your bot token in `config.py`, or read it from an environment variable. Do not commit a real token.
2. Install the bot library:
   ```bash
   pip install python-telegram-bot
   ```
3. Make sure Docker is running.
4. Start the bot:
   ```bash
   python bot.py
   ```
5. Open your bot in Telegram, send `/start`, then send a query like `coffee shop in Isfahan`.

The scraper runs with depth 2 and stops after 90 seconds without new results. Full results go to `output/results.csv`. The clean list goes to `output/clean.csv`.

## Notes

- The first run pulls the `gosom/google-maps-scraper` image. The scan can take a few minutes.
- The repo ignores nothing yet: `.idea/` and `__pycache__/` are tracked. Add them to `.gitignore` when you can.
- A bot token was committed in `config.py` once. Revoke that token in BotFather and use a new one.
