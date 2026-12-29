from typing import TypedDict, Callable, Optional, Any
from langgraph.graph import StateGraph, START, END

from agents.search_agent import run_search_agent
from agents.writer_agent import run_writer_agent
from agents.editor_agent import run_editor_agent
from agents.fact_checker_agent import run_fact_checker
from agents.evaluation_agent import run_evaluation_agent


class ContentState(TypedDict, total=False):
    topic: str
    platform: str
    audience: str
    research: str
    source_evidence: str
    content: str
    fact_report: str
    evaluation: str
    revision_count: int
    progress_callback: Optional[Callable[[str], Any]]


def notify(state, message):
    callback = state.get("progress_callback")
    if callback:
        callback(message)


def search_node(state):
    notify(state, "Searching the web and retrieving relevant research…")
    data = run_search_agent(state["topic"])
    return {"research": data["research"], "source_evidence": data["source_evidence"]}


def writer_node(state):
    notify(state, "Writer Agent is creating three content variations…")
    return {"content": run_writer_agent(
        state["research"], state["platform"], state["audience"]
    )}


def editor_node(state):
    notify(state, "Editor Agent is polishing the generated posts…")
    return {"content": run_editor_agent(state["content"], state["platform"])}


def fact_checker_node(state):
    notify(state, "Fact-Checking Agent is comparing claims with source evidence…")
    return {"fact_report": run_fact_checker(
        research=state["research"],
        content=state["content"],
        platform=state["platform"],
        source_evidence=state.get("source_evidence", ""),
    )}


def evaluation_node(state):
    notify(state, "Evaluation Agent is scoring the final content…")
    return {"evaluation": run_evaluation_agent(
        state["topic"], state["platform"], state["audience"],
        state["content"], state["fact_report"]
    )}


def revision_node(state):
    notify(state, "A quality issue was found. Running one revision…")
    feedback = state["evaluation"] + "\n\nFact-check report:\n" + state["fact_report"]
    revised = run_writer_agent(
        research=state["research"], platform=state["platform"],
        audience=state["audience"], feedback=feedback
    )
    return {"content": revised, "revision_count": state.get("revision_count", 0) + 1}


def decide_next_step(state):
    evaluation = state.get("evaluation", "").lower()
    if "recommendation: needs improvement" in evaluation and state.get("revision_count", 0) < 1:
        return "revise"
    return "finish"


workflow = StateGraph(ContentState)
workflow.add_node("search", search_node)
workflow.add_node("writer", writer_node)
workflow.add_node("editor", editor_node)
workflow.add_node("fact_checker", fact_checker_node)
workflow.add_node("evaluator", evaluation_node)
workflow.add_node("revision", revision_node)
workflow.add_edge(START, "search")
workflow.add_edge("search", "writer")
workflow.add_edge("writer", "editor")
workflow.add_edge("editor", "fact_checker")
workflow.add_edge("fact_checker", "evaluator")
workflow.add_conditional_edges(
    "evaluator", decide_next_step, {"revise": "revision", "finish": END}
)
workflow.add_edge("revision", "editor")
content_graph = workflow.compile()


def run_content_pipeline(topic, platform, audience, progress_callback=None):
    initial_state = {
        "topic": topic, "platform": platform, "audience": audience,
        "research": "", "source_evidence": "", "content": "",
        "fact_report": "", "evaluation": "", "revision_count": 0,
        "progress_callback": progress_callback,
    }
    return content_graph.invoke(initial_state)


if __name__ == "__main__":
    run_content_pipeline("Artificial Intelligence in Education", "LinkedIn", "Students and educators")
