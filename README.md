# CONTENT.AI – Multi-Agent AI-Based Content Generation and Verification Pipeline

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-purple)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![Google Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-blue)
![Tavily](https://img.shields.io/badge/Research-Tavily-orange)
![FAISS](https://img.shields.io/badge/Retrieval-FAISS-green)

**CONTENT.AI** is a multi-agent AI-based content generation and verification pipeline that automates research, content generation, editorial ref
inement, fact-checking, and quality evaluation through specialized AI agents.

The system uses **Google Gemini, LangChain, LangGraph, Tavily Search API, FAISS, Sentence Transformers, and Streamlit** to create a structured and evidence-aware content generation workflow.

---

## Overview

Creating high-quality digital content requires more than generating text. Content must be relevant, readable, engaging, suitable for its intended platform, and supported by reliable information.

CONTENT.AI addresses this challenge by dividing the content creation process into specialized stages handled by individual AI agents.

The system takes a topic, target platform, and audience as input and coordinates multiple agents to produce refined content along with research evidence, fact-checking results, and an evaluation report.

### Project Objectives

- Automate topic research and information gathering.
- Generate multiple content variations for different platforms and audiences.
- Improve content quality through automated editing.
- Verify factual claims against available research evidence.
- Evaluate content based on quality, relevance, and factual reliability.
- Introduce a feedback-driven revision cycle for content improvement.

---
## Application Preview

The CONTENT.AI interface provides an interactive dashboard for generating content, reviewing research sources, examining fact-checking results, and evaluating content quality.

## Application Preview

![CONTENT.AI Dashboard](https://raw.githubusercontent.com/manjugarg1/CONTENT.AI/main/assets/content-ai-demo.png)

## Demo Example

### Input

| Parameter | Value |
|---|---|
| Topic | Artificial Intelligence in Education |
| Platform | LinkedIn |
| Target Audience | Students and Educators |

### Pipeline Execution

```text
Research Agent
      ↓
Writer Agent
      ↓
Editor Agent
      ↓
Fact-Checking Agent
      ↓
Evaluation Agent
      ↓
Final Content
```

### Generated Content (Illustrative Example)

**Informative / Professional**

Artificial Intelligence is transforming education by enabling personalized learning experiences, supporting educators, and improving access to educational resources. As AI continues to evolve, its responsible integration can help create more adaptive and inclusive learning environments.

**Engaging / Conversational**

What if learning could adapt to your needs instead of following the same path for everyone? AI is helping make personalized education more accessible, giving students new ways to learn and educators new ways to support them.

**Creative / Attention-Grabbing**

The future of education isn't one-size-fits-all. AI is opening the door to smarter learning experiences, personalized educational journeys, and new opportunities for students and teachers.

### Verification and Evaluation

The generated content is subsequently reviewed by the Fact-Checking Agent against available research evidence and assessed by the Evaluation Agent for relevance, readability, engagement, platform suitability, and factual reliability.

*Note: The content above is an illustrative example, not a recorded output from an actual pipeline execution.*

## Project Highlights

- **Multi-Agent Orchestration:** Coordinates five specialized AI agents using LangGraph to automate the content generation and verification pipeline.
- **Research-Driven Generation:** Uses Tavily Search API to gather relevant information and source evidence before generating content.
- **LLM-Powered Content Creation:** Integrates Google Gemini through LangChain to generate three distinct content variations tailored to the target platform and audience.
- **Automated Editorial Refinement:** Improves grammar, clarity, readability, and engagement while preserving the intended meaning.
- **Evidence-Based Fact-Checking:** Evaluates factual claims against available research evidence and categorizes findings as VERIFIED, PARTIALLY VERIFIED, UNSUPPORTED, or CONTRADICTED.
- **AI-Based Quality Evaluation:** Assesses relevance, readability, engagement, platform suitability, and factual reliability.
- **Conditional Revision Workflow:** Uses evaluation feedback to trigger one additional content revision cycle when improvement is required.
- **Semantic Retrieval Support:** Incorporates Sentence Transformers and FAISS for embedding-based similarity search and contextual information retrieval.
- **Interactive Streamlit Dashboard:** Provides a user interface to review content variations, research sources, fact-checking reports, and evaluation results.

## Key Features

- **Multi-Agent Architecture:** Five specialized AI agents collaborate through a coordinated workflow.
- **Automated Research:** Uses Tavily Search API to gather topic-related information and source evidence.
- **Multiple Content Variations:** Generates three distinct content styles for the selected platform and audience.
- **AI-Based Editing:** Improves grammar, clarity, readability, hooks, and presentation.
- **Evidence-Based Fact-Checking:** Compares generated claims against available research findings and source excerpts.
- **Content Evaluation:** Assesses relevance, readability, engagement, platform suitability, and factual reliability.
- **Conditional Revision:** Performs one additional revision cycle when the content requires improvement.
- **Interactive Dashboard:** Displays content variations, research sources, fact-checking reports, and evaluation results through Streamlit.

---

## System Architecture

![CONTENT.AI System Architecture](docs/content-ai-architecture.png)

*Fig. 1. Overall Architecture of the CONTENT.AI Multi-Agent Content Generation and Verification System.*

The system follows a coordinated multi-agent architecture orchestrated using LangGraph.

```text
                  User Input
          Topic / Platform / Audience
                       |
                       v
              Research Agent
          Tavily Search & Evidence
                       |
                       v
                Writer Agent
           Generates 3 Variations
                       |
                       v
                 Editor Agent
           Refines Content Quality
                       |
                       v
             Fact-Checking Agent
          Verifies Claims with Evidence
                       |
                       v
              Evaluation Agent
           Assesses Overall Quality
                       |
                       v
               Quality Decision
                 /         \
                /           \
        Needs Improvement   Ready for Review
              |                   |
              v                   v
        One Revision          Final Output
              |
              v
      Writer → Editor
              |
              v
       Fact Checker
              |
              v
        Evaluator
              |
              v
         Final Output
```

The workflow operates on shared state containing the input parameters, research findings, generated content, fact-checking report, evaluation results, and revision count.

---

## Multi-Agent Workflow

### 1. Research / Search Agent

The Research Agent gathers relevant information about the given topic using the Tavily Search API.

**Responsibilities:**
- Search for topic-related information.
- Gather relevant research findings.
- Collect source evidence and URLs.
- Prepare a research brief for downstream agents.

The research output provides contextual information for content generation and subsequent fact-checking.

### 2. Writer Agent

The Writer Agent generates content using the research brief and the selected platform and target audience.

It produces three content variations:

| Variation | Description |
|---|---|
| Informative / Professional | Clear, structured, and informative content |
| Engaging / Conversational | Approachable and audience-oriented content |
| Creative / Attention-Grabbing | Creative presentation with engaging hooks |

### 3. Editor Agent

The Editor Agent refines the generated content to improve its overall presentation.

**Responsibilities:**
- Correct grammar and language issues.
- Improve clarity and readability.
- Refine hooks and sentence structure.
- Remove unnecessary repetition.
- Preserve original meaning and factual claims.

### 4. Fact-Checking Agent

The Fact-Checking Agent compares the content's factual claims against the available research brief and source evidence.

It classifies claims into the following categories:

| Status | Meaning |
|---|---|
| VERIFIED | Supported by available evidence |
| PARTIALLY VERIFIED | Evidence supports only part of the claim |
| UNSUPPORTED | Sufficient supporting evidence is unavailable |
| CONTRADICTED | Available evidence conflicts with the claim |

The agent provides explanations and relevant source URLs where available.

**Limitation:** Fact-checking is evidence-based and limited to the research material available to the system. It does not guarantee comprehensive independent verification of every claim or source.

### 5. Evaluation Agent

The Evaluation Agent assesses the generated content using multiple quality criteria.

**Evaluation criteria:**
- Relevance to the given topic
- Clarity and readability
- Engagement and presentation
- Platform suitability
- Grammar and content quality
- Factual reliability

It provides strengths, improvement areas, evaluation feedback, and a final recommendation:

- **Ready for Review**
- **Needs Improvement**

The evaluation result determines whether the pipeline should perform an additional revision cycle.

---

## Conditional Revision Cycle

CONTENT.AI includes a feedback-driven revision mechanism.

When the Evaluation Agent identifies content as needing improvement:

1. Evaluation feedback and the fact-checking report are passed to the Writer Agent.
2. The Writer Agent generates revised content.
3. The Editor Agent refines the revised content.
4. The Fact-Checking Agent checks the updated claims.
5. The Evaluation Agent evaluates the revised output again.

The system allows **one additional revision cycle** to avoid uncontrolled repeated generation.

---

## Research and Retrieval Support

The project incorporates web research and semantic retrieval components to support contextual information access and evidence-based generation.

| Component | Technology | Purpose |
|---|---|---|
| Web Research | Tavily Search API | Gather topic-related information and source evidence |
| Embeddings | Sentence Transformers | Convert text into semantic vector representations |
| Embedding Model | `all-MiniLM-L6-v2` | Generate text embeddings |
| Vector Search | FAISS | Support similarity-based retrieval |
| Retrieval Approach | Semantic Search / RAG-related support | Provide relevant contextual information |

These components support information retrieval and contextual grounding within the pipeline.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini |
| LLM Integration | LangChain |
| Workflow Orchestration | LangGraph |
| Web Research | Tavily Search API |
| Embedding Model | Sentence Transformers |
| Vector Database | FAISS |
| User Interface | Streamlit |
| Environment Management | Python Virtual Environment |
| Development Environment | Visual Studio Code |

---

## Repository Structure

```text
CONTENT.AI/
│
├── backend/
│   ├── agents/
│   │   ├── search_agent.py
│   │   ├── writer_agent.py
│   │   ├── editor_agent.py
│   │   ├── fact_checker_agent.py
│   │   └── evaluation_agent.py
│   │
│   ├── rag/
│   │   └── vector_store.py
│   │
│   ├── graph.py
│   ├── app.py
│   ├── config.py
│   ├── main.py
│   └── requirements.txt
│
├── docs/
│   ├── agents.md
│   ├── architecture.md
│   ├── workflow.md
│   ├── retrieval-system.md
│   ├── prompts.md
│   ├── state-management.md
│   ├── api-reference.md
│   ├── setup.md
│   ├── deployment.md
│   ├── security.md
│   ├── testing.md
│   ├── troubleshooting.md
│   ├── contributing.md
│   ├── future-roadmap.md
│   └── content-ai-architecture.png
│
├── .env.example
├── .gitignore
├── README.md
└── CHANGELOG.md
```

*This represents the main project structure. Additional files may be present in the local implementation.*

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/CONTENT.AI.git
cd CONTENT.AI
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create a Virtual Environment

```bash
python -m venv backend/.venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\backend\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
backend\.venv\Scripts\activate.bat
```

### 4. Install Dependencies

```bash
cd backend
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
# Google Gemini API
GOOGLE_API_KEY=your_google_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite

# Tavily Search API
TAVILY_API_KEY=your_tavily_api_key_here
```

The project loads environment variables from the root `.env` file.

**Important:** Never upload your actual `.env` file or API keys to GitHub.

### 6. Run the Application

From the `backend` directory:

```bash
python -m streamlit run app.py
```

Streamlit will start the application and provide a local URL in the terminal, typically:

```text
http://localhost:8501
```

Open this address in your browser.

---

## User Interface

The Streamlit application provides four primary sections:

| Tab | Purpose |
|---|---|
| Content Variations | View the generated content options |
| Research & Sources | Review research findings and source information |
| Fact Checking | Examine claim verification results |
| Evaluation | Review quality feedback and recommendations |

---

## Example Use Case

### Input

| Parameter | Example |
|---|---|
| Topic | Artificial Intelligence in Education |
| Platform | LinkedIn |
| Audience | Students and Educators |

### Workflow

```text
Research Topic
      ↓
Generate Three Content Variations
      ↓
Refine Content
      ↓
Verify Claims Against Evidence
      ↓
Evaluate Quality
      ↓
Revise If Necessary
      ↓
Present Final Results
```

### Expected Output

- Three content variations
- Research brief and source information
- Edited content
- Fact-checking report
- Evaluation feedback
- Final content recommendation

---

## Limitations

- Output quality depends on the underlying language model and available research.
- Fact-checking is limited to the evidence supplied to the agent.
- Web research may return incomplete, outdated, or irrelevant sources.
- AI-generated content may still require human review.
- Evaluation scores and recommendations are model-generated judgments rather than guaranteed objective measurements.
- The current workflow performs at most one additional revision cycle.
- The system is intended as a content assistance and verification pipeline, not a fully autonomous publishing platform.

---

## Future Enhancements

Potential improvements include:

- Advanced retrieval and hybrid search
- Improved source validation and credibility assessment
- More robust structured outputs
- Human approval and review workflows
- Enhanced evaluation and benchmarking
- Persistent conversational memory
- Multi-platform publishing integrations
- Workflow monitoring and observability
- Asynchronous agent execution
- Deployment and scalability improvements

These are planned enhancements and should not be interpreted as currently implemented features.

---

## Documentation

Detailed technical documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| `architecture.md` | System architecture and components |
| `workflow.md` | Agent execution and workflow logic |
| `agents.md` | Agent roles and responsibilities |
| `retrieval-system.md` | Research, embeddings, and retrieval |
| `prompts.md` | Agent prompt design |
| `state-management.md` | Shared state and data flow |
| `api-reference.md` | Component and workflow reference |
| `setup.md` | Local installation and configuration |
| `deployment.md` | Deployment considerations |
| `security.md` | API key handling and security practices |
| `testing.md` | Testing approach and validation |
| `troubleshooting.md` | Common issues and debugging |
| `future-roadmap.md` | Planned project improvements |

---

## License

This project is distributed under the MIT License, subject to the terms of the repository's `LICENSE` file.

---

## Project Summary

CONTENT.AI demonstrates how specialized AI agents can collaborate through a structured workflow to automate research, content generation, editing, fact-checking, and evaluation.

By combining LangGraph orchestration, Google Gemini, Tavily research, semantic retrieval support, and a Streamlit interface, the project explores a modular and evidence-aware approach to AI-based content creation.
