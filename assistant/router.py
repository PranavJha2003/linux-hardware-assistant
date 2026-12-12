import json

from assistant.llm import generate_response
from assistant.prompts import SYSTEM_PROMPT
from core.permissions import validate_tool_request
from core.executor import execute_tool


def select_tool(user_question, history=None):
    """
    Ask the LLM which predefined hardware tool is required.
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    if history:
        messages.extend(history[-6:])

    messages.append({
        "role": "user",
        "content": user_question
    })

    response = generate_response(messages)

    try:
        result = json.loads(response)

    except (json.JSONDecodeError, TypeError):
        return {
            "success": False,
            "error": "LLM returned invalid JSON."
        }

    if not isinstance(result, dict):
        return {
            "success": False,
            "error": "LLM response must be a JSON object."
        }

    tool_name = result.get("tool")

    if tool_name is not None and not isinstance(tool_name, str):
        return {
            "success": False,
            "error": "Invalid tool name returned by LLM."
        }

    tool_name = result.get("tool")

    if tool_name is None:
        return {
            "success": True,
            "tool": None,
            "reason": result.get("reason", "No hardware tool required.")
        }

    permission = validate_tool_request(tool_name)

    if not permission["allowed"]:
        return {
            "success": False,
            "error": "LLM requested an unauthorized tool."
        }

    return execute_tool(tool_name)


def process_question(user_question, history=None):
    """
    Process a user's question and retrieve hardware information.
    """

    if not isinstance(user_question, str) or not user_question.strip():
        return {
            "success": False,
            "error": "Please enter a valid question."
        }

    return select_tool(user_question, history)

if __name__ == "__main__":
    question = input("Ask a hardware question: ")

    result = process_question(question)

    print(json.dumps(result, indent=4))
