# wrapper for OpenAI embeddings (or local models). Keep simple and swapable.
import os
import json
from .config import settings


# Example using OpenAI's embedding endpoint
from openai import OpenAI
client = OpenAI(api_key=settings.OPENAI_API_KEY)


def get_embedding(text: str) -> list:
    resp = client.embeddings.create(model="text-embedding-3-small", input=text)
    emb = resp.data[0].embedding
    return emb


# helper to store embeddings as JSON text in DB
def embedding_to_text(emb: list) -> str:
    return json.dumps(emb)


def text_to_embedding(text: str) -> list:
    return json.loads(text)