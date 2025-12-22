import os
import torch
import numpy as np
import soundfile as sf
from kokoro import KPipeline

class KokoroModel:
    def __init__(self):
        self.pipeline = KPipeline(
            lang_code="a",
            repo_id="hexgrad/Kokoro-82M"
        )
        self.male_voice = "am_echo"
        self.female_voice = "af_heart"

        self.sample_rate = 24000
        self.base_path = "audio_outputs/kokoro"

    def generate(self, prompt: str, gender:str = "female",audio_name: str = "output", audio_path = None) -> str:
        os.makedirs(self.base_path, exist_ok=True)

        if gender == "male":
            voice = self.male_voice
        else:
            voice = self.female_voice

        if audio_path is None:
            audio_path = os.path.join(self.base_path, f"{audio_name}.wav")

        generator = self.pipeline(prompt, voice=voice)

        for _, _, audio in generator:
            audio = audio.to(torch.float32)
            sf.write(audio_path, audio, self.sample_rate)
            break

        return audio_path
