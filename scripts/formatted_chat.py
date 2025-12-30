import logging
from api_integration import get_mistral_response

logging.basicConfig(
    filename="mistral_errors.log",
    level=logging.ERROR,
    format="%(asctime)s:%(levelname)s:%(message)s"
)

def format_response(response):
    """
    Cleans and formats AI output for CLI.
    """
    if not response:
        return "No response received."

    # Split into readable lines
    lines = response.replace("\n", ". ").split(". ")

    cleaned = []
    for line in lines:
        line = line.strip()
        if line and len(line) > 3:
            cleaned.append(f"- {line}")

    return "\n".join(cleaned)

def safe_response(prompt):
    try:
        return get_mistral_response(prompt)
    except Exception as e:
        logging.error(f"Prompt error: {e}")
        return "Something went wrong."

# CLI Chat
if __name__ == "__main__":
    print("\nMISTRAL CLI CHAT (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        response = safe_response(user_input)
        print("\nAI:")
        print(format_response(response))
        print()
