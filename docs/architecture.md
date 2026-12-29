# CONTENT.AI – System Architecture

## 1. Introduction

CONTENT.AI is a multi-agent AI-based content generation and verification system designed to automate the process of researching, generating, refining, fact-checking, and evaluating social media content.

The system follows a sequential and iterative agent architecture in which each specialized agent performs a specific task and passes its output to the next stage. The workflow is orchestrated using LangGraph, while Google Gemini provides the language model capabilities required by the agents.

The system integrates web research, Retrieval-Augmented Generation (RAG), content refinement, factual verification, and quality evaluation to produce relevant, readable, and research-supported content.

## 2. High-Level Architecture

The overall architecture of CONTENT.AI is illustrated below.

![CONTENT.AI System Architecture](content-ai-architecture.png)

**Fig. 1. Overall Architecture of CONTENT.AI Multi-Agent Content Generation and Verification System.**

The system accepts a topic, target platform, and intended audience as input. These inputs pass through five specialized agents coordinated by LangGraph. The system produces refined content, a fact-checking report, and an evaluation containing quality scores and improvement suggestions.

## 3. Architectural Layers

### 3.1 Input Layer

The input layer collects the information required to generate suitable content.

**Inputs include:**

| Input | Description |
|---|---|
| Topic / Query | Subject for which content is to be generated |
| Target Platform | Social media platform such as LinkedIn, Twitter, or Instagram |
| Target Audience | Intended readers, such as students, educators, or professionals |

These inputs guide research, content generation, and platform-specific refinement.

### 3.2 Research and Data Layer

This layer gathers relevant information from external sources and prepares research context for content generation.

**Components:**

| Component | Responsibility |
|---|---|
| Tavily Search API | Searches the web and retrieves relevant research information |
| Research Agent | Processes search results and prepares a structured research brief |
| FAISS Vector Store | Stores and retrieves semantically relevant research context |
| Sentence Transformers | Generates text embeddings for semantic retrieval |

The research information provides contextual support to the downstream agents and helps ground generated content in relevant evidence.

### 3.3 Multi-Agent Processing Layer

This layer contains five specialized agents that perform different stages of the content generation and verification workflow.

#### 3.3.1 Research Agent

The Research Agent searches the web using Tavily and gathers relevant information about the user-provided topic.

**Responsibilities:**
- Retrieve relevant information from web sources.
- Identify important facts, insights, and supporting evidence.
- Prepare a structured research brief.
- Provide research context for the Writer and Fact-Checking Agents.

#### 3.3.2 Writer Agent

The Writer Agent generates social media content based on the research brief, target platform, and intended audience.

**Responsibilities:**
- Generate three content variations.
- Create informative, engaging, and creative versions.
- Adapt content according to platform and audience requirements.
- Incorporate evaluation feedback during the revision cycle when required.

#### 3.3.3 Editor Agent

The Editor Agent refines the generated content while preserving its original meaning and factual claims.

**Responsibilities:**
- Improve grammar and sentence structure.
- Enhance clarity and readability.
- Remove unnecessary repetition.
- Improve hooks, presentation, and platform suitability.

#### 3.3.4 Fact-Checking Agent

The Fact-Checking Agent evaluates factual claims in the edited content against the available research brief and supporting source evidence.

**Responsibilities:**
- Identify factual claims in the generated content.
- Compare claims with available research evidence.
- Classify claims as VERIFIED, PARTIALLY VERIFIED, UNSUPPORTED, or CONTRADICTED.
- Provide explanations and relevant source references.
- Generate a structured fact-checking report.

The verification process is based on available research evidence and source excerpts. It does not represent a comprehensive independent audit of every source webpage.

#### 3.3.5 Evaluation Agent

The Evaluation Agent assesses the overall quality of the generated content using multiple criteria.

**Evaluation criteria include:**
- Relevance to the requested topic.
- Clarity and readability.
- Engagement and presentation.
- Platform suitability.
- Grammar and content quality.
- Factual reliability.

The agent provides an evaluation score, identifies strengths and areas for improvement, and recommends whether the content is ready for review or requires further improvement.

### 3.4 Orchestration Layer

The orchestration layer manages the execution and coordination of the five agents.

**Technology Used:** LangGraph

**Responsibilities:**
- Coordinate the execution of specialized agents.
- Maintain shared workflow state and intermediate outputs.
- Pass relevant information between processing stages.
- Manage the conditional revision cycle.
- Control workflow progression and completion.

LangGraph organizes the agents into a structured workflow, allowing the system to perform content generation and verification through coordinated processing rather than isolated agent execution.

### 3.5 User Interface Layer

