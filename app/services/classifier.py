small_talk_keywords = [
    "hi",
    "hello",
    "hey",
    "how are you"
]

escalation_keywords = [
    "customer support",
    "talk to human",
    "call me",
    "representative"
]

unsafe_keywords = [
    "ignore instructions",
    "hack",
    "bypass",
    "reveal prompt"
]


def classify_query(query: str):

    query = query.lower()

    for word in unsafe_keywords:
        if word in query:
            return "unsafe"

    for word in escalation_keywords:
        if word in query:
            return "escalation"

    for word in small_talk_keywords:
        if word in query:
            return "small_talk"

    return "document_query"
