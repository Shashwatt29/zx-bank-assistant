def generate_answer(query, docs):

    if not docs:
        return "I could not find relevant information."

    return docs[0]