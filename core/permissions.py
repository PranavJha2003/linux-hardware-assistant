def validate_tool_request(tool_name: str) -> dict:
    """
    Validates a requested hardware tool.
    """

    from core.registry import is_tool_allowed

    if not isinstance(tool_name, str):

        return {
            "allowed": False,
            "reason": "Tool name must be a string."
        }

    if not is_tool_allowed(tool_name):

        return {
            "allowed": False,
            "reason": "Tool is not registered or authorized."
        }

    return {
        "allowed": True,
        "reason": "Tool is authorized."
    }