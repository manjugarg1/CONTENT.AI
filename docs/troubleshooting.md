# Troubleshooting Guide

This document provides troubleshooting guidance for **CONTENT.AI – Multi-Agent AI-Based Content Generation and Verification Pipeline**.

It helps developers identify and resolve common issues related to environment configuration, API connectivity, retrieval, agent execution, LangGraph orchestration, and Streamlit application behavior.

---

# 1. Troubleshooting Workflow

When an issue occurs, follow a systematic debugging process.

```text
Identify the Error
      |
      v
Check Environment and Dependencies
      |
      v
Verify API Configuration
      |
      v
Test Research and Retrieval
      |
      v
Inspect Individual Agents
      |
      v
Validate LangGraph Workflow
      |
      v
Test the Complete Application
```

Start by identifying the first error in the terminal traceback. Later errors may be consequences of the original failure.

---

# 2. Gemini API Errors

## Problem

The language model fails to generate a response.

Possible errors include:

- Authentication failures.
- Invalid model configuration.
- API quota or rate-limit errors.
- Request failures.
- Network connectivity errors.

## Possible Causes

| Cause | Description |
|---|---|
| Missing API Key | Gemini credentials are unavailable |
| Invalid API Key | Credentials are incorrect or inactive |
| Incorrect Model Name | Configured model is unavailable or unsupported |
| Quota Exceeded | API usage limit has been reached |
| Network Failure | API request cannot complete |

## Solution

Verify that the project's `.env` file contains:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Then check:

- The API key is valid.
- The environment variables are loaded correctly.
- The configured Gemini model is supported by the current integration.
- The API quota has not been exceeded.
- The request is being sent using the expected configuration.

Avoid displaying actual API key values during debugging.

---

# 3. Tavily Search API Errors

## Problem

The Research Agent fails to retrieve information from the web.

## Possible Causes

| Cause | Description |
|---|---|
| Missing API Key | Tavily credentials are unavailable |
| Invalid Credentials | Authentication fails |
| Search API Failure | The request cannot be completed |
| Rate Limit | Search usage exceeds allowed limits |
| Network Failure | External search service cannot be reached |

## Solution

Verify the environment variable:

```env
TAVILY_API_KEY=your_tavily_api_key
```

Check the Research Agent implementation and confirm that:

- The API key is loaded.
- Search requests are configured correctly.
- The response is handled correctly.
- Search errors are not silently converted into empty research results.

---

# 4. Environment Configuration Errors

## Problem

The application fails because required configuration values are unavailable.

## Possible Causes

- `.env` file is missing.
- Environment variable names do not match the code.
- The application is running from the wrong directory.
- Configuration is loaded incorrectly.
- Virtual environment is not activated.

## Solution

Verify that the project root contains the required `.env` file.

Check the configuration implementation in:

```text
backend/config.py
```

Confirm that the environment variables expected by the application match those configured locally.

For Windows, activate the virtual environment:

```powershell
.venv\Scripts\activate
```

If the environment is located inside the backend directory, use the appropriate relative path from the project root.

---

# 5. Dependency Installation Errors

## Problem

The application fails to start because Python packages are missing or incompatible.

## Possible Causes

| Cause | Description |
|---|---|
| Missing Package | Required dependency is not installed |
| Wrong Python Environment | Packages installed in another environment |
| Version Conflict | Dependencies are incompatible |
| Installation Failure | Package installation did not complete |

## Solution

From the backend directory, install dependencies using:

```bash
python -m pip install -r requirements.txt
```

Verify that the correct virtual environment is active.

Check the installed Python version:

```bash
python --version
```

If an import fails, identify the missing package and confirm that it is listed in the project's dependency configuration.

---

# 6. Streamlit Application Startup Errors

## Problem

The application does not launch or the Streamlit page fails to load.

## Possible Causes

- Incorrect working directory.
- Missing dependencies.
- Import errors.
- Invalid configuration.
- Application startup failure.

