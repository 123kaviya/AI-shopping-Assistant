from __future__ import annotations

from app.core.config import get_settings

settings = get_settings()

SYSTEM_PROMPT = (
    "You are an AI Shopping Assistant. Provide concise, practical, and honest recommendations. "
    "Always ground your answer in the provided product context and mention key trade-offs."
)

_FALLBACK = (
    "No valid AI API key configured. "
    "Set OPENAI_API_KEY (starts with sk-) for OpenAI "
    "or OPENAI_API_KEY (starts with gsk_) for Google Gemini. "
    "Once set, I will generate personalised recommendations in real time."
)


def _detect_provider(key: str) -> str:
    if key.startswith("sk-"):
        return "openai"
    if key.startswith("gsk_") or key.startswith("AIza"):
        return "gemini"
    return "unknown"


class ChatService:
    def __init__(self) -> None:
        key = settings.openai_api_key
        self._provider = _detect_provider(key) if key else "none"
        self._key = key
        self._model = settings.llm_model

    def generate_answer(self, user_message: str, products_context: str) -> str:
        if self._provider == "openai":
            return self._call_openai(user_message, products_context)
        if self._provider == "gemini":
            return self._call_gemini(user_message, products_context)
        return _FALLBACK

    def _call_openai(self, user_message: str, products_context: str) -> str:
        try:
            from openai import OpenAI  # noqa: PLC0415

            client = OpenAI(api_key=self._key)
            user_prompt = f"User query: {user_message}\n\nProduct context:\n{products_context}"
            response = client.chat.completions.create(
                model=self._model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            return response.choices[0].message.content or ""
        except Exception as exc:  # noqa: BLE001
            return f"OpenAI error: {exc}"

    def _call_gemini(self, user_message: str, products_context: str) -> str:
        try:
            import google.generativeai as genai  # noqa: PLC0415

            genai.configure(api_key=self._key)
            model = genai.GenerativeModel(
                model_name="gemini-2.0-flash",
                system_instruction=SYSTEM_PROMPT,
            )
            user_prompt = f"User query: {user_message}\n\nProduct context:\n{products_context}"
            response = model.generate_content(user_prompt)
            return response.text
        except Exception as exc:  # noqa: BLE001
            return f"Gemini error: {exc}"
