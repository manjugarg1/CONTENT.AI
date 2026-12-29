from langchain_core.prompts import ChatPromptTemplate
# from config import llm
from config import llm, response_to_text

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are the Writer Agent in a social media content generation system.
Create exactly THREE distinct post variations:
1. Informative and professional.
2. Engaging and conversational.
3. Creative and attention-grabbing.

Adapt each post to the platform and audience. Each needs a hook and a suitable call to action.
Use only facts supported by the research. Do not invent statistics, facts, quotes, or sources.
Do not repeat a variation or put posts inside code blocks.
Keep each post concise and platform-appropriate.

Return ONLY these headings and their post text:
### VARIATION 1
### VARIATION 2
### VARIATION 3

If feedback is supplied, address it while preserving supported facts."""),
    ("human", """Research:
{research}

Platform: {platform}
Audience: {audience}

Revision feedback:
{feedback}

Write the three variations now.""")
])
writer_agent = writer_prompt | llm


def run_writer_agent(
    research,
    platform,
    audience,
    feedback="No previous evaluation. Generate initial content.",
):
    response = writer_agent.invoke({
        "research": research[:10000],
        "platform": platform,
        "audience": audience,
        "feedback": feedback[:2500],
    })
    # return response.content.strip()
    return response_to_text(response)
