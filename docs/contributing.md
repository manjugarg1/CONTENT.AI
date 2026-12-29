# Contributing to CONTENT.AI

Thank you for your interest in contributing to CONTENT.AI – Multi-Agent AI-Based Content Generation and Verification Pipeline.

This guide outlines the development practices, contribution guidelines, and quality standards for improving the project.

Contributions that improve content generation, research quality, factual verification, agent coordination, documentation, and usability are welcome.

## 1. Contribution Areas

Contributions may focus on the following areas:

| Area | Examples |
|---|---|
| Agent Development | Improving existing agents or introducing new specialized agents |
| Research and Retrieval | Improving web research and semantic retrieval of relevant evidence |
| Content Generation | Enhancing content quality, platform suitability, and audience adaptation |
| Fact-Checking | Improving claim identification and evidence-based verification |
| Evaluation | Refining quality assessment criteria and evaluation feedback |
| Workflow Orchestration | Improving LangGraph workflow coordination and revision handling |
| User Interface | Enhancing Streamlit usability and result presentation |
| Documentation | Improving setup instructions, architecture documentation, and developer guides |
| Testing | Adding checks for agent behavior, workflow execution, and output consistency |

## 2. Project Structure

The project is organized into separate modules for agent processing, retrieval, workflow orchestration, and application interaction.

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
│   └── main.py
│
├── docs/
├── .gitignore
├── README.md
└── requirements.txt
```

The structure above represents the main project components. Additional files may be present as the implementation evolves.

## 3. Development Workflow

A recommended contribution workflow is:

```text
Understand the Existing Code
          ↓
Identify the Improvement
          ↓
Create a Feature Branch
          ↓
Implement the Change
          ↓
Test the Modified Components
          ↓
Review Workflow Behavior
          ↓
Update Documentation
          ↓
Submit Changes for Review
```

## 4. Getting Started

### 4.1 Clone the Repository

```bash
git clone <repository-url>
cd CONTENT.AI
```

Replace `<repository-url>` with the actual GitHub repository URL.

### 4.2 Set Up the Python Environment

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

### 4.3 Configure Environment Variables

Create a local `.env` file in the appropriate project directory and configure the required API credentials.

The project uses:

- Google Gemini API
- Tavily Search API

API keys must remain private and must not be committed to version control.

### 4.4 Run the Application

From the backend directory, run:

```bash
python -m streamlit run app.py
```

Ensure the required dependencies and environment variables are configured before starting the application.

## 5. Branch Naming Guidelines

For collaborative development, descriptive branch names are recommended.

| Type | Example |
|---|---|
| Feature | `feature/new-agent` |
| Bug Fix | `fix/fact-checking-output` |
| Documentation | `docs/update-architecture` |
| Refactoring | `refactor/workflow-state` |
| UI Improvement | `feature/streamlit-interface` |

## 6. Code Quality Guidelines

Contributions should prioritize:

- Readability and maintainability.
- Modular implementation.
- Clear separation of responsibilities.
- Consistent naming conventions.
- Reusable components.
- Meaningful error handling.
- Minimal unnecessary dependencies.

Avoid introducing complex abstractions when a simpler implementation is sufficient.

## 7. Agent Development Guidelines

New agents or modifications to existing agents should follow these principles.

### Single Responsibility

Each agent should perform a clearly defined task within the workflow.

### Clear Inputs and Outputs

Agent interfaces should be documented so that downstream components can use their results consistently.

### Prompt Clarity

Prompts should define the agent's role, task, constraints, and expected output.

### Context Preservation

Agents should preserve important research context and avoid unnecessarily changing the meaning of previously generated content.

### Evidence Awareness

Agents involved in factual verification should distinguish supported information from unsupported claims.

## 8. Workflow Modification Guidelines

Changes to the LangGraph workflow should:

- Preserve the intended processing order unless a change is justified.
- Maintain appropriate information exchange between agents.
- Keep shared state consistent.
- Avoid unnecessary agent dependencies.
- Preserve the controlled revision cycle.
- Ensure that final outputs remain accessible to the application.

Changes to workflow behavior should be documented clearly.

## 9. Retrieval and Research Guidelines

Changes to the research or retrieval components should aim to improve the relevance and usefulness of supporting evidence.

Contributors should:

- Maintain clear separation between retrieved evidence and generated statements.
- Avoid treating missing evidence as proof of a claim.
- Preserve useful source information where possible.
- Evaluate whether retrieval results are relevant to the requested topic.
- Consider the effect of retrieval changes on downstream agents.

## 10. Testing and Validation

Before submitting a contribution, developers should validate the modified components as appropriate.

Recommended checks include:

- Verify the modified agent's behavior.
- Confirm expected inputs and outputs.
- Test retrieval functionality when affected.
- Check agent-to-agent information exchange.
- Run the workflow to identify execution failures.
- Review the generated content and fact-checking results.
- Confirm that the Streamlit interface presents outputs correctly.

Testing should be proportionate to the change being introduced.

## 11. Documentation Guidelines

Documentation changes should:

- Use Markdown format.
- Describe the current implementation accurately.
- Follow the existing repository structure.
- Explain significant workflow or interface changes.
- Include diagrams where they improve understanding.
- Avoid documenting planned features as implemented functionality.

## 12. Pull Request Guidelines

When submitting a pull request, include a clear description of the changes.

### Recommended Pull Request Structure

```markdown
## Summary
Briefly describe the change.

