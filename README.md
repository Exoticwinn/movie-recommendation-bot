# Movie Bot

This is a small Telegram bot I made to help find movies. You can get a random pick, see the top 10, or search by title, year, rating, or genre.

## Run the bot

1. Install the required package:

   ```bash
   python -m pip install -r requirements.txt
   ```

2. Add your Telegram bot token to `config.py`.
3. Start the bot:

   ```bash
   python bot.py
   ```

## Commands

- `/start` — say hello to the bot
- `/help` — show all commands
- `/random` — pick a random movie
- `/top` — show the top 10 movies
- `/search <title, year, or rating>` — search for up to 10 movies
- `/moviegenre <genre>` — find up to 10 movies in a genre

The code for finding movies is in `logic.py`.
