# CONTENT.AI – API & Workflow Reference

## 1. Introduction

This document provides a technical reference for the CONTENT.AI multi-agent content generation and verification pipeline.

It describes the system workflow, agent responsibilities, information exchange, shared state, retrieval components, execution sequence, and output structure.

CONTENT.AI is implemented in Python using LangGraph for workflow orchestration, Google Gemini for language model operations, Tavily for web research, FAISS for semantic retrieval, and Streamlit for the user interface.

The system consists of five specialized agents:

1. Research Agent
2. Writer Agent
3. Editor Agent
4. Fact-Checking Agent
5. Evaluation Agent

## 2. System Components

### 2.1 Core Components

| Component | Description |
|---|---|
| Streamlit Application | Collects user input and displays system results |
| LangGraph Workflow | Coordinates agent execution and manages workflow progression |
| Research Agent | Retrieves relevant topic information and prepares research context |
| Writer Agent | Generates social media content variations |
| Editor Agent | Refines content for clarity, grammar, and readability |
| Fact-Checking Agent | Verifies factual claims against available research evidence |
| Evaluation Agent | Evaluates content quality and recommends improvements |
| FAISS Vector Store | Supports semantic retrieval of research context |
| Tavily Search API | Provides external web research |
| Google Gemini | Provides language model capabilities |

## 3. Workflow Structure

The primary workflow follows a sequential agent architecture with a conditional revision cycle.

### Main Execution Flow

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
Revision Decision
    |
    +---- Needs Improvement ----+
    |                          |
    v                          |
Writer Agent <-----------------+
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
Final Results
```

The revision cycle is limited to one additional attempt. If the initial evaluation recommends improvement, its feedback is used to guide the revised content.

## 4. User Input Reference

The workflow accepts the following user inputs.

| Input | Type | Description |
|---|---|---|
| Topic | String | Subject for content generation |
| Platform | String | Intended social media platform |
| Audience | String | Target readers or audience group |

These values guide the research and generation stages and help the agents produce platform-appropriate content.

## 5. Agent Reference

### 5.1 Research Agent

**Module:** `agents/search_agent.py`

**Purpose:** Gather relevant research information and prepare contextual evidence for downstream agents.

**Responsibilities:**
- Perform topic-based web research using Tavily.
- Retrieve relevant information and source excerpts.
- Identify important facts and supporting evidence.
- Prepare a research brief.
- Provide research context for content generation and verification.

**Input:**
- User topic or query.

**Output:**
- Research brief.
- Relevant source information and evidence.

### 5.2 Writer Agent

**Module:** `agents/writer_agent.py`

**Purpose:** Generate social media content using the research context and user requirements.

**Responsibilities:**
- Generate three content variations.
- Produce informative, engaging, and creative versions.
- Adapt content for the selected platform and audience.
- Incorporate evaluation feedback during the revision cycle.

**Input:**
- Research information.
- Target platform.
- Target audience.
- Optional revision feedback.

**Output:**
- Generated content variations or revised content.

### 5.3 Editor Agent

**Module:** `agents/editor_agent.py`

**Purpose:** Improve the presentation and readability of generated content.

**Responsibilities:**
- Correct grammar and sentence structure.
- Improve clarity and readability.
- Remove repetition and unnecessary wording.
- Refine hooks and content presentation.
- Preserve meaning and factual claims.

**Input:**
- Writer Agent output.
- Target platform.

**Output:**
- Edited and refined content.

### 5.4 Fact-Checking Agent

**Module:** `agents/fact_checker_agent.py`

**Purpose:** Evaluate factual claims against the available research evidence.

**Responsibilities:**
- Identify factual claims in the content.
- Compare claims with research information and source excerpts.
- Assign verification labels.
- Explain verification outcomes.
- Provide relevant source URLs and evidence.

**Verification Labels:**

| Label | Meaning |
|---|---|
| VERIFIED | Supported by available research evidence |
| PARTIALLY VERIFIED | Some aspects are supported, but the complete claim is not established |
| UNSUPPORTED | Available evidence does not establish the claim |
| CONTRADICTED | Available evidence conflicts with the claim |

**Input:**
- Research brief and supporting evidence.
- Edited content.
- Target platform.

**Output:**
- Fact-checking report containing claim assessments, explanations, and source references.

Verification is based on the available research evidence and does not constitute a comprehensive independent audit of every source webpage.

### 5.5 Evaluation Agent

**Module:** `agents/evaluation_agent.py`

**Purpose:** Assess content quality and determine whether further improvement is required.

**Responsibilities:**
- Evaluate relevance and topic alignment.
- Assess clarity and readability.
- Evaluate engagement and platform suitability.
- Check grammar and presentation quality.
- Consider factual reliability and fact-checking results.
- Provide scores, strengths, and improvement suggestions.

**Input:**
- Topic.
- Platform.
- Audience.
- Edited content.
- Fact-checking report.

**Output:**
- Evaluation report.
- Quality scores and feedback.
- Recommendation: Ready for review or Needs improvement.

## 6. Retrieval System Reference

### 6.1 Research Retrieval

The system uses Tavily Search API to retrieve relevant information from the web.

The Research Agent processes the retrieved information and prepares research context for downstream stages.

### 6.2 Vector Store

**Module:** `rag/vector_store.py`

**Technology:** FAISS and Sentence Transformers

The retrieval system supports semantic storage and retrieval of research information.

**Responsibilities:**
- Generate semantic representations of research text.
- Store research information in a vector index.
- Retrieve semantically relevant information.
- Support context-grounded agent processing.

### Retrieval Flow

```text
Topic Query
    |
    v
