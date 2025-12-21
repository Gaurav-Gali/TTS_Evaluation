import os
from deepgram import DeepgramClient
from settings import Keys
from rich.console import Console

class Generate:
    def __init__(self):
        self.client = DeepgramClient(api_key=Keys.DEEPGRAM_API_KEY)
        self.audio_base_path = "audio_outputs"
        self.console = Console()

        self.male_voice = "aura-2-orion-en"
        self.female_voice = "aura-2-asteria-en"
    
    def audio(self, prompt:str, gender:str = "female", category:str = "core", audio_name:str = "output", encoding:str = "mp3") -> str:
        if gender == "male":
            self.model = self.male_voice
        else:
            self.model = self.female_voice

        audio_path = f"{self.audio_base_path}/{category}/{gender}/{audio_name}.{encoding}"
        os.makedirs(os.path.dirname(audio_path), exist_ok=True)

        response = self.client.speak.v1.audio.generate(
            text=prompt,
            model=self.model,
            encoding=encoding
        )

        with self.console.status(f"[cyan]Generating audio [{self.model}]"):
            audio_bytes = b"".join(response)

        with open(audio_path, "wb") as audio_file:
            audio_file.write(audio_bytes)
        
        return audio_path
        