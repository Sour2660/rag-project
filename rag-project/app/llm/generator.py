import requests
from app.core.config import OLLAMA_MODEL, OLLAMA_URL

class OllamaGenerator:
    """
    Handles communication with the Ollama server.
    """

    def __init__(
        self,
        model: str = OLLAMA_MODEL,
        base_url: str = OLLAMA_URL,
    ):
        self.model = model
        self.base_url = base_url

    def generate(self, prompt: str) -> str:
        """
        Sends the prompt to Ollama and returns the generated response.

        Args:
            prompt (str):
                Prompt created by PromptBuilder.

        Returns:
            str:
                LLM generated answer.
        """

        url = f"{self.base_url}/api/generate"

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(url, json=payload)

        response.raise_for_status()

        data = response.json()

        return data["response"]