"""
Main entry point for the ChatBot application.
Integrates speech input, speech output, the chatbot engine, and conversation logging.
"""

from chatbot.speech_input import SpeechRecognizer
from chatbot.speech_output import TextToSpeech
from chatbot.chatbot_engine import ChatbotEngine
from chatbot.logger import ConversationLogger


def display_menu() -> None:
    """
    Displays the main menu of the chatbot application.
    """
    print("\n=================================")
    print("        CHATBOT")
    print("=================================")
    print("1. Text Input")
    print("2. Voice Input")
    print("3. Exit")


def main() -> None:
    """
    The main execution function of the application.
    Orchestrates input selection, response generation, speech output, and logging.
    """
    # Initialize all chatbot components
    recognizer = SpeechRecognizer()
    tts = TextToSpeech()
    engine = ChatbotEngine()
    logger = ConversationLogger()

    while True:
        display_menu()
        
        try:
            choice: str = input("\nChoose an option (1/2/3): ").strip()
            
            if choice == "3":
                print("Exiting chatbot...")
                break
                
            user_text: str = ""
            
            if choice == "1":
                # Handle text input
                user_text = input("You: ").strip()
            elif choice == "2":
                # Handle voice input
                user_text = recognizer.listen()
                if not user_text:
                    continue  # If speech wasn't recognized, prompt again
                print(f"You said: {user_text}")
            else:
                # Handle invalid menu choices
                print("Invalid choice. Please select 1, 2, or 3.")
                continue

            if not user_text:
                continue

            # Process the input and get a response
            response: str = engine.get_response(user_text)
            
            # Display and speak the response
            print(f"Bot: {response}")
            tts.speak(response)
            
            # Log the conversation
            logger.log("USER", user_text)
            logger.log("BOT", response)

            # Check if user wants to exit after sending bye
            if "bye" in user_text.lower():
                break

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\nExiting chatbot...")
            break
        except Exception as e:
            # Catch all other exceptions
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
