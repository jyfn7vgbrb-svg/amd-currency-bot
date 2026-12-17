<p align="center">
  <img src="assets/banner.png" alt="Currency Bot banner" width="100%">
</p>

# Currency Bot — Telegram AMD Exchange Rates

A Telegram bot written in Python that shows the current exchange rates of **USD**, **EUR** and **RUB** against the Armenian dram (AMD). Rates are scraped from [rate.am](https://www.rate.am) with **Selenium**.

## Features

- Reply keyboard with `USD`, `EUR`, `RUB` buttons
- Live rates scraped from rate.am (headless Chrome)
- 5-minute in-memory cache, so the site isn't opened on every click
- Friendly error message when the site is unavailable
- Token kept in a `.env` file, never in the code

## Tech Stack

- Python 3.10+
- [pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI)
- Selenium 4 (Selenium Manager downloads ChromeDriver automatically)
- python-dotenv
- Google Chrome / Chromium

## Project Structure

```text
amd-currency-bot/
├── assets/
│   └── banner.png      # banner, also sent on /start
├── bot.py              # Telegram bot (entry point)
├── rate_parser.py      # Selenium scraper + cache
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Installation

```bash
git clone https://github.com/jyfn7vgbrb-svg/amd-currency-bot.git
cd amd-currency-bot
python -m venv venv
```

Activate the virtual environment:

```bash
# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Google Chrome must be installed on the machine.

## Configuration

1. Create a bot with **@BotFather** and copy its token.
2. Copy `.env.example` to `.env` and put the token there:

```env
TOKEN=your_telegram_bot_token_here
```

## Running

```bash
python bot.py
```

## Usage

| Command / Button | Description                     |
| ---------------- | ------------------------------- |
| `/start`         | Shows the banner and the keyboard |
| `USD`            | Current USD → AMD rate          |
| `EUR`            | Current EUR → AMD rate          |
| `RUB`            | Current RUB → AMD rate          |

Example reply:

```text
Դուք ընտրեցիք USD
Կուրսը՝ 387.5 ֏
```

## How the Parser Works

1. Opens the rate.am banks page in headless Chrome.
2. Waits (up to 15 s) for the best-rates row to load.
3. Reads the USD, EUR and RUB cells and converts them to numbers.
4. Caches the result for 5 minutes.

> If rate.am changes its page layout, update `BEST_RATES_ROW` in `rate_parser.py`.

## Future Improvements

- More currencies
- Buy / sell rates per bank
- Rate history and charts
- Daily scheduled notifications
- Docker image

## Author

**Erik Hovhannisyan** — [GitHub](https://github.com/jyfn7vgbrb-svg)

## License

This project is licensed under the [MIT License](LICENSE).
