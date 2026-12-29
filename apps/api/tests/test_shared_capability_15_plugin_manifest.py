import pytest

from dainik_sahayak_api.shared_capability_15_plugin_manifest import validate_plugin_manifest


def test_plugin_manifest_is_declarative_and_never_grants_permissions():
    result = validate_plugin_manifest({"plugin_id": "calendar-sync", "version": "1.2.0",
                                       "permissions": ["read_catalogue"], "enabled": False})
    assert result["default_execution"] == "disabled"
    assert result["code_loaded"] is False
    assert result["permissions_granted"] is False


@pytest.mark.parametrize("manifest", [
    {"plugin_id": "Bad ID", "version": "1.0.0", "permissions": [], "enabled": False},
    {"plugin_id": "calendar-sync", "version": "1", "permissions": [], "enabled": False},
    {"plugin_id": "calendar-sync", "version": "1.0.0", "permissions": ["admin"], "enabled": False},
    {"plugin_id": "calendar-sync", "version": "1.0.0", "permissions": ["read_catalogue", "read_catalogue"], "enabled": False},
    {"plugin_id": "calendar-sync", "version": "1.0.0", "permissions": [], "enabled": "yes"},
])
def test_plugin_manifest_rejects_invalid_or_excess_privileges(manifest):
    with pytest.raises(ValueError):
        validate_plugin_manifest(manifest)


def test_plugin_manifest_rejects_unhashable_permissions_and_unknown_fields():
    with pytest.raises(ValueError, match="unique list"):
        validate_plugin_manifest({"plugin_id": "calendar-sync", "version": "1.0.0", "permissions": [["read_catalogue"]], "enabled": False})
    with pytest.raises(ValueError, match="unsupported fields"):
        validate_plugin_manifest({"plugin_id": "calendar-sync", "version": "1.0.0", "permissions": [], "enabled": False, "entrypoint": "evil.py"})
