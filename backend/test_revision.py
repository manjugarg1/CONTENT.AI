
from graph import decide_next_step

# Simulate an evaluation that rejects the content
test_state = {
    "topic": "AI in Education",
    "platform": "LinkedIn",
    "audience": "Students",
    "research": "Sample research",
    "content": "Sample content",
    "fact_report": "Some claims need verification",
    "evaluation": "Needs improvement. Please revise the content.",
    "revision_count": 0
}

decision = decide_next_step(test_state)

print("Routing decision:", decision)

if decision == "revise":
    print("SUCCESS: Revision branch selected!")
else:
    print("Revision branch was not selected.")
