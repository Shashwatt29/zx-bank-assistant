conversation_memory = {}


def add_to_memory(session_id, role, content):

    if session_id not in conversation_memory:
        conversation_memory[session_id] = []

    conversation_memory[session_id].append({
        "role": role,
        "content": content
    })


def get_memory(session_id):

    return conversation_memory.get(session_id, [])
