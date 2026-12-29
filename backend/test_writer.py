
from agents.search_agent import run_search_agent
from agents.writer_agent import run_writer_agent

# Step 1: Research
research = run_search_agent(
    "Artificial Intelligence in Education"
)

# Step 2: Generate content
content = run_writer_agent(
    research=research,
    platform="LinkedIn",
    audience="Students and educators"
)

print("\n===== WRITER AGENT OUTPUT =====\n")
print(content)
