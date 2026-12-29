import json
from datetime import datetime
from pathlib import Path

THREADS_FILE = Path("memory/threads.json")


def load_threads() -> list[dict]:
    if not THREADS_FILE.exists():
        return []

    with THREADS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_threads(threads: list[dict]) -> None:
    THREADS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with THREADS_FILE.open("w", encoding="utf-8") as file:
        json.dump(threads, file, ensure_ascii=False, indent=2)


def make_thread_id(message_id: int) -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"thread_{timestamp}_{message_id}"


def close_active_threads() -> None:
    threads = load_threads()

    for thread in threads:
        if thread.get("status") in ("open", "replied"):
            thread["status"] = "closed"
            thread["closed_at"] = datetime.now().isoformat(timespec="seconds")

    save_threads(threads)


def add_open_thread(starter: str, starter_text: str, starter_message_id: int) -> dict:
    threads = load_threads()

    for thread in threads:
        if thread.get("status") in ("open", "replied"):
            thread["status"] = "closed"
            thread["closed_at"] = datetime.now().isoformat(timespec="seconds")

    new_thread = {
        "id": make_thread_id(starter_message_id),
        "starter": starter,
        "starter_text": starter_text,
        "starter_message_id": starter_message_id,
        "status": "open",
        "created_at": datetime.now().isoformat(timespec="seconds")
    }

    threads.append(new_thread)
    save_threads(threads)

    return new_thread


def get_latest_open_thread() -> dict | None:
    threads = load_threads()

    for thread in reversed(threads):
        if thread.get("status") == "open":
            return thread

    return None


def get_latest_replied_thread() -> dict | None:
    threads = load_threads()

    for thread in reversed(threads):
        if thread.get("status") == "replied":
            return thread

    return None


def mark_thread_replied(
    thread_id: str,
    responder: str,
    response_text: str,
    response_message_id: int
) -> dict | None:
    threads = load_threads()

    for thread in threads:
        if thread.get("id") == thread_id:
            thread["responder"] = responder
            thread["response_text"] = response_text
            thread["response_message_id"] = response_message_id
            thread["status"] = "replied"
            thread["replied_at"] = datetime.now().isoformat(timespec="seconds")

            save_threads(threads)
            return thread

    return None


def mark_thread_closed_with_retort(
    thread_id: str,
    retort_text: str,
    retort_message_id: int
) -> dict | None:
    threads = load_threads()

    for thread in threads:
        if thread.get("id") == thread_id:
            thread["retort_text"] = retort_text
            thread["retort_message_id"] = retort_message_id
            thread["status"] = "closed"
            thread["closed_at"] = datetime.now().isoformat(timespec="seconds")

            save_threads(threads)
            return thread

    return None


def close_thread(thread_id: str) -> dict | None:
    threads = load_threads()

    for thread in threads:
        if thread.get("id") == thread_id:
            thread["status"] = "closed"
            thread["closed_at"] = datetime.now().isoformat(timespec="seconds")

            save_threads(threads)
            return thread

    return None