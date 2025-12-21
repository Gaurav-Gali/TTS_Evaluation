import os
from dotenv import load_dotenv

load_dotenv()

# ENVIRONMENT VARIABLES
class Keys:
    DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")