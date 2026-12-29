# Setup Guide

This guide explains how to install, configure, and run **CONTENT.AI – Multi-Agent AI-Based Content Generation and Verification Pipeline** locally.

The project uses Python, Streamlit, LangGraph, Google Gemini, Tavily Search API, Sentence Transformers, and FAISS to implement a multi-agent content generation and verification workflow.

---

# 1. Prerequisites

Before starting, ensure the following tools and services are available.

| Tool / Service | Purpose |
|---|---|
| Python | Main programming language |
| pip | Python package installation |
| Git | Version control |
| GitHub | Source code repository |
| VS Code | Development environment |
| Google Gemini API Key | Language model access |
| Tavily API Key | Web research and search |

A Python installation compatible with the project's dependencies is required.

---

# 2. Clone the Repository

Clone the project repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd CONTENT.AI
```

Replace `<repository-url>` with the actual GitHub repository URL.

---

# 3. Create a Virtual Environment

A Python virtual environment keeps project dependencies isolated from other Python installations.

## Windows

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.venv\Scripts\activate
```

## Verify Python

```bash
python --version
```

Verify pip:

```bash
python -m pip --version
```

---

# 4. Install Dependencies

Navigate to the backend directory:

```bash
cd backend
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

This installs the Python packages required by the application.

If dependency installation fails, verify the Python version and review the specific package error before changing package versions.

---

# 5. Environment Configuration

The project uses environment variables to configure external API access.

Create a `.env` file in the project root if one does not already exist.

Example configuration:

```env
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Replace the placeholder values with your own API credentials.

## Required API Credentials

| Variable | Purpose |
|---|---|
| `GOOGLE_API_KEY` | Authenticates access to Google Gemini |
| `TAVILY_API_KEY` | Authenticates access to Tavily Search API |

The project configuration may also define a Gemini model setting.

If `GEMINI_MODEL` is supported by the current `backend/config.py`, configure it according to the model name used by your implementation.

**Never upload the actual `.env` file to GitHub.**

---

# 6. Run the Streamlit Application

The application interface is implemented using Streamlit.

Ensure that the virtual environment is activated and the required dependencies are installed.

From the `backend` directory, run:

```bash
python -m streamlit run app.py
```

Streamlit starts the local application and provides a URL in the terminal.

Open the displayed URL in a web browser to access the CONTENT.AI interface.

---

# 7. Application Interface

The application provides four main sections.

| Section | Purpose |
|---|---|
| Content Variations | Displays generated content variations |
| Research & Sources | Displays research information and source references |
| Fact Checking | Displays claim verification results |
| Evaluation | Displays content quality scores, feedback, and recommendations |

The interface allows users to review the results produced by the multi-agent pipeline.

---

# 8. Multi-Agent Workflow

The application uses LangGraph to coordinate the specialized agents.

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
Final Results
```

The user provides:

- Topic
- Target platform
- Intended audience

The pipeline researches the topic, generates content variations, refines the content, checks factual claims, and evaluates the final output.

If the evaluation indicates that the content needs improvement, the workflow may perform one additional revision cycle.

---

# 9. Running the Standalone Pipeline

The project also includes a Python runner in `backend/main.py`.

If the standalone runner is configured correctly, it can be executed from the backend directory using:

```bash
python main.py
```

This runner is separate from the Streamlit application entry point.

The Streamlit interface uses the application workflow configured in the project, while `main.py` provides a direct pipeline execution path.

---

# 10. Project Structure

The main project structure is organized as follows:

```text
CONTENT.AI/
|
|-- backend/
|   |-- agents/
|   |   |-- search_agent.py
|   |   |-- writer_agent.py
|   |   |-- editor_agent.py
|   |   |-- fact_checker_agent.py
|   |   |-- evaluation_agent.py
|   |
|   |-- rag/
|   |   |-- vector_store.py
|   |
|   |-- graph.py
|   |-- app.py
|   |-- config.py
|   |-- main.py
|   |-- requirements.txt
|
|-- docs/
|-- .gitignore
|-- .env
|-- README.md
```

This structure separates agent implementations, retrieval functionality, workflow orchestration, configuration, application interface, and documentation.

---

# 11. Troubleshooting

## Issue 1: Missing API Key

### Possible Error

```text
Authentication Error
```

### Possible Causes

- API key is missing.
- `.env` file is not being loaded.
- Environment variable name does not match the configuration.
- API key is invalid.

### Solution

Verify that the required variables are configured in the project root `.env` file.

```env
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Check the environment-loading logic in `backend/config.py`.

