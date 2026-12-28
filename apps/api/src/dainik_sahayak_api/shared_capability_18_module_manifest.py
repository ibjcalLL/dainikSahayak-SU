import re

_MODULE_ID = re.compile(r"^mod_(0[1-9]|[1-9][0-9]{1,2})$")


def validate_module_manifest(manifest: dict, *, supported_api_versions: set[str]) -> dict:
    """Validate module metadata and compatibility; does not load code or grant permissions."""
    if not isinstance(manifest, dict):
        raise ValueError("Module manifest must be an object.")
    module_id, api_version = manifest.get("module_id"), manifest.get("api_version")
    capabilities = manifest.get("capability_dependencies", [])
    offline_mode = manifest.get("offline_mode")
    if not isinstance(module_id, str) or not _MODULE_ID.fullmatch(module_id):
        raise ValueError("Module ID is invalid.")
    if not isinstance(api_version, str) or api_version not in supported_api_versions:
        raise ValueError("Module API version is unsupported.")
    if not isinstance(capabilities, list) or any(not isinstance(x, int) or isinstance(x, bool) or not 1 <= x <= 38 for x in capabilities):
        raise ValueError("Capability dependencies must reference IDs 1 through 38.")
    if len(capabilities) != len(set(capabilities)):
        raise ValueError("Capability dependencies must be unique.")
    if offline_mode not in {"offline_first", "offline_capable", "online_only"}:
        raise ValueError("Offline mode is invalid.")
    return {"module_id": module_id, "api_version": api_version,
            "capability_dependencies": sorted(capabilities), "offline_mode": offline_mode,
            "compatible": True, "code_loaded": False, "permissions_granted": False}
