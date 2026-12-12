from core.executor import execute_tool
from core.permissions import validate_tool_request


def test_allowed_tool():

    result = execute_tool("get_cpu_info")

    assert result["success"] is True
    assert result["tool"] == "get_cpu_info"
    assert "model" in result["data"]


def test_unauthorized_tool():

    result = execute_tool("delete_system_files")

    assert result["success"] is False
    assert "error" in result


def test_permission_validation():

    result = validate_tool_request("get_memory_info")

    assert result["allowed"] is True


def test_reject_invalid_tool():

    result = validate_tool_request("execute_arbitrary_command")

    assert result["allowed"] is False


def test_reject_non_string_tool():

    result = validate_tool_request(123)

    assert result["allowed"] is False
    
def test_tool_returning_error(monkeypatch):
    from core.registry import TOOL_REGISTRY

    monkeypatch.setitem(
        TOOL_REGISTRY,
        "get_cpu_info",
        lambda: {"error": "CPU information unavailable."}
    )

    result = execute_tool("get_cpu_info")

    assert result["success"] is False
    assert result["error"] == "CPU information unavailable."


def test_tool_unexpected_exception(monkeypatch):
    from core.registry import TOOL_REGISTRY

    def failing_tool():
        raise RuntimeError("Unexpected failure")

    monkeypatch.setitem(
        TOOL_REGISTRY,
        "get_cpu_info",
        failing_tool
    )

    result = execute_tool("get_cpu_info")

    assert result["success"] is False
    assert result["error"] == "Unexpected error during hardware inspection."


def test_invalid_tool_type():
    result = execute_tool(123)

    assert result["success"] is False