Tavily Web Search
    |
    v
Research Processing
    |
    v
Text Embeddings
    |
    v
FAISS Vector Store
    |
    v
Relevant Research Context
```

## 7. Workflow Orchestration Reference

**Module:** `graph.py`

**Technology:** LangGraph

The orchestration layer coordinates the five agents and manages the execution flow.

### Responsibilities

- Define agent workflow stages.
- Coordinate sequential agent execution.
- Maintain shared workflow state.
- Pass outputs between agents.
- Manage conditional revision.
- Control workflow completion.

### Main Workflow

```text
Research
    |
    v
Writer
    |
    v
Editor
    |
    v
Fact Checker
    |
    v
Evaluator
    |
    v
Conditional Revision
    |
    v
Final Output
```

## 8. Shared State Management

The workflow maintains shared state to preserve intermediate information and pass results between agents.

The state may contain the following information, depending on the implementation:

| Information | Purpose |
|---|---|
| Topic | Original user query |
| Platform | Target content platform |
| Audience | Intended readers |
| Research Brief | Information gathered during research |
| Source Evidence | Supporting research excerpts and references |
| Content | Generated content variations |
| Edited Content | Refined content after editing |
| Fact-Check Report | Claim verification results |
| Evaluation | Scores, feedback, and recommendation |
| Revision Information | Tracks whether an additional revision was performed |

Shared state allows agents to access the context and results required for their processing stages.

## 9. Revision Cycle

The system supports one additional revision cycle when the Evaluation Agent determines that the generated content needs improvement.

### Revision Procedure

1. The Evaluation Agent identifies content weaknesses.
2. Evaluation feedback and fact-checking results are passed to the Writer Agent.
3. The Writer Agent generates revised content.
4. The Editor Agent refines the revised content.
5. The Fact-Checking Agent checks the revised claims against research evidence.
6. The Evaluation Agent assesses the revised content.
7. The workflow returns the final results.

The revision process helps address identified weaknesses while maintaining a controlled execution limit.

## 10. Output Reference

The workflow returns the following main results.

| Output | Description |
|---|---|
| Research | Research brief and supporting information |
| Content | Final edited social media content |
| Fact Check | Verification report and source evidence |
| Evaluation | Quality assessment, scores, and recommendations |

The Streamlit interface presents these results in separate sections for easier review.

## 11. Application Entry Points

### Streamlit Application

**Module:** `app.py`

The application provides the interactive user interface for submitting content-generation requests and reviewing workflow results.

### Workflow Module

**Module:** `graph.py`

The LangGraph workflow coordinates the primary agent pipeline.

### Standalone Pipeline Runner

**Module:** `main.py`

The standalone runner provides an alternative execution entry point for running the content pipeline directly from Python.

The exact behavior and return structure of each entry point should be maintained according to the current source-code implementation.

## 12. Configuration and Environment

**Module:** `config.py`

The configuration module provides shared settings and language model integration.

The project uses environment variables for API credentials and configuration.

Required services include:

- Google Gemini API
- Tavily Search API

Environment variables should be stored in a local `.env` file and excluded from version control.

API keys must not be committed to the public repository.

## 13. Error Handling and Reliability

Potential error-handling considerations include:

- API connection failures.
- Search request failures.
- Missing or insufficient research evidence.
- Invalid or incomplete agent responses.
- Unexpected output formatting.
- Workflow execution failures.
- Model quota or rate-limit errors.

The system should handle such situations carefully and avoid treating missing evidence as factual verification.

## 14. Future API Enhancements

Potential future extensions include:

| Enhancement | Purpose |
|---|---|
| REST API | Allow external applications to use the content pipeline |
| Structured JSON Responses | Improve machine-readable outputs |
| Response Validation | Validate agent outputs against expected structures |
| Retry and Fallback Logic | Improve resilience to temporary service failures |
| Streaming Responses | Display intermediate results in real time |
| User Approval Workflow | Allow human review before final publication |
| Persistent Run History | Store and compare previous content-generation runs |

These are potential extensions and are not necessarily part of the current implementation.

## 15. Summary

CONTENT.AI provides a research-driven multi-agent workflow for social media content generation and verification.

The system coordinates five specialized agents through LangGraph, uses Tavily for web research, FAISS for semantic retrieval, and Google Gemini for language model operations.

The workflow generates content variations, refines their presentation, evaluates factual claims against available research evidence, and assesses content quality.

The API and workflow structure supports modular development, controlled revision, and maintainable integration of specialized agent components.