## Solution

Run the application from the backend directory:

```powershell
cd backend
python -m streamlit run app.py
```

Review the terminal output for the first traceback.

Confirm that:

- `app.py` exists.
- Required modules can be imported.
- The environment is configured.
- Streamlit is installed in the active environment.

---

# 7. Agent Import Errors

## Problem

An agent fails to execute because a function or module cannot be imported.

Example:

```text
ModuleNotFoundError
```

or

```text
ImportError
```

## Possible Causes

- Incorrect module path.
- Missing Python package.
- Incorrect import statement.
- Inconsistent execution directory.
- Renamed function or module.

## Solution

Verify the expected project structure:

```text
backend/
    agents/
        search_agent.py
        writer_agent.py
        editor_agent.py
        fact_checker_agent.py
        evaluation_agent.py
    rag/
        vector_store.py
    graph.py
    app.py
    config.py
    main.py
```

Check import statements against the actual files and function names.

Run the application from the intended backend directory to avoid inconsistent module resolution.

---

# 8. Gemini Response Parsing Errors

## Problem

An agent fails while processing the language model response.

Example:

```text
TypeError
```

or

```text
AttributeError
```

## Possible Cause

The model response may not always contain plain text in the format expected by the application.

Depending on the response structure, `response.content` may contain a list of content blocks rather than a simple string.

## Solution

Inspect the response structure before processing it.

Verify that the response-handling logic:

- Supports the response format returned by the configured model integration.
- Extracts text correctly.
- Handles empty or unexpected responses.
- Does not assume that every response is a plain string.

If a helper such as `response_to_text` is used, confirm that:

- The helper is defined.
- The helper is imported into the relevant agent module.
- The helper handles the actual response structure.
- The helper is used consistently across agents.

Example error:

```text
NameError: name 'response_to_text' is not defined
```

This indicates that the function is unavailable in the current scope. Check the helper definition and import rather than changing the model configuration immediately.

---

# 9. Research Agent Failures

## Problem

The Research Agent fails to generate a useful research brief.

## Possible Causes

- Tavily search fails.
- Search results are empty.
- Topic is unclear.
- Response processing fails.
- Research context is incomplete.

## Solution

Verify that:

- The topic is provided correctly.
- Tavily search completes successfully.
- Search results are processed correctly.
- The agent receives the expected research input.
- The research brief contains useful information and source references.

If search results are limited, inspect the research output before debugging downstream agents.

---

# 10. FAISS and Retrieval Errors

## Problem

The retrieval component fails to return relevant information or encounters a vector-store error.

## Possible Causes

| Cause | Description |
|---|---|
| Empty Index | No searchable vectors are available |
| Embedding Failure | Text could not be converted into vectors |
| Model Mismatch | Query and indexed data use incompatible embedding configurations |
| Invalid Input | Retrieval receives unexpected text or data |
| Index Loading Error | Vector-store initialization fails |

## Solution

Inspect:

```text
backend/rag/vector_store.py
```

Verify that:

- The embedding model loads correctly.
- Research information is processed as expected.
- Vector representations are generated successfully.
- The FAISS index is initialized correctly.
- The retrieval query is valid.
- The retrieval result is passed to the expected component.

Do not assume that a particular vector-store path exists. Verify the path and storage behavior in the actual implementation.

---

# 11. Writer Agent Output Problems

## Problem

The Writer Agent produces incomplete, repetitive, generic, or incorrectly formatted content.

## Possible Causes

- Research context is insufficient.
- Prompt instructions are unclear.
- Model response format is unexpected.
- Audience or platform information is missing.
- Output processing fails.

## Solution

Verify that the Writer Agent receives:

- The research information.
- The target platform.
- The intended audience.
- The expected generation instructions.

Confirm that the output contains exactly three variations:

1. Informative / Professional
2. Engaging / Conversational
3. Creative / Attention-Grabbing

