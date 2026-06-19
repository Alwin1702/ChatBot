# Interactive ChatBot with Voice and Text Support

A professional, modular Python chatbot application that allows users to interact via traditional text input or spoken voice commands. It features built-in speech recognition, text-to-speech output, and automated conversation logging.

## Features

- **Text Input**: Type your queries directly into the terminal.
- **Voice Input**: Speak your queries using your microphone.
- **Speech-to-Text**: High-accuracy voice transcription using Google Speech Recognition.
- **Text-to-Speech**: Audible, human-like voice responses utilizing the `pyttsx3` engine.
- **Conversation Logging**: Automatically records and timestamps all interactions into a local text file.
- **Date and Time Responses**: Dynamically checks and returns the current system time and date.

## Technologies Used

- **Python** (Core application logic)
- **SpeechRecognition** (Microphone audio capture and decoding)
- **PyAudio** (Underlying audio I/O library for microphone access)
- **pyttsx3** (Offline text-to-speech conversion)

## Installation Steps

1. **Clone or Download** the repository to your local machine.
2. Ensure you have **Python 3.x** installed.
3. Open a terminal or command prompt and navigate to the project directory:
   ```bash
   cd path/to/chatbot_project
   ```
4. Install the required dependencies using the provided `requirements.txt` file:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: Depending on your operating system, PyAudio might require additional system-level audio libraries to install successfully).*

## How to Run

1. Navigate to the project root directory in your terminal.
2. Execute the main application file:
   ```bash
   python main.py
   ```
3. You will be greeted by an interactive menu. Select `1` to type a message, `2` to use your microphone, or `3` to exit.

## Folder Structure

```text
chatbot_project/
│
├── main.py                  # Main entry point and interactive menu
├── requirements.txt         # Project dependencies
├── README.md                # Project documentation
│
├── chatbot/                 # Core modular packages
│   ├── __init__.py          # Marks the directory as a Python package
│   ├── speech_input.py      # Handles microphone listening and Speech-to-Text
│   ├── speech_output.py     # Handles Text-to-Speech output
│   ├── chatbot_engine.py    # Core logic and response generation
│   └── logger.py            # Handles appending transcripts to log files
│
└── logs/                    # Generated log files
    └── conversation_log.txt # Persistent timestamped chat history
```

## Example Output

```text
=================================
        CHATBOT
=================================
1. Text Input
2. Voice Input
3. Exit

Choose an option (1/2/3): 2
Listening...
Processing...
You said: hello how are you
Bot: Hello! How can I help you today?
```

## Future Improvements

- **Integrate advanced AI**: Connect the engine to external APIs (like Gemini or OpenAI) for dynamic, context-aware responses.
- **Graphical User Interface (GUI)**: Build a user-friendly frontend using Tkinter, PyQt, or a modern web framework.
- **Multi-language Support**: Expand the SpeechRecognition and Text-to-Speech engines to handle multiple languages.
- **Contextual Memory**: Upgrade the chatbot engine to remember previous turns in the conversation to allow for follow-up questions.

## Author

Created by **Alvin**. Feel free to fork this project, submit pull requests, or reach out with suggestions and contributions!
