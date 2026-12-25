"""Optional Ollama adapter. Requires a separately installed local model."""
import json
from urllib.request import Request, urlopen


def generate(model: str, prompt: str, timeout: float = 30) -> str:
    if not model.strip() or timeout <= 0:
        raise ValueError("Supply a model name and positive timeout")
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode()
    request = Request("http://127.0.0.1:11434/api/generate", data=payload,
                      headers={"Content-Type": "application/json"}, method="POST")
    with urlopen(request, timeout=timeout) as response:
        body = json.load(response)
    answer = body.get("response")
    if not isinstance(answer, str):
        raise ValueError("Unexpected model response")
    return answer
