import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from data_store import load_users, load_tickets, load_knowledge_base


class TestLoadUsers:
    def test_returns_list(self):
        users = load_users()
        assert isinstance(users, list)

    def test_has_expected_count(self):
        users = load_users()
        assert len(users) == 5

    def test_user_has_required_fields(self):
        user = load_users()[0]
        for field in ("user_id", "name", "email", "department", "open_tickets"):
            assert field in user, f"Missing field: {field}"

    def test_user_ids_are_unique(self):
        users = load_users()
        ids = [u["user_id"] for u in users]
        assert len(ids) == len(set(ids))


class TestLoadTickets:
    def test_returns_list(self):
        tickets = load_tickets()
        assert isinstance(tickets, list)

    def test_has_tickets(self):
        tickets = load_tickets()
        assert len(tickets) >= 8

    def test_ticket_has_required_fields(self):
        ticket = load_tickets()[0]
        for field in ("ticket_id", "user_id", "title", "status", "priority"):
            assert field in ticket, f"Missing field: {field}"

    def test_statuses_are_valid(self):
        tickets = load_tickets()
        valid = {"open", "closed"}
        for t in tickets:
            assert t["status"] in valid, f"Invalid status: {t['status']}"


class TestLoadKnowledgeBase:
    def test_returns_list(self):
        articles = load_knowledge_base()
        assert isinstance(articles, list)

    def test_articles_have_content(self):
        articles = load_knowledge_base()
        for a in articles:
            assert len(a["content"]) > 50, f"Article {a['article_id']} has too little content"

    def test_articles_have_tags(self):
        articles = load_knowledge_base()
        for a in articles:
            assert len(a["tags"]) >= 1, f"Article {a['article_id']} has no tags"
