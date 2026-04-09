"""IT Helpdesk AI Agent."""

import os
import json
from dotenv import load_dotenv

load_dotenv()


def run_agent(user_message: str) -> str:
    """
    Args:
        user_message: The user's question to the helpdesk agent.

    Returns:
        The final text response from the agent.
    """
    pass


if __name__ == "__main__":
    test_questions = [
        # Simple: One tool call is enough
        "Can you show me the info for user U001?",

        # Medium: Tool call + contextual answer
        "What open tickets does Anna Mueller have?",

        # Complex: Multiple tools needed
        "User U003 has a VPN problem. What does the knowledge base say about it, "
        "and what tickets does she already have open?",
    ]

    for question in test_questions:
        print(f"\n{'=' * 60}")
        print(f"QUESTION: {question}")
        print(f"{'=' * 60}")
        answer = run_agent(question)
        print(f"\nANSWER: {answer}")
