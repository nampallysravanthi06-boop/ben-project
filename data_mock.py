import csv
import os
from database.chroma_store import add_documents

# Point to User's explicit files directory
FILES_DIR = os.path.dirname(os.path.abspath(__file__))

def populate_mock_data():
    hist_path = os.path.join(FILES_DIR, "historical_data.csv")
    
    documents = []
    metadatas = []
    ids = []
    
    if not os.path.exists(hist_path):
        print(f"File not found: {hist_path}")
        return
        
    with open(hist_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader):
            # Create a rich natural language string for the embeddings
            doc_str = (
                f"On {row['date']} ({row['day_type']}) during {row['time_slot']}, {row['route_name']} "
                f"({row['route_id']}, {row['vehicle_type']}) experienced a {row['delay_minutes']} minute delay. "
                f"Weather was {row['weather']}. Passenger count: {row['passenger_count']}."
            )
            documents.append(doc_str)
            metadatas.append({
                "source": "historical_data",
                "route_id": row['route_id'],
                "day_type": row['day_type']
            })
            ids.append(f"hist_{i}")
            
    print(f"Adding {len(documents)} real historical context documents to ChromaDB...")
    # Add them in batches to prevent overloading the local DB
    batch_size = 50
    for j in range(0, len(documents), batch_size):
        add_documents(
            documents[j:j+batch_size], 
            metadatas[j:j+batch_size], 
            ids[j:j+batch_size]
        )
    print("Real context populated successfully.")

if __name__ == "__main__":
    populate_mock_data()