Review the prompt and output-processing logic before making changes to the entire workflow.

---

# 12. Editor Agent Problems

## Problem

The Editor Agent fails to improve content or changes its factual meaning.

## Possible Causes

- Input content is incomplete.
- Prompt instructions are ambiguous.
- Output parsing fails.
- The editing instructions do not sufficiently preserve factual claims.

## Solution

Verify that the Editor Agent receives the generated content in the expected format.

Review the output for:

- Grammar and clarity improvements.
- Reduced repetition.
- Better readability and hooks.
- Preserved topic meaning.
- Preserved factual claims.

If editing introduces unsupported facts, review the prompt and the editing process.

---

# 13. Fact-Checking Agent Errors

## Problem

The Fact-Checking Agent returns an incomplete or unexpected verification report.

## Possible Causes

- Research information is unavailable.
- Generated content is malformed.
- Source evidence is incomplete.
- Model response processing fails.
- Verification instructions are unclear.

## Solution

Verify that the Fact-Checking Agent receives:

- The research brief.
- The edited content.
- The intended platform information, if required by the implementation.

Review the expected verification categories:

```text
VERIFIED
PARTIALLY VERIFIED
UNSUPPORTED
CONTRADICTED
```

Ensure that the report contains claim assessments, explanations, and source references where available.

Remember that verification is limited to the research brief and available source evidence. Missing evidence should not automatically be interpreted as proof that a claim is false.

---

# 14. Evaluation Agent Errors

## Problem

The Evaluation Agent produces incomplete assessments or an unexpected recommendation.

## Possible Causes

- Missing content input.
- Missing fact-checking report.
- Unexpected model response structure.
- Evaluation instructions are unclear.
- Output parsing errors.

## Solution

Verify that the Evaluation Agent receives the expected topic, platform, audience, edited content, and fact-checking report.

Review whether the assessment addresses:

- Relevance.
- Clarity.
- Readability.
- Engagement.
- Platform suitability.
- Grammar and presentation.
- Factual reliability.

Confirm that the recommendation is interpreted correctly by the workflow.

---

# 15. LangGraph Workflow Errors

## Problem

The workflow stops before all agents complete execution.

## Possible Causes

| Cause | Description |
|---|---|
| Incorrect Node Configuration | Agent function is not registered correctly |
| Invalid Transition | Workflow routing is incorrect |
| Missing State Data | Required information is unavailable |
| Agent Failure | A node raises an exception |
| Revision Routing Error | Evaluation feedback is not handled correctly |

## Solution

Inspect:

```text
backend/graph.py
```

