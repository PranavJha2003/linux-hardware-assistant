from assistant.router import process_question
from assistant.response import generate_user_answer


def main():
    print("\n========================================")
    print("       LINUX HARDWARE AI ASSISTANT")
    print("========================================")
    print("Ask questions about your computer.")
    print("Type 'exit' to quit.\n")

    conversation_history = []

    while True:
        try:
            question = input("You: ").strip()

            if question.lower() in ["exit", "quit"]:
                print("\nAssistant: Goodbye!")
                break

            if not question:
                continue

            # Step 1: Identify and execute the required hardware tool.
            tool_result = process_question(
                question,
                history=conversation_history
            )

            # Step 2: Handle hardware tool failures.
            if not tool_result.get("success"):
                print("\nAssistant: I could not retrieve the requested information.")
                print("Reason:", tool_result.get("error", "Unknown error."))
                continue

            # Step 3: Generate a human-friendly response.
            hardware_data = (
                tool_result
                if tool_result.get("tool") is not None
                else None
            )

            answer = generate_user_answer(
                user_question=question,
                tool_result=hardware_data,
                history=conversation_history
            )

            print(f"\nAssistant: {answer}\n")

        except KeyboardInterrupt:
            print("\n\nAssistant: Goodbye!")
            break


if __name__ == "__main__":
    main()
