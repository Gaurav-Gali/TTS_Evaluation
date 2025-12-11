from models import (
    Kokoro,
    Maya,
    Vibevoice,
    Openvoice
)

from prompts.prompts import get_prompts

def main():
    Kokoro.run()
    Maya.run()
    Vibevoice.run()
    Openvoice.run()

    

if __name__ == "__main__":
    main()