## Changes Made
- Describe the main modifications.
- Identify affected agents or modules.
- Mention any workflow or UI changes.

## Testing
- Describe the checks performed.
- Mention any limitations or untested areas.

## Documentation
- Identify documentation updates, if applicable.
```

Pull requests should be focused, readable, and limited to related changes wherever possible.

## 13. Commit Message Guidelines

Use concise and descriptive commit messages.

Recommended format:

```text
type(scope): description
```

Examples:

```text
feat(agent): improve content generation

fix(fact-checker): refine claim verification

refactor(graph): simplify workflow coordination

docs(architecture): update system architecture

feat(ui): improve evaluation results display
```

## 14. Security Guidelines

Security and credential protection are important when contributing to AI-based applications.

Never commit:

- API keys or access tokens.
- Private environment configuration.
- Personal or confidential information.
- Sensitive research documents.
- Local credentials or secrets.

Keep API credentials in environment variables and ensure that sensitive files are excluded from version control.

## 15. Responsible AI Development

Contributions should aim to improve the usefulness and reliability of generated content.

Developers should:

- Avoid presenting unsupported claims as verified facts.
- Preserve source evidence when performing verification.
- Clearly communicate limitations in automated fact-checking.
- Review model outputs for unintended or misleading content.
- Consider the potential impact of generated content on its intended audience.

## 16. Future Contribution Opportunities

Potential areas for future development include:

| Area | Potential Improvement |
|---|---|
| Retrieval | Enhanced research retrieval and evidence relevance |
| Fact-Checking | More detailed claim-level verification |
| Evaluation | Improved quality assessment and scoring |
| Workflow | More flexible agent coordination |
| Human Review | User approval before publication |
| UI | Improved content comparison and report presentation |
| Testing | Automated checks for agents and workflow behavior |
| Deployment | Easier application setup and deployment |

These represent possible future improvements rather than a statement that they are already implemented.

## 17. Contributor Expectations

Contributors are encouraged to:

- Keep changes focused and maintainable.
- Respect the existing project architecture.
- Document significant implementation changes.
- Test modified functionality.
- Protect API credentials and private data.
- Communicate clearly and respectfully.

## Summary

The contribution guidelines aim to support the continued development of CONTENT.AI through modular agent design, reliable research and verification, maintainable workflow orchestration, responsible AI development, and clear documentation.

Contributions should strengthen the existing system while preserving its core objective of generating refined, research-supported, and quality-evaluated social media content.
