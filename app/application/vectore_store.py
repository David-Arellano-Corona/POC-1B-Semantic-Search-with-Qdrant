from abc import ABC, abstractmethod
from app.domain.document import Document

class VectorStore(ABC):
    @abstractmethod
    def add(
        self, 
        documents: list[Document],
        vectors: list[list[float]]
    ) -> None:
        pass
    
    @abstractmethod
    def search(
        self,
        query_vector: list[float],
        top_k: int,
        filters: dict | None = None
    ) -> list[dict]:
        pass