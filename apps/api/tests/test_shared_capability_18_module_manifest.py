import pytest

from dainik_sahayak_api.shared_capability_18_module_manifest import validate_module_manifest


def test_module_manifest_validates_supported_contract_and_dependencies():
    result = validate_module_manifest({"module_id": "mod_42", "api_version": "v1",
                                       "capability_dependencies": [2, 3, 17], "offline_mode": "offline_capable"},
                                      supported_api_versions={"v1"})
    assert result["compatible"] is True
    assert result["capability_dependencies"] == [2, 3, 17]
    assert result["permissions_granted"] is False


@pytest.mark.parametrize("manifest", [
    {"module_id": "module42", "api_version": "v1", "offline_mode": "online_only"},
    {"module_id": "mod_42", "api_version": "v9", "offline_mode": "online_only"},
    {"module_id": "mod_42", "api_version": "v1", "capability_dependencies": [39], "offline_mode": "online_only"},
    {"module_id": "mod_42", "api_version": "v1", "capability_dependencies": [2, 2], "offline_mode": "online_only"},
    {"module_id": "mod_42", "api_version": "v1", "offline_mode": "unknown"},
])
def test_module_manifest_rejects_incompatible_metadata(manifest):
    with pytest.raises(ValueError):
        validate_module_manifest(manifest, supported_api_versions={"v1"})
