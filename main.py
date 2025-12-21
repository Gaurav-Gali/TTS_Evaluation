from models import (
    Kokoro,
    Maya,
    Vibevoice,
    Openvoice
)

from prompts.prompts import get_prompts

def main():
    prompts = get_prompts()[0:1]
    
    Kokoro.run(prompts)
    
    # Maya.run(prompts)
    # Vibevoice.run(prompts)
    # Openvoice.run(prompts)

    

if __name__ == "__main__":
    main()
