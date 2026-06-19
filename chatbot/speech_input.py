"""
This module handles the speech input functionality for the chatbot.
It uses the SpeechRecognition library to capture audio from the microphone
and convert it to text.
"""

import speech_recognition as sr


class SpeechRecognizer:
    """
    A class used to handle speech-to-text conversion using the microphone.
    """

    def __init__(self) -> None:
        """
        Initializes the SpeechRecognizer class.
        
        Sets up the recognizer instance used to process audio.
        """
        self.recognizer = sr.Recognizer()

    def listen(self) -> str:
        """
        Listens to the user via the microphone and converts speech to text.

        Returns:
            str: The transcribed text from the speech, or an empty string if
                 recognition failed or an error occurred.
        """
        with sr.Microphone() as source:
            print("Listening...")
            # Adjust for ambient noise to improve accuracy
            self.recognizer.adjust_for_ambient_noise(source)
            
            try:
                # Capture the audio input from the user
                audio = self.recognizer.listen(source)
                print("Processing...")
                
                # Use Google Speech Recognition to decode the audio
                text: str = self.recognizer.recognize_google(audio)
                return text
                
            except sr.UnknownValueError:
                # Handled when speech is unintelligible
                print("Error: Could not understand the audio.")
                return ""
            except sr.RequestError as e:
                # Handled when the API request fails (e.g., no internet)
                print(f"Error: Could not request results from service; {e}")
                return ""
            except Exception as e:
                # Handled for any other general exceptions
                print(f"An unexpected error occurred: {e}")
                return ""

