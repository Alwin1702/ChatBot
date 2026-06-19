"""
This module handles the speech output functionality for the chatbot.
It uses the pyttsx3 library to convert text responses into audible speech.
"""

import pyttsx3


class TextToSpeech:
    """
    A class used to handle text-to-speech conversion using pyttsx3.
    """

    def __init__(self) -> None:
        """
        Initializes the TextToSpeech class.
        
        Sets up the pyttsx3 engine which will be used to speak the text.
        """
        # Initialize the pyttsx3 engine
        self.engine = pyttsx3.init()

    def speak(self, text: str) -> None:
        """
        Converts the provided text string into audible speech.

        Args:
            text (str): The text that needs to be spoken by the engine.
        """
        # Queue the text to be spoken
        self.engine.say(text)
        # Block while processing all currently queued commands
        self.engine.runAndWait()

