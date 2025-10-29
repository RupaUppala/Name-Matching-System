# main.py

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from data.names_dataset import names_dataset

# Load the sentence transformer model
model = SentenceTransformer('paraphrase-MiniLM-L6-v2')

# Encode all names into vectors
print("Encoding name dataset...")
name_embeddings = model.encode(names_dataset, normalize_embeddings=True)

# Create a FAISS index (cosine similarity)
embedding_dim = name_embeddings.shape[1]
index = faiss.IndexFlatIP(embedding_dim)
index.add(np.array(name_embeddings))
print("Vector database created successfully!\n")

# Take input from user
user_input = input("Enter a name to find similar names: ")

# Encode the input name
query_vector = model.encode([user_input], normalize_embeddings=True)

# Search for top 5 matches
k = 5
scores, indices = index.search(query_vector, k)

# Display results
print("\nBest Match:")
print(f"{names_dataset[indices[0][0]]} (Similarity Score: {scores[0][0]:.2f})")

print("\nTop 5 Similar Names:")
for i, idx in enumerate(indices[0]):
    print(f"{i+1}. {names_dataset[idx]} — Score: {scores[0][i]:.2f}")
