from qdrant_client import QdrantClient

def main() -> None:
    client = QdrantClient(host="localhost", port=6333)
    
    collection_name = "support_tickets"
    
    points, _ = client.scroll(
        collection_name=collection_name,
        limit=10,
        with_vectors=True,
        with_payload=True
    )
    
    for point in points:
        print("\n==============================")
        print(f"ID: {point.id}")
        print(f"Payload: {point.payload}")

        if point.vector:
            print(f"Vector size: {len(point.vector)}")
            print(f"First 5 dimensions: {point.vector[:5]}")
    
if __name__ == "__main__":
    main()    