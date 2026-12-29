
from agents.search_agent import run_search_agent
from agents.writer_agent import run_writer_agent
from agents.editor_agent import run_editor_agent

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

print("\n===== EDITOR AGENT OUTPUT =====\n")
print(edited_content)
