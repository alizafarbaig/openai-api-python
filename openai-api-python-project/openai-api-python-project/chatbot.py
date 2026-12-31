"""Interactive command-line chatbot powered by the OpenAI API."""

import os
from dotenv import load_dotenv
from openai import OpenAI


def main() -> None:
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    if not api_key:
        raise SystemExit(
            "OPENAI_API_KEY was not found. Create a .env file using .env.example."
        )

    client = OpenAI(api_key=api_key)

    print("Welcome to the OpenAI Python Chatbot!")
    print("Type 'exit' to stop.\n")

    messages = [
        {
            "role": "system",
            "content": "You are a friendly, helpful assistant. Explain things clearly.",
        }
    ]

    while True:
        user_text = input("You: ").strip()

        if user_text.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if not user_text:
            continue

        messages.append({"role": "user", "content": user_text})

        try:
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.7,
                max_completion_tokens=300,
            )
            answer = response.choices[0].message.content or ""
            print(f"\nAI: {answer}\n")
            messages.append({"role": "assistant", "content": answer})

        except Exception as exc:
            # Do not print secrets or environment variables.
            print(f"\nAPI request failed: {exc}\n")
            messages.pop()  # Remove the unanswered user message.


if __name__ == "__main__":
    main()
