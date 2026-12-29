
from agents.search_agent import run_search_agent
from agents.writer_agent import run_writer_agent
from agents.editor_agent import run_editor_agent
from agents.fact_checker_agent import run_fact_checker
from agents.evaluation_agent import run_evaluation_agent


def run_content_pipeline(topic, platform, audience):

    print("\n1. SEARCH AGENT RUNNING...")
    research = run_search_agent(topic)

    print("\n2. WRITER AGENT RUNNING...")
    content = run_writer_agent(
        research,
        platform,
        audience
    )

    print("\n3. EDITOR AGENT RUNNING...")
    edited_content = run_editor_agent(
        content,
        platform
    )

    print("\n4. FACT-CHECKING AGENT RUNNING...")
    fact_report = run_fact_checker(
        research,
        edited_content,
        platform
    )

    print("\n5. EVALUATION AGENT RUNNING...")
    evaluation = run_evaluation_agent(
        topic,
        platform,
        audience,
        edited_content,
        fact_report
    )

    # Step 6: Iterative improvement
    if "needs improvement" in evaluation.lower():

        print("\n6. CONTENT NEEDS IMPROVEMENT.")
        print("Sending evaluation feedback to Writer Agent...")

        # Writer improves the previous content
        revised_content = run_writer_agent(
            research=research,
            platform=platform,
            audience=audience,
            feedback=evaluation + "\n\nFact-check report:\n" + fact_report
        )

        # Editor refines the revised content
        print("\n7. EDITOR AGENT REFINING REVISED CONTENT...")
        edited_content = run_editor_agent(
            revised_content,
            platform
        )

        # Fact-check revised content again
        print("\n8. FACT-CHECKING REVISED CONTENT...")
        fact_report = run_fact_checker(
            research,
            edited_content,
            platform
        )

        # Evaluate revised content
        print("\n9. EVALUATING REVISED CONTENT...")
        evaluation = run_evaluation_agent(
            topic,
            platform,
            audience,
            edited_content,
            fact_report
        )

    print("\n========== FINAL CONTENT ==========")
    print(edited_content)

    print("\n========== FACT-CHECK REPORT ==========")
    print(fact_report)

    print("\n========== FINAL EVALUATION ==========")
    print(evaluation)

    return {
        "research": research,
        "content": edited_content,
        "fact_check": fact_report,
        "evaluation": evaluation
    }


if __name__ == "__main__":

    run_content_pipeline(
        topic="Artificial Intelligence in Education",
        platform="LinkedIn",
        audience="Students and educators"
    )
