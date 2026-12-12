import assistant.router as router


def test_valid_tool_selection(monkeypatch):
    monkeypatch.setattr(
        router,
        "generate_response",
        lambda messages: '{"tool": "get_cpu_info", "reason": "CPU query"}'
    )

    monkeypatch.setattr(
        router,
        "execute_tool",
        lambda tool: {
            "success": True,
            "tool": tool,
            "data": {"model": "Test CPU"}
        }
    )

    result = router.select_tool("Which CPU do I have?")

    assert result["success"] is True
    assert result["tool"] == "get_cpu_info"


def test_unauthorized_tool(monkeypatch):
    monkeypatch.setattr(
        router,
        "generate_response",
        lambda messages: '{"tool": "delete_files"}'
    )

    result = router.select_tool("Delete files")

    assert result["success"] is False


def test_invalid_json(monkeypatch):
    monkeypatch.setattr(
        router,
        "generate_response",
        lambda messages: "This is not JSON"
    )

    result = router.select_tool("Tell me about my CPU")

    assert result["success"] is False


def test_json_array_rejected(monkeypatch):
    monkeypatch.setattr(
        router,
        "generate_response",
        lambda messages: '["get_cpu_info"]'
    )

    result = router.select_tool("Tell me about my CPU")

    assert result["success"] is False


def test_non_string_tool_rejected(monkeypatch):
    monkeypatch.setattr(
        router,
        "generate_response",
        lambda messages: '{"tool": 123}'
    )

    result = router.select_tool("Tell me about my CPU")

    assert result["success"] is False
