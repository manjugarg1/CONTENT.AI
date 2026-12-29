
from rag.vector_store import ResearchVectorStore

# Initialize vector store
store = ResearchVectorStore()

# Sample research documents
documents = [
    "Artificial intelligence can personalize student learning.",
    "AI tools can help teachers automate repetitive tasks.",
    "Responsible AI use requires privacy protection and human oversight.",
    "Machine learning can help analyze educational performance."
]

# Store document embeddings
store.add_documents(documents)

# Retrieve relevant information
results = store.search(
    "How can AI improve personalized education?",
    top_k=3
)

print("\n===== RAG RETRIEVAL RESULTS =====\n")

for result in results:
    print("-", result)
