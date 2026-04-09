import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from tools import (
    lookup_user,
    search_tickets,
    search_knowledge_base,
    get_all_tool_schemas,
    get_tool_map,
)


class TestLookupUser:
    def test_existing_user(self):
        result = lookup_user("U001")
        assert result["name"] == "Anna Müller"
        assert result["department"] == "Finance"

    def test_unknown_user_returns_error(self):
        result = lookup_user("U999")
        assert "error" in result

    def test_returns_open_tickets(self):
        result = lookup_user("U001")
        assert isinstance(result["open_tickets"], list)


class TestSearchTickets:
    def test_filter_by_user(self):
        results = search_tickets(user_id="U001")
        assert all(t["user_id"] == "U001" for t in results)

    def test_filter_by_status(self):
        results = search_tickets(status="open")
        assert all(t["status"] == "open" for t in results)

    def test_combined_filter(self):
        results = search_tickets(user_id="U001", status="open")
        assert all(t["user_id"] == "U001" and t["status"] == "open" for t in results)

    def test_no_results_returns_info(self):
        results = search_tickets(user_id="U999")
        assert results[0].get("info") is not None

    def test_no_filter_returns_all(self):
        results = search_tickets()
        assert len(results) >= 8


class TestSearchKnowledgeBase:
    def test_vpn_query_finds_vpn_article(self):
        results = search_knowledge_base("VPN connection problem")
        titles = [r["title"] for r in results]
        assert any("VPN" in t for t in titles)

    def test_password_query(self):
        results = search_knowledge_base("password reset")
        titles = [r["title"] for r in results]
        assert any("Password" in t for t in titles)

    def test_returns_max_3_results(self):
        results = search_knowledge_base("software installation VPN password email")
        assert len(results) <= 3

    def test_no_match_returns_info(self):
        results = search_knowledge_base("xyznonexistent")
        assert results[0].get("info") is not None


class TestSchemas:
    def test_returns_3_schemas(self):
        schemas = get_all_tool_schemas()
        assert len(schemas) == 3

    def test_schemas_have_anthropic_format(self):
        for schema in get_all_tool_schemas():
            assert "name" in schema
            assert "description" in schema
            assert "input_schema" in schema

    def test_tool_map_matches_schemas(self):
        tool_map = get_tool_map()
        schema_names = {s["name"] for s in get_all_tool_schemas()}
        assert set(tool_map.keys()) == schema_names