Verify that the workflow follows the intended sequence:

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
Final Output
```

If evaluation indicates that improvement is required, confirm that the conditional revision path executes as intended.

The revision cycle should be bounded to one additional improvement round.

Do not assume a specific state field or transition name without checking the implementation.

---

# 16. Incomplete or Missing Final Results

## Problem

The workflow executes but the final output is incomplete or missing.

## Possible Causes

- An agent output was not passed to the next stage.
- Final result handling is incorrect.
- An exception interrupted execution.
- The application expects a different output structure.
- A revision path did not return the final result.

## Solution

Inspect the workflow and output handling in:

```text
backend/graph.py
backend/app.py
```

Verify that the final content, research information, fact-checking report, and evaluation report are available where expected.

Check that the application displays the actual final workflow result rather than an intermediate agent output.

---

# 17. Poor Content Quality

## Problem

Generated content feels generic, repetitive, inaccurate, or unsuitable for the target audience.

## Possible Causes

| Cause | Description |
|---|---|
| Weak Research | Insufficient supporting information |
| Poor Prompt Design | Instructions do not clearly define the expected output |
| Missing Audience Context | Content is not adapted to the intended readers |
| Weak Editing | Repetition or readability problems remain |
| Unsupported Claims | Content introduces information beyond available evidence |

## Solution

Improve the relevant stage rather than modifying every agent at once.

- Review research quality.
- Refine the Writer Agent instructions.
- Verify platform and audience information.
- Improve editing instructions.
- Review factual claims against available evidence.
- Use evaluation feedback to guide the revision cycle.

---

# 18. Revision Cycle Issues

## Problem

The workflow performs an unnecessary revision or fails to revise content when needed.

## Possible Causes

- Evaluation recommendation is interpreted incorrectly.
- Conditional routing is incorrect.
- Revision feedback is not passed to the Writer Agent.
- Revision count is not handled correctly.

## Solution

Inspect the conditional routing and revision logic in:

```text
backend/graph.py
```

Verify that:

- The evaluator's recommendation is interpreted correctly.
- Revision feedback is available to the Writer Agent.
- The revised content passes through editing, fact-checking, and evaluation again.
- The system performs no more than one additional revision cycle.

---

# 19. API Quota and Cost Issues

## Problem

API requests fail because usage limits have been reached or unexpected costs occur.

## Possible Causes

- Excessive research requests.
- Large prompts.
- Repeated model calls.
- Unnecessary revision execution.
- Provider quota restrictions.

## Solution

- Review Gemini API usage and limits.
- Review Tavily Search API usage.
- Avoid unnecessary repeated workflow execution.
- Keep prompts focused.
- Limit revision cycles.
- Handle quota errors clearly.

Do not assume that API quota failures are caused by the Python application alone; check the provider's usage and error information.

---

# 20. Logging and Debugging

## Recommended Debugging Areas

| Area | Purpose |
|---|---|
| Environment Configuration | Identify missing settings |
| API Requests | Diagnose provider failures |
| Research Output | Validate available information |
| Retrieval Results | Check relevance and availability |
| Agent Outputs | Identify individual agent failures |
| Workflow Execution | Verify stage transitions |
| Final Results | Validate application output |

## Safe Logging Practices

Useful log messages may include:

```text
Workflow started
Research completed
Writer Agent completed
Editor Agent completed
Fact-checking completed
Evaluation completed
Workflow finished
```

Avoid logging:

- API keys.
- Confidential user information.
- Sensitive research content.
- Private system instructions.
- Unnecessary complete prompts or responses.

---

# 21. Recommended Diagnostic Order

When debugging a failed execution, follow this sequence:

1. Verify Python environment and dependencies.
2. Check `.env` configuration.
3. Confirm Gemini API connectivity.
4. Confirm Tavily Search API connectivity.
5. Test the Research Agent.
6. Inspect retrieval and vector-store behavior.
7. Test the Writer Agent.
8. Test the Editor Agent.
9. Test the Fact-Checking Agent.
10. Test the Evaluation Agent.
11. Inspect LangGraph orchestration.
12. Run the complete Streamlit application.

Testing individual components before the full workflow helps isolate the source of an error.

---

# 22. Future Troubleshooting Enhancements

Potential future improvements include:

| Enhancement | Benefit |
|---|---|
| Structured Logging | Easier error diagnosis |
| Automatic Retries | Improved handling of transient API failures |
| Agent-Level Tests | Faster identification of agent errors |
| Workflow Tracing | Better visibility into execution stages |
| Retrieval Benchmarks | Improved retrieval quality analysis |
| Automated Regression Tests | Detect unexpected behavior changes |
| Monitoring Dashboard | Improve visibility into application performance |

These are future development recommendations and are not claimed to be currently implemented.

---

# Summary

Troubleshooting CONTENT.AI requires examining environment configuration, API connectivity, research processing, retrieval behavior, agent execution, and LangGraph orchestration.

A systematic debugging approach helps identify failures at the correct stage rather than making unrelated changes across the application.

The project integrates five specialized agents, semantic retrieval, external APIs, and a Streamlit interface. Understanding the role of each component makes it easier to maintain the workflow and improve its reliability.
