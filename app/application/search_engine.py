from app.application.embedding_model import EmbeddingModel
from app.application.vectore_store import VectorStore
from app.domain.document import Document

class SearchEngine:
    def __init__(
        self,
        embedding_model: EmbeddingModel,
        vector_store: VectorStore
    ) -> None:
        self.embedding_model = embedding_model
        self.vector_store = vector_store
    
    def index(self, documents: list[Document]) -> None:
        vectors = [
            self.embedding_model.embed(document.text)
            for document in documents
        ]
        self.vector_store.add(documents, vectors)
        
    def search(
        self, 
        query: str,
        top_k: int = 5,
        filters: dict | None = None
    ) -> list[dict]:    
        query_vector = self.embedding_model.embed(query)
        return self.vector_store.search(
            query_vector= query_vector,
            top_k= top_k,
            filters= filters
        )
            