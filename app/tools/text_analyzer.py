def analyze_text(text: str):
    words = text.split()

    return {
        "character_count": len(text),
        "word_count": len(words),
        "sentence_count": text.count(".") + text.count("!") + text.count("?"),
        "uppercase": text.upper(),
        "lowercase": text.lower()
    }