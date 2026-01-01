def clean_title(text):
    """Collapse extra spaces in a todo title."""
    return " ".join(text.split())


def short_title(text, limit=20):
    """Cut a long title so it fits on one line."""
    text = clean_title(text)
    return text if len(text) <= limit else text[: limit - 3] + "..."
