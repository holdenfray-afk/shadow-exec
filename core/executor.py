"""
🕶️ THE SHADOW EXECUTOR — Mission planning engine with full memory
"""

from groq import Groq
from config.prompts import SHADOW_PROMPT
from core.memory import ShadowMemory


class ShadowExecutor:
    def __init__(self):
        self.memory = ShadowMemory()
        self.client = None
        self._history = []

    def set_api_key(self, key):
        self.client = Groq(api_key=key)

    def respond(self, user_input):
        if not self.client:
            return "⚠️ Enter your Groq API key in the sidebar first."

        system = SHADOW_PROMPT + "\n\n" + self.memory.context()

        messages = [{"role": "system", "content": system}]
        messages += self._history[-16:]
        messages.append({"role": "user", "content": user_input})

        try:
            completion = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                max_tokens=4096,
                temperature=0.7
            )
            reply = completion.choices[0].message.content
        except Exception as e:
            reply = f"❌ Error: {e}"

        self._history.append({"role": "user", "content": user_input})
        self._history.append({"role": "assistant", "content": reply})

        return reply

    def reset(self):
        self._history = []
