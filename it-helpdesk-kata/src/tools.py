"""
Tools - Functions that the AI agent can call.
This code is fully implemented and does not need to be modified.

Each tool has:
- A Python function that executes the actual logic
- A schema in Anthropic Tool Use format
"""

from data_store import load_users, load_tickets, load_knowledge_base


# ---------------------------------------------------------------------------
# Tool 1: lookup_user
# ---------------------------------------------------------------------------

def lookup_user(user_id: str) -> dict:
    """Looks up a user by their ID and returns their data."""
    users = load_users()
    for user in users:
        if user["user_id"] == user_id:
            return user
    return {"error": f"User '{user_id}' not found"}


LOOKUP_USER_SCHEMA = {
    "name": "lookup_user",
    "description": "Look up a user by their user ID. Returns user details including name, email, department, and list of open ticket IDs.",
    "input_schema": {
        "type": "object",
        "properties": {
            "user_id": {
                "type": "string",
                "description": "The user ID to look up (e.g. 'U001')"
            }
        },
        "required": ["user_id"]
    }
}


# ---------------------------------------------------------------------------
# Tool 2: search_tickets
# ---------------------------------------------------------------------------

def search_tickets(user_id: str | None = None, status: str | None = None) -> list[dict]:
    """Searches tickets, optionally filtered by user ID and/or status."""
    tickets = load_tickets()
    results = tickets

    if user_id:
        results = [t for t in results if t["user_id"] == user_id]
    if status:
        results = [t for t in results if t["status"] == status]

    if not results:
        return [{"info": "No tickets found matching the criteria"}]
    return results


SEARCH_TICKETS_SCHEMA = {
    "name": "search_tickets",
    "description": "Search support tickets. Can filter by user_id and/or status. Returns a list of matching tickets with details.",
    "input_schema": {
        "type": "object",
        "properties": {
            "user_id": {
                "type": "string",
                "description": "Filter by user ID (e.g. 'U001'). Optional."
            },
            "status": {
                "type": "string",
                "enum": ["open", "closed"],
                "description": "Filter by ticket status. Optional."
            }
        },
        "required": []
    }
}


# ---------------------------------------------------------------------------
# Tool 3: search_knowledge_base
# ---------------------------------------------------------------------------

def search_knowledge_base(query: str) -> list[dict]:
    """Searches the knowledge base for relevant articles (keyword match)."""
    articles = load_knowledge_base()
    query_lower = query.lower()
    query_words = query_lower.split()

    scored = []
    for article in articles:
        searchable = (
            article["title"].lower()
            + " "
            + " ".join(article["tags"])
            + " "
            + article["content"].lower()
        )
        score = sum(1 for word in query_words if word in searchable)
        if score > 0:
            scored.append((score, article))

    scored.sort(key=lambda x: x[0], reverse=True)
    results = [
        {
            "article_id": a["article_id"],
            "title": a["title"],
            "category": a["category"],
            "content": a["content"]
        }
        for _, a in scored[:3]
    ]

    if not results:
        return [{"info": "No relevant articles found"}]
    return results


SEARCH_KNOWLEDGE_BASE_SCHEMA = {
    "name": "search_knowledge_base",
    "description": "Search the IT knowledge base for relevant articles. Uses keyword matching to find the most relevant articles. Returns up to 3 results.",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search query describing the issue or topic (e.g. 'VPN connection drops')"
            }
        },
        "required": ["query"]
    }
}


# ---------------------------------------------------------------------------
# Helper: Retrieve all schemas and tool map
# ---------------------------------------------------------------------------

def get_all_tool_schemas() -> list[dict]:
    """Returns all tool schemas as a list (for the API)."""
    return [LOOKUP_USER_SCHEMA, SEARCH_TICKETS_SCHEMA, SEARCH_KNOWLEDGE_BASE_SCHEMA]


def get_tool_map() -> dict:
    """Returns a mapping of tool names to functions."""
    return {
        "lookup_user": lookup_user,
        "search_tickets": search_tickets,
        "search_knowledge_base": search_knowledge_base,
    }