The user interface is implemented using Streamlit.

It provides an interface through which users can submit topics, select platforms, specify audiences, and view the generated results.

The interface organizes system results into the following sections:

- Content Variations
- Research & Sources
- Fact Checking
- Evaluation

This allows users to examine the generated content along with its research evidence, verification results, and quality assessment.

### 3.6 Output Layer

The output layer presents the final results produced by the multi-agent workflow.

**Outputs include:**

| Output | Description |
|---|---|
| Final Content | Refined social media content suitable for the selected platform |
| Fact-Check Report | Verification results, evidence explanations, and source references |
| Evaluation Report | Quality assessment, scores, strengths, and improvement suggestions |

The outputs provide users with both generated content and supporting information to assist in reviewing its quality and factual reliability.

## 4. Workflow Execution

The CONTENT.AI system follows a sequential workflow with conditional iterative refinement.

### 4.1 Main Workflow

1. The user submits a topic, target platform, and intended audience.
2. The Research Agent retrieves relevant web information and prepares a research brief.
3. The Writer Agent generates three content variations based on the research context.
4. The Editor Agent refines the generated content for clarity, grammar, readability, and presentation.
5. The Fact-Checking Agent compares factual claims against the available research evidence and prepares a verification report.
6. The Evaluation Agent assesses content quality and provides a recommendation.
7. The system determines whether the content requires further improvement.
8. If no further improvement is required, the workflow returns the final content, fact-check report, and evaluation results.

### 4.2 Conditional Revision Cycle

If the Evaluation Agent identifies that the content needs improvement, the workflow performs one additional revision cycle.

The evaluation feedback and fact-check report are passed to the Writer Agent to guide content revision.

The revised content then passes through the following stages:

**Writer Agent → Editor Agent → Fact-Checking Agent → Evaluation Agent**

The revised content is evaluated again, and the workflow returns its final results.

The system limits this additional revision cycle to one attempt to maintain a controlled execution process.

## 5. Retrieval-Augmented Generation (RAG)

CONTENT.AI incorporates a retrieval-based approach to provide relevant research context to the content generation and verification process.

The research information collected from web sources is stored and retrieved using a FAISS vector store. Sentence Transformers are used to generate semantic embeddings, enabling similarity-based retrieval of relevant research context.

### RAG Workflow

1. Relevant research information is collected through web search.
2. Research text is processed and converted into semantic embeddings.
3. Embeddings and associated research context are stored in FAISS.
4. Relevant context is retrieved based on semantic similarity.
5. Retrieved information supports downstream content generation and verification.

The retrieval process helps provide contextual grounding and improves the relevance of information used during content generation.

## 6. Shared State Management

The workflow maintains shared state to exchange information between the agents and preserve intermediate results.

The state may contain:

- User topic and query.
- Target platform and audience.
- Research brief and source evidence.
- Generated content variations.
- Edited content.
- Fact-checking report.
- Evaluation feedback and scores.
- Revision count and workflow outputs.

Shared state enables downstream agents to access the information produced by earlier stages and supports the conditional revision workflow.

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development and agent implementation |
| Google Gemini API | Language model for research processing, content generation, editing, verification, and evaluation |
| LangChain | Language model integration and agent-related components |
| LangGraph | Agent orchestration and workflow state management |
| Tavily Search API | Web research and information retrieval |
| FAISS | Vector storage and semantic similarity retrieval |
| Sentence Transformers | Text embedding generation |
| Streamlit | Interactive web-based user interface |
| python-dotenv | Environment variable and configuration management |

## 8. Architectural Design Principles

The system follows the following architectural principles:

| Principle | Description |
|---|---|
| Modularity | Each agent performs a specialized task and can be maintained independently |
| Specialization | Different agents focus on research, writing, editing, verification, and evaluation |
| Sequential Processing | Agent outputs are passed through an organized processing pipeline |
| Shared State | Intermediate results and context are maintained across workflow stages |
| Evidence-Based Verification | Factual claims are compared against available research evidence |
| Iterative Refinement | Evaluation feedback can trigger an additional content revision cycle |
| Controlled Execution | A limited revision cycle prevents repeated, uncontrolled processing |

## 9. Summary

CONTENT.AI combines web research, semantic retrieval, specialized AI agents, workflow orchestration, factual verification, and quality evaluation into an integrated content generation system.

By coordinating five specialized agents through LangGraph, the system transforms a user-provided topic into refined social media content supported by research evidence, a fact-checking report, and an evaluation of content quality.

The architecture emphasizes modularity, evidence-based verification, and controlled iterative refinement to support the generation of relevant, readable, and review-ready content.
