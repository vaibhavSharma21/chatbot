
"""
assistant.py
"""

from ollama_client import OllamaClient
from file_handler import FileHandler


class AIAssistant:

    def __init__(self):

        self.ollama = OllamaClient()

        self.file_handler = FileHandler()

    def generate_response(self, messages):

        return self.ollama.chat(messages)

    def stream_response(self, messages):

        return self.ollama.stream_chat(messages)
    
    def analyze_image(self, image_path, prompt):
        """
        Analyze an uploaded image.
        """

        return self.ollama.analyze_image(
            image_path,
            prompt
        )

