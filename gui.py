"""
A Jarvis-inspired GUI for the ChatBot application using customtkinter.
Integrates speech recognition, text-to-speech, and the chatbot engine.
"""

import tkinter as tk
import customtkinter as ctk
import threading
import time
import random

from chatbot.speech_input import SpeechRecognizer
from chatbot.speech_output import TextToSpeech
from chatbot.chatbot_engine import ChatbotEngine
from chatbot.logger import ConversationLogger

# Configure basic customtkinter settings
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class JarvisUI:
    """
    The graphical user interface class for JARVIS AI.
    Handles layout, styling, and multithreaded interactions.
    """

    def __init__(self, root: ctk.CTk) -> None:
        self.root = root
        self.root.title("JARVIS AI")
        self.root.geometry("600x800")
        
        # Color Palette for Blue Neon Theme
        self.bg_color = "#0B0C10"       # Deep dark background
        self.fg_color = "#00F3FF"       # Neon cyan/blue foreground
        self.accent_color = "#1F2833"   # Dark grey accent
        self.text_color = "#C5C6C7"     # Light grey text
        
        self.font_main = ("Consolas", 14)
        self.font_title = ("Consolas", 28, "bold")
        self.font_small = ("Consolas", 10)
        
        # Initialize Core Components
        self.recognizer = SpeechRecognizer()
        self.tts = TextToSpeech()
        self.engine = ChatbotEngine()
        self.logger = ConversationLogger()

        self.glow_colors = ["#00F3FF", "#00E0FF", "#00B0FF", "#0080FF", "#00B0FF", "#00E0FF"]
        self.glow_idx = 0
        self.is_listening = False

        self._build_ui()
        
        # Start background UI update loops
        self._update_clock()
        self._glow_header()
        
        # Startup Message (triggering after a short delay)
        self.root.after(500, lambda: self._type_to_chat("SYSTEM", "JARVIS Online. Systems Ready."))
        
    def _build_ui(self) -> None:
        """
        Builds the CTk widgets and sets up the layout.
        """
        self.main_frame = ctk.CTkFrame(self.root, fg_color=self.bg_color)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Top Bar (Clock & Date)
        self.top_bar = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.top_bar.pack(fill=tk.X, padx=20, pady=(10, 0))
        
        self.date_label = ctk.CTkLabel(self.top_bar, text="", font=self.font_small, text_color=self.text_color)
        self.date_label.pack(side=tk.LEFT)
        
        self.clock_label = ctk.CTkLabel(self.top_bar, text="", font=self.font_small, text_color=self.text_color)
        self.clock_label.pack(side=tk.RIGHT)

        # Header (Animated)
        self.header_label = ctk.CTkLabel(
            self.main_frame, text="JARVIS AI", 
            font=self.font_title, text_color=self.fg_color
        )
        self.header_label.pack(pady=(10, 5))

        # Status Label
        self.status_var = tk.StringVar(value="Ready")
        self.status_label = ctk.CTkLabel(
            self.main_frame, textvariable=self.status_var, 
            font=("Consolas", 12, "italic"), text_color="#45A29E"
        )
        self.status_label.pack(pady=(0, 10))

        # Chat History Area
        self.chat_area = ctk.CTkTextbox(
            self.main_frame, wrap=tk.WORD, font=self.font_main,
            fg_color=self.accent_color, text_color=self.text_color,
            border_color=self.fg_color, border_width=1, corner_radius=10
        )
        self.chat_area.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        self.chat_area.configure(state=tk.DISABLED)

        # Waveform Canvas (For Voice Animation)
        self.waveform_canvas = tk.Canvas(
            self.main_frame, width=200, height=30, bg=self.bg_color, 
            highlightthickness=0
        )
        self.waveform_canvas.pack(pady=5)
        self.bars = []
        for i in range(10):
            x0 = 10 + i * 20
            # Draw initial flat lines
            bar = self.waveform_canvas.create_rectangle(x0, 14, x0 + 10, 16, fill=self.text_color, outline="")
            self.bars.append(bar)

        # Input Area Frame
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.input_frame.pack(padx=20, pady=(10, 20), fill=tk.X)

        # Text Input Field
        self.entry_field = ctk.CTkEntry(
            self.input_frame, font=self.font_main, fg_color=self.accent_color,
            text_color=self.fg_color, placeholder_text="Type a message...",
            border_color=self.fg_color, corner_radius=10, height=40
        )
        self.entry_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.entry_field.bind("<Return>", lambda event: self.send_text())

        # Send Button
        self.send_btn = ctk.CTkButton(
            self.input_frame, text="SEND", font=("Consolas", 12, "bold"),
            fg_color="transparent", border_color=self.fg_color, border_width=2,
            hover_color=self.accent_color, text_color=self.fg_color,
            corner_radius=10, width=80, height=40, command=self.send_text
        )
        self.send_btn.pack(side=tk.LEFT, padx=(0, 10))

        # Voice Input Button
        self.voice_btn = ctk.CTkButton(
            self.input_frame, text="VOICE", font=("Consolas", 12, "bold"),
            fg_color=self.fg_color, hover_color="#00B0FF",
            text_color=self.bg_color, corner_radius=10, width=80, height=40,
            command=self.start_voice_input
        )
        self.voice_btn.pack(side=tk.LEFT)

    def _update_clock(self) -> None:
        """Updates the digital clock and date every second."""
        now = time.localtime()
        time_str = time.strftime("%H:%M:%S", now)
        date_str = time.strftime("%Y-%m-%d", now)
        self.clock_label.configure(text=time_str)
        self.date_label.configure(text=date_str)
        self.root.after(1000, self._update_clock)

    def _glow_header(self) -> None:
        """Animates the header label color sequentially to simulate glowing."""
        self.header_label.configure(text_color=self.glow_colors[self.glow_idx])
        self.glow_idx = (self.glow_idx + 1) % len(self.glow_colors)
        self.root.after(150, self._glow_header)

    def _animate_waveform(self) -> None:
        """Animates a simple audio equalizer waveform."""
        if not self.is_listening:
            # Flatten the waveform
            for i, bar in enumerate(self.bars):
                x0 = 10 + i * 20
                self.waveform_canvas.coords(bar, x0, 14, x0 + 10, 16)
                self.waveform_canvas.itemconfig(bar, fill=self.text_color)
            return

        for i, bar in enumerate(self.bars):
            h = random.randint(2, 14)
            x0 = 10 + i * 20
            self.waveform_canvas.coords(bar, x0, 15 - h, x0 + 10, 15 + h)
            self.waveform_canvas.itemconfig(bar, fill=self.fg_color)
            
        # Recursive call to keep animating while listening
        self.root.after(100, self._animate_waveform)

    def _update_status(self, status: str) -> None:
        """Thread-safe method to update the status label."""
        self.root.after(0, self.status_var.set, status)

    def _type_to_chat(self, sender: str, message: str, index: int = 0) -> None:
        """Simulates a typewriter effect in the chat area."""
        if index == 0:
            self.chat_area.configure(state=tk.NORMAL)
            self.chat_area.insert(tk.END, f"{sender}: ")
            self.chat_area.yview(tk.END)
        
        if index < len(message):
            self.chat_area.insert(tk.END, message[index])
            self.chat_area.yview(tk.END)
            # Recursively call with slight delay to simulate typing
            self.root.after(20, self._type_to_chat, sender, message, index + 1)
        else:
            self.chat_area.insert(tk.END, "\n\n")
            self.chat_area.configure(state=tk.DISABLED)

    def _process_message(self, user_text: str) -> None:
        """Processes user input, updates GUI, gets response, speaks, and logs."""
        if not user_text.strip():
            self._update_status("Ready")
            return

        # Immediate display for user text to feel responsive
        self.root.after(0, lambda: self._type_to_chat("YOU", user_text))
        
        self._update_status("Processing...")
        
        response = self.engine.get_response(user_text)
        
        # Log conversation
        self.logger.log("USER", user_text)
        self.logger.log("BOT", response)

        # Calculate a rough delay to start bot typing after user text finishes typing out
        delay = len(user_text) * 20 + 200
        
        self.root.after(delay, lambda: self._type_to_chat("JARVIS", response))

        # Speak response (runs synchronously in this background thread)
        self._update_status("Speaking...")
        self.tts.speak(response)

        self._update_status("Ready")

    def send_text(self) -> None:
        """Handles sending text from the entry field."""
        user_text = self.entry_field.get().strip()
        self.entry_field.delete(0, tk.END)
        
        if user_text:
            threading.Thread(target=self._process_message, args=(user_text,), daemon=True).start()

    def start_voice_input(self) -> None:
        """Starts voice recognition process in a separate thread."""
        def voice_thread() -> None:
            self.is_listening = True
            # Trigger the animation on the main UI thread
            self.root.after(0, self._animate_waveform)
            self._update_status("Listening...")
            
            user_text = self.recognizer.listen()
            
            self.is_listening = False
            # Flatten waveform when done listening
            self.root.after(0, self._animate_waveform) 
            
            if user_text:
                self._process_message(user_text)
            else:
                self._update_status("Ready")

        # Disable interaction while listening
        self.voice_btn.configure(state=tk.DISABLED)
        self.send_btn.configure(state=tk.DISABLED)
        
        def run_voice() -> None:
            voice_thread()
            self.root.after(0, lambda: self.voice_btn.configure(state=tk.NORMAL))
            self.root.after(0, lambda: self.send_btn.configure(state=tk.NORMAL))
            
        threading.Thread(target=run_voice, daemon=True).start()


if __name__ == "__main__":
    app_root = ctk.CTk()
    app = JarvisUI(app_root)
    app_root.mainloop()
