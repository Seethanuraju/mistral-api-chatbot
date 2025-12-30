import os
from mistralai import Mistral

# API key kept directly (as you requested)
os.environ["MISTRAL_API_KEY"] = "YOUR_API_KEY"

def get_mistral_response(prompt):
    """
    Sends a prompt to Mistral API and returns a clean response.
    """
    try:
        client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))
        model = "mistral-small-latest"

        system_prompt = (
            "You are a helpful assistant.\n"
            "Guidelines:\n"
            "- Keep answers clear and simple\n"
            "- Avoid markdown symbols like ###, **, ---\n"
            "- Use short paragraphs or numbered points\n"
            "- Do not repeat the question\n"
            "- Avoid unnecessary explanations\n"
        )

        response = client.chat.complete(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=0.6,
            max_tokens=250
        )

        if response.choices and len(response.choices) > 0:
            return response.choices[0].message.content.strip()

        return "No response generated."

    except Exception as e:
        print(f"API or Network Error: {e}")
        return None


# Test run
if __name__ == "__main__":
    reply = get_mistral_response("Tell me some great news")
    print("\nAI Response:\n")
    print(reply)
