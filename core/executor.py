import json

from core.registry import TOOL_REGISTRY


def execute_tool(tool_name: str) -> dict:
    """
    Execute only registered hardware tools.
    Handle both tool-level errors and unexpected exceptions.
    """

    if not isinstance(tool_name, str) or tool_name not in TOOL_REGISTRY:
        return {
            "success": False,
            "error": f"Unauthorized tool: {tool_name}"
        }

    try:
        tool_function = TOOL_REGISTRY[tool_name]
        result = tool_function()

        # Detect errors returned by individual hardware tools.
        if isinstance(result, dict) and "error" in result:
            return {
                "success": False,
                "tool": tool_name,
                "error": result["error"]
            }

        return {
            "success": True,
            "tool": tool_name,
            "data": result
        }

    except Exception:
        return {
            "success": False,
            "tool": tool_name,
            "error": "Unexpected error during hardware inspection."
        }


if __name__ == "__main__":
    print(json.dumps(execute_tool("get_cpu_info"), indent=4))