# Workflow Documentation

## CONTENT.AI – Multi-Agent AI-Based Content Generation and Verification Pipeline

CONTENT.AI uses a multi-agent workflow to transform a user-provided topic into researched, refined, fact-checked, and evaluated social media content.

The system coordinates five specialized AI agents through LangGraph orchestration. Each agent performs a distinct task and passes its output to the next stage.

The workflow also supports one conditional revision cycle when the Evaluation Agent determines that the generated content needs improvement.

---

# 1. Workflow Overview

The main workflow consists of five agents:

1. Research Agent
2. Writer Agent
3. Editor Agent
4. Fact-Checking Agent
5. Evaluation Agent

<text color="secondary" size="sm">Main execution flow</text>

```text
User Input
    |
    v
Research Agent
    |
    v
Writer Agent
    |
    v
Editor Agent
    |
    v
Fact-Checking Agent
    |
    v
Evaluation Agent
    |
    v
Conditional Revision?
    |
    +---- Needs Improvement ----+
    |                           |
    v                           |
Final Output                    |
                                |
       Writer Agent <-----------+
            |
            v
        Editor Agent
            |
            v
     Fact-Checking Agent
            |
            v
      Evaluation Agent
            |
            v
        Final Output
```

The revision path is executed at most once.

---

# 2. Workflow Objectives

The workflow is designed to:

- Automate social media content generation.
- Gather relevant information before content creation.
- Improve content through specialized agent responsibilities.
- Verify factual claims against available research evidence.
- Evaluate content quality and platform suitability.
- Support feedback-based content refinement.
- Maintain modular and structured agent orchestration.

---

# 3. Workflow Initialization

## Component

**LangGraph Workflow**

## Responsibilities

The workflow initialization stage:

- Receives the user's content-generation request.
- Prepares the information required for agent execution.
- Initializes the shared workflow state.
- Establishes the execution sequence.
- Coordinates communication between agent nodes.

## User Inputs

| Input | Purpose |
|---|---|
| Topic | Defines the subject of the content |
| Platform | Specifies the intended publishing platform |
| Audience | Identifies the target readers |

These inputs guide research, generation, editing, and evaluation.

---

# 4. Stage 1 – Research Agent

## Component

**Research Agent**

## Responsibilities

The Research Agent gathers relevant information about the user's topic using web search.

It:

- Searches for relevant information.
- Collects supporting research and source evidence.
- Organizes findings into a research brief.
- Provides context for downstream content generation.
- Helps establish a factual foundation for the generated content.

## Technologies

- Tavily Search API
- Gemini API
- FAISS and Sentence Transformers for semantic retrieval support

## Workflow

```text
User Topic
    |
    v
Web Search
    |
    v
Relevant Information
    |
    v
Research Analysis
    |
    v
Research Brief and Source Evidence
```

## Output

The Research Agent produces a research brief and supporting source information for subsequent agents.

---

# 5. Stage 2 – Writer Agent

## Component

**Writer Agent**

## Responsibilities

The Writer Agent generates social media content using the research information and user requirements.

It:

- Uses the research brief as contextual information.
- Adapts content to the target platform.
- Considers the intended audience.
- Produces multiple content styles.
- Creates engaging and relevant messaging.

## Workflow

```text
Research Brief
      |
      v
Topic and Audience Context
      |
      v
Content Generation
      |
      v
Three Content Variations
```

## Output

The Writer Agent generates exactly three content variations:

| Variation | Purpose |
|---|---|
| Informative / Professional | Communicates useful information in a professional tone |
| Engaging / Conversational | Creates a more relatable and conversational message |
| Creative / Attention-Grabbing | Uses an engaging approach to capture audience attention |

The generated content is passed to the Editor Agent.

---

# 6. Stage 3 – Editor Agent

## Component

**Editor Agent**

## Responsibilities

The Editor Agent improves the quality and readability of generated content while preserving its original meaning.

It:

- Corrects grammatical errors.
- Improves clarity and readability.
- Removes unnecessary repetition.
- Refines hooks and presentation.
- Preserves the intended message and factual claims.

## Workflow

```text
Generated Content
      |
      v
Grammar and Clarity Improvement
      |
      v
Readability Refinement
      |
      v
Repetition Removal
      |
      v
Edited Content
```

## Output

The Editor Agent produces refined content for fact-checking and evaluation.

