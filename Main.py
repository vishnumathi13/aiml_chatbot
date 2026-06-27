
import sys
import os

# Make sure sibling modules are importable when run from any directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from chatbot import create_chatbot

BANNER = """
╔══════════════════════════════════════════════════════════════════════════════╗
║          🤖  AI & Machine Learning Learning Assistant Chatbot  🤖           ║
║                                                                              ║
║  Topics: AI • ML • Deep Learning • Algorithms • Data Science • Libraries    ║
║  Type 'help' for topic list  |  Type 'bye' or 'quit' to exit               ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

DIVIDER = "─" * 78

EXIT_KEYWORDS = {"bye", "goodbye", "exit", "quit", "q", "see you", "farewell"}


def print_bot(message: str) -> None:
    """Print a bot response with consistent formatting."""
    print(f"\n🤖 AI-Tutor:\n{message}\n")
    print(DIVIDER)


def print_user_prompt() -> str:
    """Display the user input prompt and return their input."""
    try:
        user_input = input("\n💬 You: ").strip()
    except (EOFError, KeyboardInterrupt):
        # Gracefully handle Ctrl+C or piped input ending
        print("\n\nExiting... Goodbye! 👋")
        sys.exit(0)
    return user_input


def main() -> None:
    """
    Start and run the chatbot in a loop until the user exits.

    Flow:
        1. Print banner
        2. Create chatbot instance
        3. Print welcome message
        4. Loop: read user input → get response → print response
        5. Exit when user types a farewell keyword
    """
    print(BANNER)

    bot = create_chatbot()

    print_bot(
        "Hello! 👋 Welcome to the AI & Machine Learning Learning Assistant.\n"
        "Ask me anything about AI, ML, Deep Learning, Algorithms, Data Science,\n"
        "or Python libraries. Type 'help' to see all topics."
    )

    while True:
        user_input = print_user_prompt()

        # Skip empty input
        if not user_input:
            print_bot("Please type a question! I'm here to help. 😊")
            continue

        # Check for exit commands directly (in addition to chatbot's handler)
        if user_input.lower() in EXIT_KEYWORDS:
            print_bot(
                "Goodbye! 👋 Happy learning!\n"
                "Keep exploring the fascinating world of AI & Machine Learning. See you soon!"
            )
            break

        # Get response from the chatbot engine
        response = bot.get_response(user_input)

        # Store in history (chatbot tracks internally, but show response)
        bot.context.add_to_history(user_input, response)

        print_bot(response)


# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    main()