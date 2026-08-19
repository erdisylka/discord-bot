# Discord Bot - $temp Role Reset

A Discord bot that removes all roles and re-adds only **verify**, **trade**, and **smart** when you type `$temp`.

## Deploy to Render (Free 24/7)

1. Go to [render.com](https://render.com) and sign up (use GitHub login)
2. Click **New +** → **Web Service**
3. Connect your GitHub repo: `erdisylka/discord-bot`
4. Use these settings:
   - **Name:** `discord-bot`
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python bot.py`
5. Add Environment Variable:
   - **Key:** `DISCORD_TOKEN`
   - **Value:** (your bot token from Discord Developer Portal)
6. Pick **Free** plan → **Deploy**

That's it! Your bot stays online 24/7.

## Usage

Type `$temp` in any channel — the bot will remove all your roles and re-add only **verify**, **trade**, **smart**.

> ⚠️ Make sure your server has roles named exactly **verify**, **trade**, and **smart** (case-sensitive)
> ⚠️ The bot's role must be **above** the roles it manages in Server Settings
