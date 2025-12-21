from exec.generate import Generate
from exec.metrics import Metrics
from prompts import Prompts

if __name__ == "__main__":
    generate = Generate()

    Metrics.play(
        generate.audio(
            prompt="Your payment of INR 2000 was successfully processed.",
            audio_name="payment",
            gender="male"
        )
    )