Do not print actual API key values while debugging.

---

## Issue 2: Gemini API Error

### Possible Causes

- Incorrect model identifier.
- API quota exceeded.
- Invalid API credentials.
- Network or provider availability issue.
- Unsupported request configuration.

### Solution

- Verify the configured model name.
- Check the Gemini API configuration.
- Confirm that the API key has access to the selected model.
- Review the error message without exposing credentials.
- Check API usage and quota limits.

---

## Issue 3: Tavily Search Failure

### Possible Causes

- Missing Tavily API key.
- Invalid API credentials.
- Search API quota exceeded.
- Network connectivity problems.

### Solution

Verify the Tavily configuration and confirm that the search request can be completed successfully.

---

## Issue 4: Dependency Installation Failure

### Possible Causes

- Incompatible Python version.
- Package version conflicts.
- Network or package index problems.
- Missing system-level requirements.

### Solution

- Confirm the virtual environment is activated.
- Verify the Python version.
- Review the package installation error.
- Install dependencies using the project's `requirements.txt`.

---

## Issue 5: Streamlit Application Does Not Start

### Possible Causes

- Incorrect working directory.
- Missing dependencies.
- Import errors.
- Invalid configuration.
- Application startup errors.

### Solution

Run Streamlit from the backend directory:

```powershell
cd backend
python -m streamlit run app.py
```

Review the terminal traceback and resolve the first reported error.

---

## Issue 6: Empty or Incomplete Retrieval Results

### Possible Causes

- Research information is unavailable.
- Retrieval query is not sufficiently relevant.
- Vector index is empty or unavailable.
- Retrieval configuration is incorrect.

### Solution

- Verify that the research stage completes successfully.
- Inspect the retrieval implementation in `backend/rag/vector_store.py`.
- Confirm that the expected indexed information is available.
- Review retrieval output before passing it to downstream agents.

---

# 12. Recommended Development Workflow

```text
Clone Repository
      |
      v
Create Virtual Environment
      |
      v
Install Dependencies
      |
      v
Configure API Credentials
      |
      v
Run Streamlit Application
      |
      v
Provide Topic and Audience
      |
      v
Execute Multi-Agent Pipeline
      |
      v
Review Generated Content
      |
      v
Check Facts and Evaluation
```

---

# 13. Security Recommendations

Before running or publishing the project:

- Keep `.env` private.
- Never commit API keys.
- Exclude `.venv` from Git.
- Avoid including confidential research information.
- Review dependencies and generated outputs.
- Keep API credentials out of application logs.
- Review factual claims before publishing generated content.

---

# 14. Verification Checklist

Before running CONTENT.AI, verify the following:

- [ ] Python installed.
- [ ] Git installed.
- [ ] Repository cloned successfully.
- [ ] Virtual environment created.
- [ ] Virtual environment activated.
- [ ] Dependencies installed.
- [ ] `.env` configured.
- [ ] Gemini API credentials available.
- [ ] Tavily API credentials available.
- [ ] Streamlit application starts successfully.
- [ ] Research and generation workflow executes.
- [ ] Content variations are generated.
- [ ] Fact-checking and evaluation results are available.

---

# Summary

The local setup process for CONTENT.AI consists of installing Python dependencies, configuring the required API credentials, and launching the Streamlit application.

Once configured, the system coordinates five specialized agents through LangGraph to research topics, generate and refine content, verify factual claims, and evaluate the resulting content.

The application provides an integrated environment for reviewing research, content variations, verification reports, and evaluation results.
