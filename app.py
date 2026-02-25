from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
from pydantic import BaseModel
import fitz
import uuid
import os
import numpy as np
from typing import List, Dict, Any
import json
import faiss
from sentence_transformers import SentenceTransformer



# Configuration
DATA_DIR = "data"
INDEX_DIR = "index"
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(INDEX_DIR, exist_ok=True)

EMBED_MODEL_NAME = "all-mpnet-base-v2"
EMBED_DIM = 768
TOP_K = 5


# embed_model = SentenceTransformer(EMBED_MODEL_NAME)
# index = faiss.IndexFlatL2(EMBED_DIM)

metadata_store: Dict[int, Dict[str, Any]] = {}
next_vector_id = 0

app = FastAPI(title="Research Paper Summarizer API")



def extract_text_from_pdf(path: str) -> str:
  doc = fitz.open(path)
  pages = []
  for page in doc:
    text = page.get_text("text")
    pages. append(text)
  return "\n\n". join(pages)

def chunk_text(text: str, max_tokens: int = 500, overlap: int = 100) -> List[str]:
  chunks = []
  start = 0
  text_len = len(text)
  while start < text_len:
    end = min(start + max_tokens, text_len)
    chunk = text[start:end]
    chunks.append(chunk.strip())
    start = end - overlap
    if start < 0:
      start = 0
    if start >= text_len:
      break
  return [c for c in chunks if len(c) > 50]


def embed_texts(texts: List[str]) -> np.ndarray:
  embs = embed_model. encode(texts, convert_to_numpy=True, show_progress_bar=False)
  return embs

def persist_index():
  faiss.write_index(index, os.path.join(INDEX_DIR, "faiss.index"))
  with open(os.path.join(INDEX_DIR, "metadata.json"), "w", encoding="utf-8") as f:
    json.dump(metadata_store, f)
    
def load_index():
  global index, metadata_store, next_vector_id
  idx_path = os.path.join(INDEX_DIR, "faiss.index")
  meta_path = os.path.join(INDEX_DIR, "metadata.json")
  if os.path.exists(idx_path):
    with open(meta_path, "r", encoding="utf-8") as f:
      metadata_store = json.load(f)
    next_vector_id = max([int(k) for k in metadata_store.keys()]) + 1 if metadata_store else 0

# LLM call placeholder
def call_llm(system_prompt: str, user_prompt: str) -> str:

# Replace this with your LLM provider call.
# Example: OpenAI ChatCompletion or a local LLM inference call.
# The function should return the model's text output.
# Simple heuristic fallback: return user_prompt truncated (for testing)
  return "LLM_RESPONSE_PLACEHOLDER\n\n" + user_prompt [ : 1000]


# Background ingestion
def ingest_pdf(file_path: str, paper_id: str):
  global next_vector_id
  text = extract_text_from_pdf(file_path)
  chunks = chunk_text(text, max_tokens=3000, overlap=300)
  embeddings = embed_texts(chunks)
  for i, emb in enumerate(embeddings):
    vec_id = next_vector_id
    index.add(np.expand_dims(emb, axis=0))
    metadata_store[str(vec_id)] = {
    "paper_id": paper_id,
    "chunk_index": i,
    "text": chunks[i][:2000]
    }
    next_vector_id += 1
  persist_index()

from pydantic import BaseModel
from typing import List
class SummarizeRequest(BaseModel):
  paper_id: str
  length: str = "short" # short, medium, long
class InsightRequest(BaseModel):
  paper_id: str
  questions: List[str] = []