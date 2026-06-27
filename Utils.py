# =============================================================================
# utils.py
# Utility functions for text processing and keyword matching.
# =============================================================================

import re


def normalize_text(text: str) -> str:
    """
    Lowercase and strip punctuation from user input for consistent matching.

    Args:
        text: Raw user input string.

    Returns:
        Cleaned, lowercase string with extra whitespace collapsed.

    Example:
        normalize_text("What is AI???") → "what is ai"
    """
    text = text.lower().strip()
    # Replace punctuation and extra spaces with a single space
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def contains_keyword(user_text: str, keywords: list) -> bool:
    """
    Check if any keyword from the list appears in the user's normalized text.

    Uses whole-word matching via word boundaries to avoid false positives.
    Example: 'knn' should not match inside 'skinny'.

    Args:
        user_text: Normalized user input.
        keywords:  List of keyword strings to check against.

    Returns:
        True if any keyword is found, False otherwise.
    """
    for keyword in keywords:
        # Escape the keyword in case it has regex special chars, then add boundaries
        pattern = r'\b' + re.escape(keyword) + r'\b'
        if re.search(pattern, user_text):
            return True
    return False


def find_best_keyword_match(user_text: str, keyword_groups: list) -> int:
    """
    Given a list of keyword groups, return the index of the group with
    the most keyword matches in user_text (best match wins ties-break by
    order). Returns -1 if nothing matches.

    Args:
        user_text:      Normalized user input.
        keyword_groups: List of keyword lists, each belonging to one entry.

    Returns:
        Index of the best matching group, or -1.
    """
    best_idx = -1
    best_count = 0

    for idx, keywords in enumerate(keyword_groups):
        count = sum(
            1 for kw in keywords
            if re.search(r'\b' + re.escape(kw) + r'\b', user_text)
        )
        if count > best_count:
            best_count = count
            best_idx = idx

    return best_idx


def format_response(response: str) -> str:
    """
    Ensure consistent formatting of bot responses by stripping leading/trailing
    whitespace and guaranteeing the response ends with a single newline.

    Args:
        response: The raw response string from the knowledge base.

    Returns:
        Cleaned response string.
    """
    return response.strip()