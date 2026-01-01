def clean_title(text):
    """Collapse extra spaces in a todo title."""
    return " ".join(text.split())
