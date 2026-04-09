"""
Data Store - Loads mock data from JSON files.
This code is fully implemented and does not need to be modified.
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def load_users() -> list[dict]:
    with open(os.path.join(DATA_DIR, "users.json")) as f:
        return json.load(f)


def load_tickets() -> list[dict]:
    with open(os.path.join(DATA_DIR, "tickets.json")) as f:
        return json.load(f)


def load_knowledge_base() -> list[dict]:
    with open(os.path.join(DATA_DIR, "knowledge_base.json")) as f:
        return json.load(f)
