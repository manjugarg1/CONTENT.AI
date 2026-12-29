
from agents.search_agent import run_search_agent
from agents.writer_agent import run_writer_agent
from agents.editor_agent import run_editor_agent
from agents.fact_checker_agent import run_fact_checker

research = run_search_agent(
    "Artificial Intelligence in Education"
)

content = run_writer_agent(
    research,
    "LinkedIn",
    "Students and educators"
)

edited_content = run_editor_agent(
    content,
    "LinkedIn"
)

fact_check_report = run_fact_checker(
    research,
    edited_content,
    "LinkedIn"
)

print("\n===== FACT-CHECKING REPORT =====\n")
print(fact_check_report)
