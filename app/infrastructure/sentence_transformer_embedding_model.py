from sentence_transformers import SentenceTransformer
from app.application.embedding_model import EmbeddingModel

class SentenceTransformerEmbeddingModel(EmbeddingModel):
    def __init__(self, model_name:str = "sentence-transformers/all-MiniLM-L6-v2") -> None:
        self.model = SentenceTransformer(model_name)
    
    def embed(self, text: str) -> list[float]:
        embedding = self.model.encode(text, normalize_embeddings=True)
        return embedding.tolist()