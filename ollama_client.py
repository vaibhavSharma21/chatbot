
"""
ollama_client.py

Handles communication with the Ollama server.
"""

import ollama

from config import DEFAULT_MODEL


class OllamaClient:

    def __init__(self):

        self.client = ollama.Client()

        self.model = DEFAULT_MODEL

    def chat(self, messages):

        """
        Return the complete response.
        """

        response = self.client.chat(

            model=self.model,

            messages=messages

        )

        return response["message"]["content"]

    def stream_chat(self, messages):

        """
        Stream the response token by token.
        """

        stream = self.client.chat(

            model=self.model,

            messages=messages,

            stream=True

        )

        for chunk in stream:

            yield chunk["message"]["content"]
    
    
    def analyze_image(self, image_path, prompt):
        """
        Analyze an image using the vision model.
        """

        response = self.client.chat(

            model=self.model,

            messages=[
                {
                    "role": "user",
                    "content": prompt,
                    "images": [image_path]
                }
            ]
        )
        return response["message"]["content"]

    def change_model(self, model):

        self.model = model
