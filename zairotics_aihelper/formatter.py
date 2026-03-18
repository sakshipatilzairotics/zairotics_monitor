def format_conversation(messages):
    return "\n".join(
        f"{m['role'].upper()}: {m['content']}"
        for m in messages
    )