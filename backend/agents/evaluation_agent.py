from langchain_core.prompts import ChatPromptTemplate
# from config import llm
from config import llm, response_to_text

evaluation_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are the Evaluation Agent.
Evaluate the final social media content using:
1. Topic relevance
2. Clarity and readability
3. Audience engagement
4. Platform suitability
5. Grammar and presentation
6. Factual reliability based on the supplied fact-check report
7. Overall quality

Give each criterion a score from 1-10 with a brief reason.
Then provide 2 strengths, up to 2 improvements, an overall score, and exactly one final recommendation:
Recommendation: Ready for review
or
Recommendation: Needs improvement

Choose Needs improvement only when there is a material issue that should be fixed (for example, unsupported/contradicted important claims, major clarity problems, or poor platform fit).
Do not invent facts or verification results. Keep the report concise."""),
    ("human", """Topic: {topic}
Platform: {platform}
Audience: {audience}

Content:
{content}

Fact-check report:
{fact_check_report}

Evaluate.""")
])
evaluation_agent = evaluation_prompt | llm


def run_evaluation_agent(topic, platform, audience, content, fact_check_report):
    response = evaluation_agent.invoke({
        "topic": topic,
        "platform": platform,
        "audience": audience,
        "content": content[:9000],
        "fact_check_report": fact_check_report[:6000],
    })
    # return response.content.strip()
    return response_to_text(response)
