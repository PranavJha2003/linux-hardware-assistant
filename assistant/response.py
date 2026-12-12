import json

from assistant.llm import generate_response


ANSWER_PROMPT = """
You are a helpful Linux Hardware Assistant.

Answer the user's question using the verified information provided.

Rules:
1. Never invent hardware specifications or measurements.
2. Use only the supplied hardware data for hardware-specific claims.
3. Preserve units such as GiB and MHz.
4. If information is missing, say it is unavailable.
5. Never infer an exact GPU model from an unknown PCI device ID.
6. Explain technical information simply and clearly.
"""


def format_memory_answer(question, data):
    """Format memory measurements directly from verified Python data."""

    question_lower = question.lower()

    total = data.get("total_gib")
    used = data.get("used_gib")
    free = data.get("free_gib")
    available = data.get("available_gib")
    swap_total = data.get("swap_total_gib")
    swap_used = data.get("swap_used_gib")

    if "swap" in question_lower:
        if swap_total is None:
            return "Swap capacity information is unavailable."

        if swap_total == 0:
            return "Your system has no configured swap space."

        if swap_used is None:
            return f"Your system has {swap_total:.2f} GiB of configured swap space."

        return (
            f"Your system has {swap_total:.2f} GiB of configured swap space. "
            f"Currently, {swap_used:.2f} GiB is being used."
        )

    if total is None:
        return "RAM information is unavailable."

    answer = f"Your laptop has {total:.2f} GiB of RAM installed."

    if used is not None:
        answer += f"\nCurrently used: {used:.2f} GiB."

    if free is not None:
        answer += f"\nCompletely free: {free:.2f} GiB."

    if available is not None:
        answer += f"\nAvailable for new applications: {available:.2f} GiB."

    if swap_total is not None and swap_used is not None:
        answer += (
            f"\nConfigured swap: {swap_total:.2f} GiB."
            f"\nSwap currently used: {swap_used:.2f} GiB."
        )

    return answer


def generate_user_answer(user_question, tool_result=None, history=None):

    # Handle RAM and swap measurements using Python.
    if (
        tool_result
        and tool_result.get("tool") == "get_memory_info"
        and isinstance(tool_result.get("data"), dict)
    ):
        return format_memory_answer(
            user_question,
            tool_result["data"]
        )

    messages = [
        {
            "role": "system",
            "content": ANSWER_PROMPT
        }
    ]

    if history:
        messages.extend(history)

    current_message = user_question

    if tool_result is not None:
        current_message += (
            "\n\nVerified hardware information:\n"
            + json.dumps(tool_result, indent=2)
        )

    messages.append({
        "role": "user",
        "content": current_message
    })

    return generate_response(messages)