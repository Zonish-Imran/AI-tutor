import json
import os
from urllib.request import Request, urlopen


def answer_question(question, context=""):
    """Use OpenAI when configured, otherwise provide a transparent local answer."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if api_key:
        payload = {
            "model": os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
            "messages": [
                {"role": "system", "content": "You are a patient tutor. Explain clearly, use the supplied course material when relevant, and say when the material does not contain the answer."},
                {"role": "user", "content": f"Course material:\n{context[:12000]}\n\nQuestion: {question}"},
            ],
            "temperature": 0.3,
        }
        request = Request(
            "https://api.openai.com/v1/chat/completions",
            data=json.dumps(payload).encode(),
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(request, timeout=30) as response:
            result = json.loads(response.read())
        return result["choices"][0]["message"]["content"]

    if context:
        return "I’m running in local demo mode. Review the course material below and explain what part you’d like to explore next:\n\n" + context[:1200]
    return "I’m running in local demo mode. Add an OPENAI_API_KEY to enable personalized answers, or ask your instructor to add course material first."
