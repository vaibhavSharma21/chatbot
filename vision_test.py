
from pathlib import Path
import ollama

image_path = Path(r"D:\LLM\uploads\jaip_photo.jpg")

print("Exists:", image_path.exists())

response = ollama.chat(
    model="gemma4:e4b",
    messages=[
        {
            "role": "user",
            "content": "Describe this image in detail.",
            "images": [image_path.read_bytes()]
        }
    ]
)

print(response["message"]["content"])
