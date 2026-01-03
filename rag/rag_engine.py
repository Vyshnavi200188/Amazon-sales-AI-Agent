import numpy as np
from sentence_transformers import SentenceTransformer

class SimpleRAG:
    def __init__(self, docs):
        self.docs = docs
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.embeddings = self.model.encode(docs, normalize_embeddings=True)

    def retrieve(self, query, top_k=3):
        query_emb = self.model.encode([query], normalize_embeddings=True)[0]
        scores = np.dot(self.embeddings, query_emb)
        idx = np.argsort(scores)[-top_k:][::-1]
        return [self.docs[i] for i in idx], scores[idx]
