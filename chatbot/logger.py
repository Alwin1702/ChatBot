"""
This module provides logging capabilities for the chatbot.
It records the conversation history into a designated text file
with appropriate timestamps.
"""

import os
from datetime import datetime


class ConversationLogger:
    """
    A class used to log conversation messages between the user and the chatbot.
    """

    def __init__(self) -> None:
        """
        Initializes the ConversationLogger class.
        
        Sets up the path to the log file and ensures that the
        logs directory exists.
        """
        self.log_dir = "logs"
        self.log_path = os.path.join(self.log_dir, "conversation_log.txt")

        # Create the logs folder if it does not exist
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)

    def log(self, sender: str, message: str) -> None:
        """
        Logs a single message from a sender with a current timestamp.

        Args:
            sender (str): The entity sending the message (e.g., 'USER' or 'BOT').
            message (str): The content of the message.
        """
        # Get the current time formatted as YYYY-MM-DD HH:MM:SS
        timestamp: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Format the log entry
        log_entry: str = f"[{timestamp}] {sender}: {message}\n"
        
        # Open the file in append mode and write the entry
        with open(self.log_path, "a", encoding="utf-8") as file:
            file.write(log_entry)

