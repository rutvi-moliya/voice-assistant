import time

from speech_to_text import SpeechRecognizer
from assistant import VoiceAssistant
from text_to_speech import TextToSpeech

WAKE_WORD = "hey assistant"
SPEAK_COOLDOWN = 0.8  # prevents hearing its own voice right after speaking

# Phrases that put the assistant back to sleep (does NOT quit the app)
SLEEP_COMMANDS = {
    "sleep",
    "go to sleep",
    "stop listening",
    "mute",
    "be quiet",
}

QUIT_COMMANDS = {
    "stop",
    "quit",
    "exit",
    "close",
    "shutdown",
    "goodbye",
}


def main():
    recognizer = SpeechRecognizer()
    assistant = VoiceAssistant()
    tts = TextToSpeech()

    assistant_active = False
    last_spoken_time = 0.0

    print("Ready.")
    print("\nSpeak anytime.")
    print(f"Say '{WAKE_WORD}' to wake me up.")
    print("Say 'stop listening' / 'go to sleep' to sleep.")
    print("Say 'quit' / 'exit' to end.\n")

    while True:
        text = recognizer.listen()
        now = time.monotonic()

        if not text:
            continue

        lower = text.lower().strip()
        print(f"\n You said: {lower}")

        # Quit app (always works)
        if lower in QUIT_COMMANDS:
            tts.speak("Goodbye!")
            print(" Goodbye!")
            break

        # If sleeping and we just spoke, ignore immediate pickup (echo guard)
        if (not assistant_active) and (now - last_spoken_time < SPEAK_COOLDOWN):
            print(" Ignoring (too soon after speaking)")
            continue

        # If sleeping, require wake word
        if not assistant_active:
            if WAKE_WORD not in lower:
                print(" Ignored — no wake word")
                continue

            # Wake up and stay awake until user tells us to sleep
            assistant_active = True

            cleaned = lower.replace(WAKE_WORD, "").strip()

            # If they only said wake word, prompt
            if not cleaned:
                print(" Awake.")
                tts.speak("I'm listening.")
                last_spoken_time = time.monotonic()
                continue

            # If wake word + question in same sentence
            query = cleaned

        else:
            # ACTIVE MODE: check for sleep commands
            if lower in SLEEP_COMMANDS:
                assistant_active = False
                tts.speak("Okay. Going to sleep.")
                last_spoken_time = time.monotonic()
                print(" Sleeping (waiting for wake word).")
                continue

            # Otherwise treat as a normal query
            query = lower

        print(" Thinking...")
        response = assistant.process_query(query)
        print(f" Response: {response}")

        print(" Speaking...")
        tts.speak(response)
        last_spoken_time = time.monotonic()


if __name__ == "__main__":
    main()
