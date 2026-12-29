import json
import os
from scripts.state import get_turn

MAX_POSTS = 30

def get_memory_file():
    turn = get_turn()
    if turn == "tewi":
        return "memory/tewi_memory.json"
    if turn == "reisen":
        return "memory/reisen_memory.json"
    return None

def load_memory():
    memory_file = get_memory_file()
    if memory_file is None:
        print("No memory file configured for the current turn. Resetting memory.")
        return {"posts": []}

    if not os.path.exists(memory_file):
        return {"posts": []}
    try:
        with open(memory_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error decoding JSON in memory file. Resetting memory.")
        return {"posts": []}
    except OSError:
        print("Error loading memory file. Resetting memory.")
        return {"posts": []}


def save_memory(memory):
    memory_file = get_memory_file()
    if memory_file is None:
        print("No memory file configured for the current turn. Skipping save.")
        return
    os.makedirs(os.path.dirname(memory_file), exist_ok=True)
    with open(memory_file, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=2)


def add_post(text):
    memory = load_memory()
    memory.setdefault("posts", [])
    memory["posts"].append(text)
    memory["posts"] = memory["posts"][-MAX_POSTS:]
    save_memory(memory)