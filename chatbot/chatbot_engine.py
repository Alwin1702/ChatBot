"""
This module contains the core logic for the chatbot.
It processes user inputs and generates appropriate responses.
"""

from datetime import datetime


class ChatbotEngine:
    """
    A class that serves as the engine for generating chatbot responses.
    """

    def get_response(self, user_input: str) -> str:
        """
        Processes the user's input and returns a corresponding response.

        Args:
            user_input (str): The text input from the user.

        Returns:
            str: The chatbot's response text.
        """
        # Convert the user input to lowercase for easier matching
        text: str = user_input.lower()

        # Determine the response based on keywords in the text
        if "hello" in text or "hi" in text:
            return "Hello! How can I help you today?"
        
        elif "how are you" in text:
            return "I am doing great. Thanks for asking."
        
        elif "your name" in text:
            return "I am ChatBot."
        
        elif "time" in text:
            # Get and format the current system time
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."
        
        elif "date" in text:
            # Get and format the current system date
            current_date = datetime.now().strftime("%Y-%m-%d")
            return f"Today's date is {current_date}."
        
        elif "help" in text:
            # Explain the available commands
            return "You can say hello, ask how I am, ask for my name, the time, the date, or say bye."
        
        elif "bye" in text:
            return "Goodbye! Have a great day."
        
        else:
            # Default response if no known keywords are found
            return "I am still learning. Can you ask something else?"

