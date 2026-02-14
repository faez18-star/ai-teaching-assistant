import os
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY", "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")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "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")
