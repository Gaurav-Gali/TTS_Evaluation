import sounddevice as sd
import soundfile as sf

class Metrics:
    def __init__(self):
        pass

    @staticmethod
    def play(audio_path:str):
        data, samplerate = sf.read(audio_path)
        sd.play(data, samplerate)
        sd.wait()