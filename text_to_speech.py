import os
import time
import subprocess
from openai import OpenAI
from config import OPENAI_API_KEY


class TextToSpeech:
    """Text-to-speech using OpenAI and Windows MP3 playback."""

    def __init__(self, voice: str = "alloy", model: str = "gpt-4o-mini-tts"):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.voice = voice
        self.model = model

        self.audio_dir = "audio"
        os.makedirs(self.audio_dir, exist_ok=True)

    def speak(self, text: str) -> str:
        filename = f"response_{int(time.time() * 1000)}.mp3"
        filepath = os.path.join(self.audio_dir, filename)

        with self.client.audio.speech.with_streaming_response.create(
            model=self.model,
            voice=self.voice,
            input=text,
            response_format="mp3",
        ) as response:
            response.stream_to_file(filepath)

        print("🔊 Audio file size:", os.path.getsize(filepath), "bytes")

        self._play(filepath)
        return filepath

    def _play(self, filepath: str) -> None:
        import os
        import subprocess

        if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
            print("⚠️ Audio file missing or empty:", filepath)
            return

        # ffplay plays audio with no UI window
        subprocess.run(
            ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", filepath],
            check=False
    )
