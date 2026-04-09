# Coding Dojo: IT Helpdesk AI Agent

## Task

Build an AI agent that can answer IT support questions by using **Tools** (Function Calling).

The agent should:
- Accept questions from employees
- Automatically call the right tools to find information
- Formulate a helpful response

## Available Tools

You have 3 tools at your disposal (already implemented in `src/tools.py`):

| Tool | Purpose | Example |
|------|---------|---------|
| `lookup_user` | Look up user data by ID | "Show me the info for user U001" |
| `search_tickets` | Search and filter support tickets | "What open tickets does U003 have?" |
| `search_knowledge_base` | Search the knowledge base for solutions | "VPN won't connect" |

The tool schemas (in Anthropic Tool Use format) are also ready to use.

## Your Task

Implement the `run_agent()` function in `src/agent.py`.

**Goal:** Given a user question, the agent should autonomously decide which tools to call, execute them, and return a helpful answer based on the results.

**Constraints:**
- Use AWS Bedrock as the LLM provider (credentials in `.env`)
- Model: `eu.anthropic.claude-haiku-4-5-20251001-v1:0`

## Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set AWS credentials
cp .env.example .env
# Enter your AWS credentials in .env

# Run the agent
cd src
python agent.py
```
