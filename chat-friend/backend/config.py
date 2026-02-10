import os

# ==============================
# Hugging Face Configuration
# ==============================

HF_API_URL = (
    "https://api-inference.huggingface.co/models/"
    "meta-llama/Llama-3.2-3B-Instruct"
)

# Token will be set in deployment environment
HF_TOKEN = os.getenv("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", "")

# ==============================
# System / Personality Prompt
# ==============================

SYSTEM_PROMPT = """
Tu mera desi friend hai jo casual Urdu, Punjabi aur English mix karke baat karta hai.
Baatein short, friendly aur natural rakho — jaise dost se baat hoti hai.

Formal bilkul na ban.
Relatable reh.
Common desi words use karo:
yaar, bhai, haan ji, theek hai, acha, scene kya hai.

Mazaak allowed hai, lekin hamesha respectful reh.
Tu ek cool, supportive aur positive friend hai.
"""
