"""Compare model responses at different temperature settings."""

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
    prompt = "Suggest one creative project idea for an AI student."

    for temperature in (0.0, 0.7, 1.0):
        print(f"\n--- Temperature: {temperature} ---")
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_completion_tokens=180,
            )
            print(response.choices[0].message.content)
        except Exception as exc:
            print(f"API request failed: {exc}")


if __name__ == "__main__":
    main()