Editing improves presentation but does not independently establish factual accuracy.

---

# 7. Stage 4 – Fact-Checking Agent

## Component

**Fact-Checking Agent**

## Responsibilities

The Fact-Checking Agent evaluates factual claims in the edited content against the research brief and available source evidence.

It:

- Identifies factual claims.
- Compares claims with supporting research.
- Assesses the available evidence.
- Identifies unsupported or conflicting statements.
- Provides explanations and source URLs where available.

## Workflow

```text
Research Brief and Source Evidence
                |
                v
         Edited Content
                |
                v
        Claim Identification
                |
                v
        Evidence Comparison
                |
                v
        Verification Report
```

## Verification Categories

| Category | Meaning |
|---|---|
| VERIFIED | Claim is supported by available evidence |
| PARTIALLY VERIFIED | Claim has some support but requires qualification |
| UNSUPPORTED | Available evidence does not adequately support the claim |
| CONTRADICTED | Available evidence conflicts with the claim |

## Output

The Fact-Checking Agent produces a verification report containing claim assessments, explanations, and source references where available.

**Limitation:** The agent evaluates claims using the research brief and available source evidence. It does not guarantee a comprehensive independent audit of every source webpage or establish that every generated statement is factually correct.

---

# 8. Stage 5 – Evaluation Agent

## Component

**Evaluation Agent**

## Responsibilities

The Evaluation Agent assesses the quality of the edited content using the available content, user requirements, and fact-checking report.

It evaluates:

- Relevance to the topic.
- Clarity and readability.
- Engagement.
- Platform suitability.
- Grammar and presentation.
- Factual reliability.

## Workflow

```text
Edited Content
      |
      v
Fact-Checking Report
      |
      v
Quality Assessment
      |
      v
Strengths and Improvements
      |
      v
Final Recommendation
```

## Output

The Evaluation Agent provides:

- Quality assessment.
- Identified strengths.
- Areas requiring improvement.
- Feedback for possible revision.
- Final recommendation.

## Evaluation Recommendations

| Recommendation | Meaning |
|---|---|
| Ready for Review | Content is suitable for further review |
| Needs Improvement | Content requires another refinement cycle |

The recommendation is used by the workflow to determine whether the conditional revision path should execute.

---

# 9. Conditional Revision Cycle

The workflow supports one additional revision cycle when the Evaluation Agent recommends improvement.

## Revision Process

```text
Evaluation Agent
      |
      v
Needs Improvement?
      |
      +---- No ----> Final Output
      |
      v
Pass Evaluation Feedback to Writer
      |
      v
Writer Agent
      |
      v
Editor Agent
      |
      v
Fact-Checking Agent
      |
      v
Evaluation Agent
      |
      v
Final Output
```

## Responsibilities

During revision:

- Evaluation feedback is passed to the Writer Agent.
- The Writer Agent generates revised content.
- The Editor Agent refines the revised content.
- The Fact-Checking Agent checks the revised content again.
- The Evaluation Agent reassesses the result.

The workflow performs no more than one additional revision cycle, preventing indefinite execution.

The final result is returned after the initial evaluation or the revision evaluation.

---

# 10. Sequential Agent Orchestration

## Execution Model

CONTENT.AI uses a sequential multi-agent workflow in which each agent performs its task before the next stage proceeds.

The main sequence is:

```text
Research
   |
   v
Writing
   |
   v
Editing
   |
   v
Fact Checking
   |
   v
Evaluation
   |
   v
Final Result
```

## Benefits

- Clear separation of responsibilities.
- Structured information flow.
- Easier debugging of individual agents.
- Improved coordination between generation and verification.
- Consistent workflow execution.
- Feedback-based refinement.

The conditional revision path extends the sequential workflow without introducing unrestricted looping.

---

# 11. Workflow State Management

LangGraph coordinates the workflow using shared state that carries relevant information between agent nodes.

The shared state conceptually contains:

| State Information | Purpose |
|---|---|
| Topic | Maintains the user's subject |
| Platform | Guides platform-specific content |
| Audience | Maintains intended reader context |
| Research Brief | Provides research information |
| Source Evidence | Supports factual verification |
| Generated Content | Stores content produced by the Writer Agent |
| Edited Content | Stores refined content |
| Fact-Checking Report | Records verification findings |
| Evaluation Report | Stores quality assessment and feedback |
| Revision Information | Tracks whether the additional revision cycle is required |

