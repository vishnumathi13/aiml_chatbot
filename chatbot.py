# =============================================================================
# chatbot.py
# Core chatbot logic: rule matching engine + context/memory management.
# =============================================================================

from knowledge_base import (
    GREETINGS, THANKS, FAREWELL, HELP,
    AI_KNOWLEDGE, ML_KNOWLEDGE, DL_KNOWLEDGE,
    ALGORITHMS, DATA_SCIENCE, PYTHON_LIBRARIES,
    UNKNOWN_RESPONSE
)
from Utils import normalize_text, contains_keyword, find_best_keyword_match, format_response


# ─────────────────────────────────────────────────────────────────────────────
# Context Memory
# ─────────────────────────────────────────────────────────────────────────────
class ContextMemory:
    """
    Stores the conversation context so follow-up questions like
    'What are its advantages?' resolve correctly to the last topic.
    """

    def __init__(self):
        self.last_topic = None          # Last concept discussed (e.g., "decision_tree")
        self.last_category = None       # "algorithm", "ai", "ml", "dl", "ds", "lib"
        self.last_algorithm = None      # Last algorithm discussed
        self.history = []               # List of (user_input, bot_response) tuples

    def update(self, topic: str, category: str, algorithm: str = None):
        """Save the most recently discussed topic and its category."""
        self.last_topic = topic
        self.last_category = category
        if algorithm:
            self.last_algorithm = algorithm

    def add_to_history(self, user_input: str, bot_response: str):
        """Append the exchange to the conversation history (last 10 kept)."""
        self.history.append((user_input, bot_response))
        if len(self.history) > 10:
            self.history.pop(0)

    def resolve_pronoun(self, user_text: str) -> str:
        """
        Detect if the user is using a pronoun reference ('its', 'their', 'it')
        and return the last topic name for disambiguation.

        Returns:
            The last topic string if pronouns are detected, else None.
        """
        pronouns = ["its ", "their ", "it ", "the same ", "that algorithm", "the algorithm"]
        for pronoun in pronouns:
            if pronoun in user_text:
                return self.last_topic
        return None


# ─────────────────────────────────────────────────────────────────────────────
# Advantage / Disadvantage follow-up keywords
# ─────────────────────────────────────────────────────────────────────────────
ADVANTAGE_KEYWORDS = [
    "advantage", "advantages", "pros", "benefits", "positive", "good thing",
    "good about", "strength", "strengths"
]

DISADVANTAGE_KEYWORDS = [
    "disadvantage", "disadvantages", "cons", "drawbacks", "negative",
    "bad thing", "bad about", "weakness", "weaknesses", "limitation", "limitations"
]


