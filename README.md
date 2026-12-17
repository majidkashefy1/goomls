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
| `config.py` | Reads the bot token from `TELEGRAM_BOT_TOKEN`, sets output folder and scraper image name |
| `queries.txt` | Last query sent to the scraper |

## Requirements

- Python 3.10+ and `python-telegram-bot`
- Docker
- A Telegram bot token from [@BotFather](https://t.me/BotFather)

## Run

1. Set your bot token as an environment variable. Do not put the token in a file that goes to Git.

   Git Bash / Linux / macOS:
   ```bash
   export TELEGRAM_BOT_TOKEN="your-new-token"
   ```

   PowerShell:
   ```powershell
   $env:TELEGRAM_BOT_TOKEN = "your-new-token"
   ```

   The bot stops with a clear error if `TELEGRAM_BOT_TOKEN` is not set.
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
- **Revoke the old token.** An earlier version of `config.py` had a real bot token in it. That token is still in the git history, so editing the file does not make it safe. Open [@BotFather](https://t.me/BotFather), send `/revoke`, pick this bot, and get a new token. Put the new token in `TELEGRAM_BOT_TOKEN`.
- `.idea/` and `__pycache__/` are in `.gitignore` now. Files committed before are still tracked until you remove them: `git rm -r --cached .idea __pycache__`.
