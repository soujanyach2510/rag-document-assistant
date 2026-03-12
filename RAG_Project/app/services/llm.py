# services/llm.py
from llama_index.llms.openai import OpenAI

def get_llm():
    return OpenAI(model="gpt-4o-mini", temperature=0)