import unicodedata


def _normalise(value: str, *, limit: int) -> str:
    if not isinstance(value, str):
        raise ValueError("Search fields must be text.")
    value = unicodedata.normalize("NFKC", value).strip()
    if not value or len(value) > limit or any(unicodedata.category(c) in {"Cc", "Cs"} for c in value):
        raise ValueError("Search text is blank, oversized or contains control characters.")
    return " ".join(value.casefold().split())


def search_public_services(query: str, entries: list[dict], *, category: str | None = None,
                           limit: int = 20) -> dict:
    """Search a caller-supplied public catalogue allowlist; never returns private metadata."""
    needle = _normalise(query, limit=120)
    if not isinstance(entries, list) or len(entries) > 5000:
        raise ValueError("Catalogue entries must be a bounded list.")
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 100:
        raise ValueError("Result limit must be between 1 and 100.")
    category_key = _normalise(category, limit=80) if category is not None else None
    tokens = needle.split()
    matches = []
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        if entry.get("visibility") != "public" or entry.get("enabled") is not True:
            continue
        name = entry.get("name")
        description = entry.get("description", "")
        item_category = entry.get("category", "")
        if not all(isinstance(v, str) for v in (name, description, item_category)):
            continue
        try:
            name_key = _normalise(name, limit=160)
            desc_key = _normalise(description, limit=500)
            cat_key = _normalise(item_category, limit=80)
        except ValueError:
            continue
        if category_key and cat_key != category_key:
            continue
        haystack = f"{name_key} {desc_key} {cat_key}"
        if not all(token in haystack for token in tokens):
            continue
        # Explicit response allowlist prevents internal IDs, owner data and secrets leaking.
        matches.append({"name": name.strip(), "description": description.strip(),
                        "category": item_category.strip()})
    matches.sort(key=lambda item: (item["name"].casefold(), item["category"].casefold()))
    return {"query": query.strip(), "results": matches[:limit], "result_count": min(len(matches), limit),
            "catalogue_match_only": True, "eligibility_or_availability_verified": False}
