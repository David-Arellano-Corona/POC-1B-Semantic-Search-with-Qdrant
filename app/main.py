from app.application.search_engine import SearchEngine
from app.domain.document import Document
from app.infrastructure.qdrant_vector_store import QdrantVectoreStore
from app.infrastructure.sentence_transformer_embedding_model import (
    SentenceTransformerEmbeddingModel,
)

def main() -> None:
    embedding_model = SentenceTransformerEmbeddingModel()
    
    vector_store = QdrantVectoreStore(
        collection_name="support_tickets",
        vector_size=384
    )
    
    search_engine = SearchEngine(
        embedding_model=embedding_model,
        vector_store=vector_store
    )
    
    documents = [
        Document(
            id=1,
            text="No puedo entrar a mi cuenta",
            metadata={"category": "support", "priority": "high"},
        ),
        Document(
            id=2,
            text="Olvidé mi contraseña y necesito recuperarla",
            metadata={"category": "support", "priority": "medium"},
        ),
        Document(
            id=3,
            text="Quiero aumentar el límite de mi tarjeta de crédito",
            metadata={"category": "sales", "priority": "low"},
        ),
        Document(
            id=4,
            text="La aplicación no me deja iniciar sesión",
            metadata={"category": "support", "priority": "high"},
        ),
    ]
    
    search_engine.index(documents)
    print("\n=== Search without filters ===")
    results = search_engine.search(
        query="No puedo entrar a mi cuenta",
        top_k=3
    )
    
    for result in results:
        print(result)
        
    print("\n=== Search with filter: category=support ===")
    
    filtered_results = search_engine.search(
        query="No puedo entrar a mi cuenta",
        top_k=3,
        filters={
            "category":"support"
        }
    )
    
    for result in filtered_results:
        print(result)

if __name__ == "__main__":
    main()        