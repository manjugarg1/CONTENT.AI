import os
from pathlib import Path
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_core.prompts import ChatPromptTemplate
# from config import llm
from config import llm, response_to_text
from rag.vector_store import ResearchVectorStore

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY not found in the root .env file.")

tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
research_store = ResearchVectorStore()

research_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are the Research Agent. Create a concise research brief with a topic overview, 3-5 key findings, relevant facts, content angles, and claims needing verification. Use only supplied material. Do not invent facts or sources. Do not write social posts. Keep it around 250-350 words."""),
    ("human", "Topic: {topic}\n\nRetrieved research:\n{context}")
])
research_chain = research_prompt | llm


def run_search_agent(topic):
    search_results = tavily_client.search(
        query=topic, search_depth="basic", max_results=3, include_answer=False
    )
    results = search_results.get("results", [])
    if not results:
        raise ValueError("No web search results found. Try a more specific topic.")

    documents, evidence = [], []
    for i, item in enumerate(results, 1):
        title = item.get("title") or "Untitled"
        url = item.get("url") or "URL unavailable"
        snippet = item.get("content") or ""
        documents.append(f"Title: {title}\nURL: {url}\nContent: {snippet}")
        evidence.append(
            f"SOURCE {i}\nTitle: {title}\nURL: {url}\n"
            f"Tavily search-result content:\n{snippet}"
        )

    # Isolate each run so unrelated older topics cannot contaminate retrieval.
    research_store.clear()
    research_store.add_documents(documents)
    retrieved = research_store.search(topic, top_k=3)
    context = "\n\n".join(retrieved) if retrieved else "\n\n".join(documents)
    response = research_chain.invoke({"topic": topic, "context": context[:12000]})

    sources = ["", "## Sources Retrieved from Web Search"]
    for i, item in enumerate(results, 1):
        sources.append(
            f"{i}. {item.get('title') or 'Untitled'}\n"
            f"   URL: {item.get('url') or 'URL unavailable'}"
        )

    return {
        # "research": response.content.strip() + "\n\n" + "\n".join(sources),
        "research": response_to_text(response) + "\n\n" + "\n".join(sources),
        "source_evidence": "\n\n".join(evidence),
    }
