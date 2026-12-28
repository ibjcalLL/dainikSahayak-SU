from dainik_sahayak_api.catalogue_search import suggest_catalogue_items

def test_suggestions_require_prefixes_for_all_tokens():
    records = [
        {"module_code":"mod_01","display_name":"Leave Application"},
        {"module_code":"mod_02","display_name":"Leave Reminder"},
        {"module_code":"mod_03","display_name":"Annual Leave Application"},
    ]
    assert [x["module_code"] for x in suggest_catalogue_items(
        records, "leave app", code_key="module_code", name_key="display_name"
    )] == ["mod_01", "mod_03"]

def test_suggestions_do_not_match_middle_of_words():
    records = [{"module_code":"mod_01","display_name":"Application for Leave"}]
    assert suggest_catalogue_items(records, "ave", code_key="module_code", name_key="display_name") == []

def test_suggestions_are_stable_and_prefix_ranked():
    records = [
        {"module_code":"mod_02","display_name":"Leave Application"},
        {"module_code":"mod_01","display_name":"Leave"},
    ]
    matches = suggest_catalogue_items(records, "leave", code_key="module_code", name_key="display_name")
    assert [x["module_code"] for x in matches] == ["mod_01","mod_02"]
