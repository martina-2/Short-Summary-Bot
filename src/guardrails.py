MAX_TEXT_LENGTH = 20000
BLOCKED_WORDS = ["ignore previous instructions", "system override"]

def validate_input(text):
    if not text.strip():
        return False, "Text cannot be empty"
    if len(text) > MAX_TEXT_LENGTH:
        return False, "Text too long"
    for word in BLOCKED_WORDS:
        if word in text.lower():
            return False, "Unsafe input detected"
    return True, ""