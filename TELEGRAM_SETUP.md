# Telegram Bot Setup Guide

This guide will help you set up Telegram notifications for your Tesla order status changes.

## Prerequisites

- A Telegram account
- Python 3.x with `requests` library installed

## Step 1: Create a Telegram Bot

1. Open Telegram and search for `@BotFather`
2. Start a chat with BotFather and send `/newbot`
3. Follow the prompts:
   - Choose a name for your bot (e.g., "Tesla Order Tracker")
   - Choose a username for your bot (must end in 'bot', e.g., "tesla_order_status_bot")
4. BotFather will give you a **bot token** that looks like: `123456789:ABCdefGhIjKlMnoPQRsTUVwxyZ`
5. Save this token - you'll need it in the next step

## Step 2: Get Your Chat ID

### Method 1: Using a Web Browser

1. Start a chat with your new bot (click the link provided by BotFather)
2. Send any message to your bot (e.g., "Hello")
3. Open your web browser and visit:
   ```
   https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates
   ```
   Replace `<YOUR_BOT_TOKEN>` with your actual bot token from Step 1
4. Look for `"chat":{"id":` in the response
5. The number after `"id":` is your **chat ID** (e.g., `123456789`)

### Method 2: Using @userinfobot

1. Search for `@userinfobot` on Telegram
2. Start a chat and it will immediately show your user ID

## Step 3: Configure the Application

1. Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit the `.env` file and add your credentials:
   ```
   TELEGRAM_BOT_TOKEN=123456789:ABCdefGhIjKlMnoPQRsTUVwxyZ
   TELEGRAM_CHAT_ID=123456789
   ```

3. Save the file

## Step 4: Test the Setup

1. Make sure you have an existing `tesla_orders.json` file (run the script at least once)
2. Run the script:
   ```bash
   python3 tesla_order_status.py
   ```

3. If there are changes detected in your order, you should receive a Telegram message!

## How It Works

The application will:
1. Load your Telegram credentials from the `.env` file
2. Retrieve your current Tesla order information
3. Compare it with the previously saved order data
4. If changes are detected:
   - Display the changes in the terminal (as before)
   - Send a formatted notification to your Telegram bot
   - The notification will include:
     - ✅ Added or modified fields
     - ❌ Removed fields

## Troubleshooting

### "Telegram notifications disabled" message

This means the bot token or chat ID is missing. Check that:
- Your `.env` file exists in the project directory
- The file contains both `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`
- There are no extra spaces or quotes around the values

### "Failed to send Telegram notification" message

This can happen if:
- Your bot token is incorrect
- Your chat ID is incorrect
- You haven't started a chat with your bot yet (send at least one message to it first)
- You have network connectivity issues

### Testing the bot manually

You can test if your bot credentials work by running this command:
```bash
curl -X POST "https://api.telegram.org/bot<YOUR_BOT_TOKEN>/sendMessage" \
     -d "chat_id=<YOUR_CHAT_ID>" \
     -d "text=Test message"
```

Replace `<YOUR_BOT_TOKEN>` and `<YOUR_CHAT_ID>` with your actual values.

## Privacy Note

- Your `.env` file is automatically excluded from git (via `.gitignore`)
- Never commit your bot token or chat ID to version control
- The bot token gives full control over your bot, keep it secure!
