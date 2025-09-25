# 1. Read and chunk the resume (.docx)
from docx import Document

resume_path = r"C:\Users\ASUS\New folder\Ashin_K_ATS_Resume.docx"
doc = Document(resume_path)
resume_text = "\n".join([para.text for para in doc.paragraphs])
chunks = resume_text.split('\n\n')

# 2. Get embeddings for each chunk
from sentence_transformers import SentenceTransformer
import numpy as np

embedder = SentenceTransformer('all-MiniLM-L6-v2')
chunk_embeddings = embedder.encode(chunks)

# 3. Store chunk embeddings in FAISS
import faiss

dimension = chunk_embeddings.shape[1]
faiss_index = faiss.IndexFlatL2(dimension)
faiss_index.add(np.array(chunk_embeddings))

# 4. Retrieval function: get the most relevant chunks for a query
def retrieve_relevant_chunks(query, top_k=2):
    query_embedding = embedder.encode([query])
    D, I = faiss_index.search(np.array(query_embedding), top_k)
    return [chunks[i] for i in I[0]]

# 5. Example: Test retrieval
user_query = "What AI/ML projects have you done?"
relevant_chunks = retrieve_relevant_chunks(user_query, top_k=2)
print("Most relevant chunks for query:")
for i, chunk in enumerate(relevant_chunks, 1):
    print(f"Chunk {i}:\n{chunk}\n")

# 6. (Optional next step) Prepare prompt for an LLM
# You would pass the retrieved chunks as context to your LLM prompt, like:
prompt = f"""You are an assistant that answers questions about my resume.

Context:
{relevant_chunks[0]}

Question: {user_query}
Answer:"""

print("\nSample LLM prompt:\n", prompt)

# 7. (Optional) Integrate with an open-source local LLM for generation (see below for a tip)
# For local LLM: You can use llama-cpp-python or similar, e.g.:
# from llama_cpp import Llama
# llm = Llama(model_path="llama-2-7b-chat.ggmlv3.q4_0.bin")
# response = llm(prompt=prompt, max_tokens=200)
# print("LLM Answer:", response)