import re

_PLUGIN_ID = re.compile(r"^[a-z][a-z0-9-]{2,63}$")
_ALLOWED_PERMISSIONS = {"read_profile", "read_catalogue", "create_draft", "send_notification"}


def validate_plugin_manifest(manifest: dict) -> dict:
    """Validate declarative plugin metadata; never imports or executes plugin code."""
    if not isinstance(manifest, dict):
        raise ValueError("Plugin manifest must be an object.")
    required = {"plugin_id", "version", "permissions", "enabled"}
    if set(manifest) - required:
        raise ValueError("Plugin manifest contains unsupported fields.")
    if not required.issubset(manifest):
        raise ValueError("Plugin manifest is missing required fields.")
    plugin_id, version, permissions = manifest["plugin_id"], manifest["version"], manifest["permissions"]
    if not isinstance(plugin_id, str) or not _PLUGIN_ID.fullmatch(plugin_id):
        raise ValueError("Plugin ID is invalid.")
    if not isinstance(version, str) or not re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version):
        raise ValueError("Plugin version must use semantic MAJOR.MINOR.PATCH.")
    if (not isinstance(permissions, list)
            or any(not isinstance(permission, str) for permission in permissions)
            or len(permissions) != len(set(permissions))):
        raise ValueError("Plugin permissions must be a unique list.")
    unknown = set(permissions) - _ALLOWED_PERMISSIONS
    if unknown:
        raise ValueError("Plugin requests unsupported permissions.")
    if not isinstance(manifest["enabled"], bool):
        raise ValueError("Plugin enabled flag must be boolean.")
    return {"plugin_id": plugin_id, "version": version, "permissions": sorted(permissions),
            "enabled": manifest["enabled"], "default_execution": "disabled",
            "code_loaded": False, "permissions_granted": False,
            "notice": "Manifest validation does not install, enable or authorize a plugin."}
