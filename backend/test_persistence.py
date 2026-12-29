
from rag.vector_store import ResearchVectorStore

# First instance: save research
store1 = ResearchVectorStore()

documents = [
    "Artificial intelligence can personalize student learning.",
    "AI tools can help teachers automate repetitive tasks.",
    "Responsible AI requires privacy protection and human oversight."
]

store1.add_documents(documents)

print("\nResearch saved successfully!")

# Second instance: simulate application restart
store2 = ResearchVectorStore()

print("\nSearching previously saved research...")

results = store2.search(
    "How can AI improve student learning?",
    top_k=3
)

for result in results:
    print("\n", result)

print("\nPersistent RAG test completed!")
