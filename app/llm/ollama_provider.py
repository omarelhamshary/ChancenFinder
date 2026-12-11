import time
import requests

from app.llm.base import BaseLLM


class OllamaProvider(BaseLLM):

    def __init__(self, model: str, base_url: str):
        self.model = model
        self.base_url = base_url.rstrip("/")

    def generate(
        self,
        prompt: str,
        response_schema: dict | None = None
    ) -> str:

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "think": True,
            "options": {
                "temperature": 0,
                "num_predict": -1
            }
        }

        if response_schema is not None:
            payload["format"] = response_schema

        start_time = time.perf_counter()

        print("\nThinking mode: ENABLED")
        print("Generation token limit: UNRESTRICTED")
        print("Request read timeout: 900 seconds")

        response = requests.post(
            f"{self.base_url}/api/generate",
            json=payload,
            timeout=900
        )

        response.raise_for_status()

        result = response.json()

        elapsed_time = time.perf_counter() - start_time

        print(f"\nAI processing time: {elapsed_time:.2f} seconds")
        print(f"Input tokens: {result.get('prompt_eval_count', 0)}")
        print(f"Generated tokens: {result.get('eval_count', 0)}")
        print(f"Completion reason: {result.get('done_reason', 'Unknown')}")

        eval_count = result.get("eval_count", 0)
        eval_duration = result.get("eval_duration", 0)

        if eval_duration > 0:
            tokens_per_second = eval_count / (eval_duration / 1e9)
            print(f"Generation speed: {tokens_per_second:.2f} tokens/sec")

        if result.get("done_reason") == "length":
            raise RuntimeError(
                "AI response reached the generation or context limit."
            )

        return result["response"]