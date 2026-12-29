import pytest

from dainik_sahayak_api.catalogue_search import normalize_search_text, rank_catalogue_items


def test_normalization_is_unicode_canonical_casefolded_and_whitespace_aware():
    assert normalize_search_text("  CAFÉ   Service ") == "café service"
    assert normalize_search_text("Cafe\u0301 Service") == "café service"
    assert normalize_search_text("বাংলা   সহায়তা") == "বাংলা সহায়তা"


def test_search_requires_all_query_tokens_but_allows_noncontiguous_phrase():
    records = [
        {"module_code": "mod_01", "display_name": "Leave Application"},
        {"module_code": "mod_02", "display_name": "Leave Request"},
        {"module_code": "mod_03", "display_name": "Application Tracking"},
    ]
    matches = rank_catalogue_items(records, "leave application", code_key="module_code", name_key="display_name")
    assert [item["module_code"] for item in matches] == ["mod_01"]


def test_search_ranks_exact_and_prefix_matches_before_substrings():
    records = [
        {"module_code": "mod_02", "display_name": "Personal Loan EMI Calculator"},
        {"module_code": "mod_03", "display_name": "Loan EMI"},
        {"module_code": "loan", "display_name": "Loan Service"},
    ]
    matches = rank_catalogue_items(records, "loan", code_key="module_code", name_key="display_name")
    assert [item["module_code"] for item in matches] == ["loan", "mod_03", "mod_02"]


def test_search_is_deterministic_for_equal_scores():
    records = [
        {"module_code": "mod_02", "display_name": "Leave Request"},
        {"module_code": "mod_01", "display_name": "Leave Application"},
    ]
    matches = rank_catalogue_items(records, "leave", code_key="module_code", name_key="display_name")
    assert [item["module_code"] for item in matches] == ["mod_01", "mod_02"]


@pytest.mark.parametrize("query", ["", "   "])
def test_empty_queries_return_no_results(query):
    assert rank_catalogue_items([{"code": "x", "name": "Example"}], query, code_key="code", name_key="name") == []

 
def test_search_preserves_indic_joiners_while_normalizing_canonical_unicode():
    records = [
        {"module_code": "mod_81", "display_name": "বাংলা\u200d সহায়তা"},
        {"module_code": "mod_82", "display_name": "हिंदी\u200c सहायता"},
    ]
    assert normalize_search_text("বাংলা\u200d   সহায়তা") == "বাংলা\u200d সহায়তা"
    assert [item["module_code"] for item in rank_catalogue_items(
        records, "বাংলা\u200d সহায়তা", code_key="module_code", name_key="display_name"
    )] == ["mod_81"]
    assert [item["module_code"] for item in rank_catalogue_items(
        records, "हिंदी\u200c सहायता", code_key="module_code", name_key="display_name"
    )] == ["mod_82"]
