from sentence_transformers import SentenceTransformer
import torch

# MPS device for Apple M3
device = "cpu"
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"

# Use a small, fast embedding model for headlines
model = SentenceTransformer("all-MiniLM-L6-v2", device=device)

def get_embedding(text: str) -> list[float]:
    """
    Returns a 384-dimensional embedding for a given text
    """
    emb = model.encode(text, convert_to_numpy=True, normalize_embeddings=True)
    return emb.tolist()