# ─────────────────────────────────────────────────────────────────────────────
# Main Chatbot Class
# ─────────────────────────────────────────────────────────────────────────────
class AIMLChatbot:
    """
    Rule-based AI & ML Learning Assistant Chatbot.

    Uses keyword matching against a structured knowledge base to produce
    educational responses about Artificial Intelligence and Machine Learning.
    """

    def __init__(self):
        self.context = ContextMemory()
        self.bot_name = "AI-Tutor"

    # ─────────────────────────────────────────────────────────────────────────
    # Entry point: route user input to the correct handler
    # ─────────────────────────────────────────────────────────────────────────
    def get_response(self, raw_input: str) -> str:
        """
        Main dispatcher: normalize input → check for follow-ups → match rules → return response.

        Args:
            raw_input: The user's raw typed message.

        Returns:
            Bot response string.
        """
        if not raw_input.strip():
            return "Please type a question. I'm here to help with AI & ML topics! 😊"

        user_text = normalize_text(raw_input)

        # 1. Exit / Farewell
        if contains_keyword(user_text, FAREWELL["keywords"]):
            return format_response(FAREWELL["response"])

        # 2. Greeting
        if contains_keyword(user_text, GREETINGS["keywords"]):
            return format_response(GREETINGS["response"])

        # 3. Thank you
        if contains_keyword(user_text, THANKS["keywords"]):
            return format_response(THANKS["response"])

        # 4. Help / menu
        if contains_keyword(user_text, HELP["keywords"]):
            return format_response(HELP["response"])

        # 5. Follow-up: advantages / disadvantages (uses context memory)
        follow_up = self._handle_follow_up(user_text)
        if follow_up:
            return format_response(follow_up)

        # 6. Algorithm queries
        algo_response = self._match_algorithms(user_text)
        if algo_response:
            return format_response(algo_response)

        # 7. AI knowledge
        ai_response = self._match_category(user_text, AI_KNOWLEDGE, "ai")
        if ai_response:
            return format_response(ai_response)

        # 8. ML knowledge
        ml_response = self._match_category(user_text, ML_KNOWLEDGE, "ml")
        if ml_response:
            return format_response(ml_response)

        # 9. Deep Learning knowledge
        dl_response = self._match_category(user_text, DL_KNOWLEDGE, "dl")
        if dl_response:
            return format_response(dl_response)

        # 10. Data Science
        ds_response = self._match_category(user_text, DATA_SCIENCE, "ds")
        if ds_response:
            return format_response(ds_response)

        # 11. Python Libraries
        lib_response = self._match_category(user_text, PYTHON_LIBRARIES, "lib")
        if lib_response:
            return format_response(lib_response)

        # 12. Unknown
        return format_response(UNKNOWN_RESPONSE)

    # ─────────────────────────────────────────────────────────────────────────
    # Generic category matcher
    # ─────────────────────────────────────────────────────────────────────────
    def _match_category(self, user_text: str, knowledge_dict: dict, category: str) -> str | None:
        """
        Iterate through a knowledge dictionary and return the response for the
        entry whose keywords best match user_text.

        Args:
            user_text:      Normalized user input.
            knowledge_dict: One of AI_KNOWLEDGE, ML_KNOWLEDGE, etc.
            category:       Short label for context memory.

        Returns:
            Response string if matched, else None.
        """
        keyword_groups = [entry["keywords"] for entry in knowledge_dict.values()]
        topic_names = list(knowledge_dict.keys())

        best_idx = find_best_keyword_match(user_text, keyword_groups)
        if best_idx == -1:
            return None

        topic_name = topic_names[best_idx]
        response = knowledge_dict[topic_name]["response"]
        self.context.update(topic_name, category)
        return response

    # ─────────────────────────────────────────────────────────────────────────
    # Algorithm matcher (handles advantages / disadvantages too)
    # ─────────────────────────────────────────────────────────────────────────
    def _match_algorithms(self, user_text: str) -> str | None:
        """
        Match the user's query against algorithm entries.
        If they ask about an algorithm, store it as the last algorithm.
        If they ask for advantages/disadvantages of an algorithm, return those.

        Returns:
            Response string if matched, else None.
        """
        asking_advantages = contains_keyword(user_text, ADVANTAGE_KEYWORDS)
        asking_disadvantages = contains_keyword(user_text, DISADVANTAGE_KEYWORDS)

        keyword_groups = [entry["keywords"] for entry in ALGORITHMS.values()]
        algo_names = list(ALGORITHMS.keys())

        best_idx = find_best_keyword_match(user_text, keyword_groups)
        if best_idx == -1:
            return None

        algo_name = algo_names[best_idx]
        algo_entry = ALGORITHMS[algo_name]

        # Update context
        self.context.update(algo_name, "algorithm", algorithm=algo_name)

        if asking_advantages and "advantages" in algo_entry:
            return algo_entry["advantages"]
        elif asking_disadvantages and "disadvantages" in algo_entry:
            return algo_entry["disadvantages"]
        else:
            return algo_entry["response"]

    # ─────────────────────────────────────────────────────────────────────────
    # Follow-up handler (uses context memory)
    # ─────────────────────────────────────────────────────────────────────────
    def _handle_follow_up(self, user_text: str) -> str | None:
        """
        Detect follow-up phrases like 'What are its advantages?' and resolve
        them to the last discussed topic using context memory.

        Returns:
            Resolved response string if it's a follow-up, else None.
        """
        is_advantage_query = contains_keyword(user_text, ADVANTAGE_KEYWORDS)
        is_disadvantage_query = contains_keyword(user_text, DISADVANTAGE_KEYWORDS)

        if not (is_advantage_query or is_disadvantage_query):
            return None

        # Check for pronoun reference
        pronoun_topic = self.context.resolve_pronoun(user_text)

        # Does the user's question reference the last topic via pronouns,
        # OR is it a pure advantage/disadvantage query with no explicit algorithm named?
        algo_keywords_in_input = any(
            contains_keyword(user_text, entry["keywords"])
            for entry in ALGORITHMS.values()
        )

        # If a specific algorithm IS named, let _match_algorithms handle it
        if algo_keywords_in_input:
            return None

        # No specific algorithm named — resolve via context
        last_topic = pronoun_topic or self.context.last_topic
        if not last_topic:
            return None

        if self.context.last_category == "algorithm" and last_topic in ALGORITHMS:
            entry = ALGORITHMS[last_topic]
            if is_advantage_query and "advantages" in entry:
                return (
                    f"(Referring to {last_topic.replace('_', ' ').title()})\n\n"
                    + entry["advantages"]
                )
            elif is_disadvantage_query and "disadvantages" in entry:
                return (
                    f"(Referring to {last_topic.replace('_', ' ').title()})\n\n"
                    + entry["disadvantages"]
                )

        # For non-algorithm topics, we don't have separate advantage sections,
        # so guide the user back
        if last_topic:
            topic_display = last_topic.replace("_", " ").title()
            return (
                f"I don't have a separate advantages/disadvantages section for {topic_display}.\n"
                f"Try asking me specifically about a ML algorithm like 'advantages of SVM' or\n"
                f"'disadvantages of Decision Tree'."
            )

        return None


# ─────────────────────────────────────────────────────────────────────────────
# Convenience function for use in main.py
# ─────────────────────────────────────────────────────────────────────────────
def create_chatbot() -> AIMLChatbot:
    """Factory function to create and return a fresh chatbot instance."""
    return AIMLChatbot()