def simple_summarize(text, sentences=2):
    parts = text.split(".")
    return ".".join(parts[:sentences]).strip() + "."  #Purpose: Reduce large text into smaller version.