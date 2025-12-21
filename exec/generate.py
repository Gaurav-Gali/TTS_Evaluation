import os
from deepgram import DeepgramClient
from settings import Keys
from rich.console import Console

class Generate:
    def __init__(self):
        self.client = DeepgramClient(api_key=Keys.DEEPGRAM_API_KEY)
        self.audio_base_path = "audio_outputs"
        self.console = Console()
    
    def audio(self, prompt:str, model:str = "aura-asteria-en", audio_name:str = "output", encoding:str = "mp3") -> str:
        audio_path = f"{self.audio_base_path}/{model}/{audio_name}.{encoding}"
        os.makedirs(os.path.dirname(audio_path), exist_ok=True)

        response = self.client.speak.v1.audio.generate(
            text=prompt,
            model=model,
            encoding=encoding
        )

        # audio_bytes = b"".join(chunk for chunk in response)

        with self.console.status(f"[cyan]Generating audio [{model}]"):
            audio_bytes = b"".join(response)

        with open(audio_path, "wb") as audio_file:
            audio_file.write(audio_bytes)
        
        return audio_path