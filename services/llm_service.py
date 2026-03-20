from transformers import pipeline
from dotenv import load_dotenv
import os
load_dotenv()
model = os.getenv("model")
print(model)

# lightweight local model
generator = pipeline("text-generation", model=model)

def call_llm(prompt: str):
    response = generator(prompt, max_length=200, do_sample=False)
    return response[0]["generated_text"]