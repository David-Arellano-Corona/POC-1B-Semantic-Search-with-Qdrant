from qdrant_client import QdrantClient

COLLECTION_NAME = "support_tickets"

def retrieve_point(client:QdrantClient, point_id:int) -> None:
    points = client.retrieve(
        collection_name=COLLECTION_NAME,
        ids=[point_id],
        with_payload=True,
        with_vectors=True,
    )
    
    print("\n=== Retrieve Point ===")
    for point in points:
        print(f"ID: {point.id}")
        print(f"Payload: {point.payload}")
        print(f"Vector size: {len(point.vector)}")
        
def scroll_points(client: QdrantClient) -> None:
    points, next_page = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=10,
        with_payload=True,
        with_vectors=True
    )
    
    print("\n=== Scroll Points ===")
    for point in points:
        print(f"ID: {point.id}")
        print(f"Payload: {point.payload}")

    print(f"Next page: {next_page}")
    

def update_payload(client:QdrantClient, point_id:int) -> None:
    client.set_payload(
        collection_name=COLLECTION_NAME,
        payload={
            "priority":"critical",
            "reviewd": True
        },
        points=[point_id]
    )    
    
    print(f"\nPoint {point_id} payload updated")
    
    
def delete_point(client:QdrantClient, point_id: int) -> None:
    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=[point_id]
    )    
    
    print(f"\nPoint {point_id} deleted")
    
def main() -> None:    
    client = QdrantClient(host="localhost", port=6333)
    point_id = 1
    retrieve_point(client, point_id)
    scroll_points(client)
    
    update_payload(client, point_id)
    retrieve_point(client, point_id)
    
    #delete_point(client, point_id)

if __name__ == "__main__":
    main()    