# agent/retriever.py

import pandas as pd
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# 🔹 Load CSV corpus
df = pd.read_csv(r"D:\Hackethon\data\support_tickets.csv")   # <-- your file path

# 🔹 Combine relevant fields into text
def combine_text(row):
    parts = []
    if "title" in row:
        parts.append(str(row["title"]))
    if "content" in row:
        parts.append(str(row["content"]))
    if "company" in row:
        parts.append(str(row["company"]))
    return " ".join(parts)

documents = df.apply(combine_text, axis=1).tolist()

# 🔹 Create embeddings
doc_embeddings = model.encode(documents, show_progress_bar=True)

# 🔹 Build FAISS index
dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_embeddings))

# 🔹 Retrieval function
def retrieve(query, k=3):
    q_emb = model.encode([query])
    distances, indices = index.search(np.array(q_emb), k)

    results = []
    for i in indices[0]:
        results.append(documents[i])

    return results