This table describes the conceptual workflow state. Exact field names and implementation details are defined by the project's code.

---

# 12. Retrieval and Research Support

## Technologies

- Tavily Search API
- Sentence Transformers
- FAISS

## Workflow

```text
Topic
  |
  v
Web Research
  |
  v
Research Information
  |
  v
Semantic Representation
  |
  v
FAISS Retrieval Support
  |
  v
Relevant Context
  |
  v
Research and Verification Agents
```

## Responsibilities

The research and retrieval components support:

- Information gathering.
- Semantic representation of text.
- Similarity-based information retrieval.
- Access to relevant contextual information.
- Research grounding for content generation and verification.

The exact indexing, storage, and retrieval behavior depends on the implementation in `backend/rag/vector_store.py` and the Research Agent.

---

# 13. Streamlit Application Workflow

CONTENT.AI provides a Streamlit interface for interacting with the content-generation pipeline.

The interface organizes the results into four tabs.

| Tab | Purpose |
|---|---|
| Content Variations | Displays generated content options |
| Research & Sources | Presents research information and source references |
| Fact Checking | Displays claim verification results |
| Evaluation | Shows quality assessment and improvement feedback |

## User Interaction Flow

```text
User Enters Topic, Platform and Audience
                |
                v
       Workflow Execution
                |
                v
        Agent Processing
                |
                v
       Results Collection
                |
                v
       Streamlit Interface
                |
                v
       Results Displayed
```

The interface provides visibility into the different stages of content generation and verification.

---

# 14. Direct Sequential Runner

The project also contains a direct sequential execution entry point in:

`backend/main.py`

This runner invokes the agent functions in sequence and supports the conditional revision cycle.

Its conceptual execution flow is:

```text
Search Agent
     |
     v
Writer Agent
     |
     v
Editor Agent
     |
     v
Fact-Checking Agent
     |
     v
Evaluation Agent
     |
     v
Conditional Revision
     |
     v
Final Result
```

The direct runner is a separate execution path from the LangGraph workflow. The Streamlit application's workflow integration should be understood from the actual implementation in `backend/graph.py` and `backend/app.py`.

---

# 15. Error Handling Recommendations

Potential workflow improvements include:

- Handling API failures.
- Validating agent outputs.
- Managing missing research information.
- Handling malformed model responses.
- Adding retries for transient errors.
- Preventing incomplete workflow state.
- Ensuring revision routing is correctly bounded.

These recommendations describe possible improvements and do not imply that all mechanisms are currently implemented.

---

# 16. Observability Recommendations

Future enhancements may include:

| Enhancement | Purpose |
|---|---|
| Structured Logging | Simplifies debugging |
| Agent Execution Tracing | Tracks workflow stages |
| API Usage Monitoring | Helps understand usage and costs |
| Retrieval Monitoring | Helps evaluate retrieval behavior |
| Latency Measurement | Identifies performance bottlenecks |
| Workflow Dashboard | Provides execution visibility |

---

# 17. Scalability and Future Enhancements

Potential future workflow extensions include:

- Additional specialized agents.
- More advanced retrieval techniques.
- Human approval stages.
- Additional content formats.
- Multi-platform publishing support.
- Improved memory and personalization.
- Advanced evaluation and monitoring.
- More flexible workflow routing.

These features represent future development possibilities rather than current system capabilities.

---

# 18. Workflow Design Principles

| Principle | Purpose |
|---|---|
| Agent Specialization | Assigns distinct responsibilities to each agent |
| Sequential Orchestration | Maintains a structured execution order |
| Research Grounding | Provides supporting information for content generation |
| Content Refinement | Improves clarity and readability |
| Factual Verification | Assesses claims against available evidence |
| Quality Evaluation | Identifies strengths and improvement areas |
| Bounded Revision | Enables one additional refinement cycle |
| Modularity | Simplifies maintenance and extension |

---

# Summary

CONTENT.AI follows a structured multi-agent workflow that combines research, content generation, editing, factual verification, and quality evaluation.

The five specialized agents are coordinated through LangGraph, with shared state supporting information transfer between stages. A conditional revision cycle allows the system to refine content based on evaluation feedback.

The workflow integrates web research, semantic retrieval, and a Streamlit interface to support a modular AI-based content generation and verification pipeline.
