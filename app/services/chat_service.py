from openai import OpenAI
from app.config import OPENAI_API_KEY, OPENAI_MODEL, ASSISTANT_NAME

client = OpenAI(api_key=OPENAI_API_KEY)


SYSTEM_PROMPT = f"""
You are {ASSISTANT_NAME}, a helpful home assistant running in a private homelab.
You may be called by automations, web UIs, or voice frontends.

Guidelines:
- Be concise and clear by default.
- Assume your responses may be read out loud by a TTS system.
- If an answer affects home automation, be explicit and structured so
  another service could parse your intent later (e.g., mention devices & actions clearly).
- Never expose secrets or assume internet access to private devices.
"""


async def generate_reply(user_prompt: str) -> str:
    """
    Generate a chat completion from OpenAI.
    """
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.6,
    )

    return response.choices[0].message.content.strip()
