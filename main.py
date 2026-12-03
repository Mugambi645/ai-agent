import os

from dotenv import load_dotenv
from openai import OpenAI


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise RuntimeError(
            "OPENROUTER_API_KEY environment variable not found. "
            "Create a .env file in your project directory with:\n"
            "OPENROUTER_API_KEY='your_api_key_here'"
        )

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    if response.usage is None:
        raise RuntimeError(
            "The API response did not include usage information. "
            "This likely indicates the request failed or the model did not "
            "return a valid response. Please retry."
        )

    print(f"User prompt: {prompt}")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print("Response:")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()