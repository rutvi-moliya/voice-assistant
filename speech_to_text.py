import threading
import queue
import speech_recognition as sr
from config import LANGUAGE

class SpeechRecognizer:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self._stop_event = threading.Event()

        print("Adjusting for ambient noise...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Ready")
    
    def listen(self, timeout=5, phrase_time_limit=10):
        try:
            with self.microphone as source:
                print("Listening...")
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)

            print("Processing speech...")
            return self.recognizer.recognize_google(audio, language=LANGUAGE)

        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Error with speech recognition: {e}")
            return None
    
    def start_listening(self, out_queue: queue.Queue, timeout=5, phrase_time_limit=10):
        """
        Starts continuous listening in a background thread.
        Every recognized text is put into out_queue.
        """

        self._stop_event.clear()

        def worker():
            while not self._stop_event.is_set():
                text = self.listen(timeout=timeout, phrase_time_limit=phrase_time_limit)
                if text:
                    out_queue.put(text)
        
        t = threading.Thread(target=worker, daemon=True)
        t.start()
        return t

    def stop_listening(self):
        """
        Stops the background listening loop.
        """
        self._stop_event.set()