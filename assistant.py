from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE

class VoiceAssistant:
    """
    Core assistant logic:
    - keeps short conversation history
    - sends the latest user text to OpenAI (Responses API)
    - returns the assistant's text reply
    """

    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

        self.conversation_history = []

        self.system_instructions = (
            "You are a helpful voice assistant. Keep responses concise, friendly, and conversational. Avoid long lists unless asked."
        )

    def process_query(self, text: str) -> str:
        """
        Takes user text and returns assistant text.
        Uses the Responses API (recommended for new projects).
        """
        # Save the user turn
        self.conversation_history.append({"role": "user", "content": text})

        # Keep only the last few messages to control cost + latency
        recent = self.conversation_history[-6:]  # last 6 turns (user+assistant mixed)

        # Build the input for the Responses API in "messages" format
        # We include a "system" message + recent history
        input_messages = [{"role": "system", "content": self.system_instructions}] + recent

        # Call OpenAI
        # The Responses API returns a unified response object.
        response = self.client.responses.create(
            model=MODEL_NAME,
            input=input_messages,
            temperature=TEMPERATURE,
            max_output_tokens=200,
        )

        # The SDK provides output_text for the combined text output
        assistant_text = (response.output_text or "").strip()

        # Save assistant turn for context
        self.conversation_history.append({"role": "assistant", "content": assistant_text})

        return assistant_text

    def reset_conversation(self):
        """Clear conversation history."""
        self.conversation_history = []    