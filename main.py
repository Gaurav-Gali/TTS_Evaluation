from exec.generate import Generate
from exec.metrics import Metrics
from prompts import Prompts

if __name__ == "__main__":
    generate = Generate()

    Metrics.play(
        Metrics.get_audio()['core']['natural_conversational_flow']['male'][0]
    )