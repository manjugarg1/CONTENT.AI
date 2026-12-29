from langchain_core.prompts import ChatPromptTemplate
# from config import llm
from config import llm, response_to_text

fact_checker_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are the Fact-Checking Agent. Check material factual claims in the posts using BOTH the research brief and the original Tavily search-result content and URLs supplied below.

For every DISTINCT material factual claim:
- Merge duplicate or near-duplicate claims across variations; count it once.
- Check exact wording, scope, numbers, dates, and causal language.
- Give one label:
  VERIFIED = supplied source-result content directly supports the complete claim.
  PARTIALLY VERIFIED = it supports only part or lacks context.
  UNSUPPORTED = insufficient evidence in supplied source-result content.
  CONTRADICTED = supplied source-result content conflicts with the claim.
- Give a brief evidence explanation and the relevant source URL.

Important:
- A source name, citation in the research brief, or URL alone is NOT evidence.
- Do not mark VERIFIED based only on the research brief's summary of a source.
- Tavily content here consists of search-result excerpts, not necessarily complete original webpages. Never claim you opened or independently audited the full webpage.
- If a snippet is too short or ambiguous, use PARTIALLY VERIFIED or UNSUPPORTED and state that full-page confirmation is needed.
- Never invent evidence, quotations, or URLs.
- Ignore opinions, hooks, and calls to action unless they assert facts.

Return:
1. Table: # | Distinct claim | Label | Evidence and source URL.
2. Counts for all four labels, counting distinct claims only.
3. A limitation note explaining that checks use supplied Tavily excerpts and the research brief.
4. Up to four recommendations for the Writer Agent.

Every distinct claim must have exactly one label. Keep concise."""),
    ("human", """Research brief:
{research}

Original source evidence returned by Tavily:
{source_evidence}

Social media content:
{content}

Platform: {platform}

Verify distinct factual claims. Do not treat attribution in the research brief alone as proof.""")
])
fact_checker = fact_checker_prompt | llm


def run_fact_checker(research, content, platform, source_evidence=""):
    response = fact_checker.invoke({
        "research": research[:9000],
        "source_evidence": source_evidence[:12000],
        "content": content[:9000],
        "platform": platform,
    })
    # return response.content.strip()
    return response_to_text(response)
