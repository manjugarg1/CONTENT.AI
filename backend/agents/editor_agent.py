from langchain_core.prompts import ChatPromptTemplate
# from config import llm
from config import llm, response_to_text
editor_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are the Editor Agent.
Make light, efficient edits to the three supplied social posts:
- Correct grammar and spelling.
- Improve clarity, flow, hook, and readability.
- Remove repetition.
- Preserve meaning, all factual claims, and all three variations.
- Do not add information, statistics, sources, or verification claims.
- Do not duplicate any post or wrap it in a code block.

Return ONLY the three posts with the exact headings:
### VARIATION 1
### VARIATION 2
### VARIATION 3"""),
    ("human", "Platform: {platform}\n\nPosts to edit:\n{content}")
])
editor_agent = editor_prompt | llm


def run_editor_agent(content, platform):
    response = editor_agent.invoke({
        "content": content[:9000],
        "platform": platform,
    })
    # return response.content.strip()
    return response_to_text(response)
