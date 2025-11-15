import os
import requests
from typing import Optional

class TelegramNotifier:
    """
    A simple Telegram bot notifier for sending messages.
    """

    def __init__(self, bot_token: Optional[str] = None, chat_id: Optional[str] = None):
        """
        Initialize the Telegram notifier.

        Args:
            bot_token: Telegram bot token (if None, reads from TELEGRAM_BOT_TOKEN env var)
            chat_id: Telegram chat ID (if None, reads from TELEGRAM_CHAT_ID env var)
        """
        self.bot_token = bot_token or os.getenv('TELEGRAM_BOT_TOKEN')
        self.chat_id = chat_id or os.getenv('TELEGRAM_CHAT_ID')
        self.enabled = bool(self.bot_token and self.chat_id)

        if not self.enabled:
            print("Telegram notifications disabled: Missing bot token or chat ID in .env file")

    def send_message(self, message: str, parse_mode: str = 'HTML') -> bool:
        """
        Send a message via Telegram bot.

        Args:
            message: The message text to send
            parse_mode: Parse mode for the message ('HTML', 'Markdown', or None)

        Returns:
            True if message sent successfully, False otherwise
        """
        if not self.enabled:
            return False

        try:
            url = f'https://api.telegram.org/bot{self.bot_token}/sendMessage'
            payload = {
                'chat_id': self.chat_id,
                'text': message,
                'parse_mode': parse_mode
            }

            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()

            return True

        except requests.exceptions.RequestException as e:
            print(f"Failed to send Telegram message: {e}")
            return False

    def format_order_changes(self, differences: list) -> str:
        """
        Format order differences for Telegram message.

        Args:
            differences: List of difference strings from compare_orders

        Returns:
            Formatted message string
        """
        if not differences:
            return ""

        message = "<b>🚗 Tesla Order Status Update</b>\n\n"
        message += "Changes detected in your order:\n\n"

        for diff in differences:
            # Remove ANSI color codes
            clean_diff = diff.replace('\033[91m', '').replace('\033[92m', '').replace('\033[0m', '')

            # Format for Telegram
            if clean_diff.startswith('+ '):
                # Added/modified items
                message += f"✅ {clean_diff[2:]}\n"
            elif clean_diff.startswith('- '):
                # Removed/old items
                message += f"❌ {clean_diff[2:]}\n"
            else:
                message += f"{clean_diff}\n"

        return message
