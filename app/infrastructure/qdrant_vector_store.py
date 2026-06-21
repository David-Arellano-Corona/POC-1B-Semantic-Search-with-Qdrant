from typing import Any

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    FieldCondition,
    Filter,
    MatchValue,
    PointStruct,
    VectorParams
)

from app.application.vectore_store import VectorStore
from app.domain.document import Document

class QdrantVectoreStore(VectorStore):
    def __init__(
        self,
        collection_name: str,
        vector_size: int,
        host: str = "localhost",
        port: int = 6333
    ) -> None:
        self.collection_name = collection_name
        self.client = QdrantClient(host=host, port=port)
        
        self._ensure_connection(vector_size)
     
    def _ensure_connection(self, vector_size: int) -> None:
        collections = self.client.get_collections().collections
        collection_names = {collection.name for collection in collections}
        
        if self.collection_name in collection_names:
            return
        
        self.client.create_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE
            )
        )
    
    def add(
        self, 
        documents: list[Document],
        vectors: list[list[float]]
    ) -> None:
        if len(documents) != len(vectors):
            raise ValueError("documents and vectors must have the same length")
        
        points=[]
        
        for document, vector in zip(documents, vectors):
            payload = {
                "text": document.text,
                **document.metadata
            }        
            
            points.append(
                PointStruct(
                    id=document.id,
                    vector=vector,
                    payload=payload,
                )
            )
        
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )    
        
    def search(
        self, 
        query_vector: list[float],
        top_k:int = 5,
        filters: dict[str,Any] | None = None
    ) -> list[dict]:
        qdrant_filter = self._build_filter(filters)
        
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector,
            limit=top_k,
            query_filter=qdrant_filter,
        )
        
        return [
            {
                "id":point.id,
                "score":point.score,
                "payload":point.payload
            } for point in results.points
        ]
    
    def _build_filter(
        self, 
        filters: dict[str, Any] | None
    ) -> Filter | None:
        if not filters:
            return None
        
        return Filter(
            must = [
                FieldCondition(
                    key=key,
                    match=MatchValue(value=value)
                ) for key, value in filters.items()
            ]
        )    