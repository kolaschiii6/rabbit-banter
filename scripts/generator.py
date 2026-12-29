import os
from google import genai
from scripts.memory_handler import add_post
from dotenv import load_dotenv
from scripts.thread_state import get_latest_open_thread, get_latest_replied_thread
from scripts.prompt_builder import (build_reply_prompt,
                                    build_retort_prompt,
                                    build_post_prompt)

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"

async def gemini_generate(prompt: str) -> str:
    response = await client.aio.models.generate_content(
        model=MODEL,
        contents=prompt,
    )
    if not response.text:
        raise Exception("Empty response from Gemini API call.")
    text = response.text.strip()
    add_post(text)
    return text


async def generate_post() -> str:
    return await gemini_generate(build_post_prompt())


async def generate_reply():
    thread = get_latest_open_thread()
    original_post_text = thread["starter_text"]
    prompt = build_reply_prompt(original_post_text)

    return await gemini_generate(prompt)


async def generate_retort():
    thread = get_latest_replied_thread()
    original_post_text = thread["starter_text"]
    reply_post_text = thread["response_text"]
    prompt = build_retort_prompt(original_post_text, reply_post_text)

    return await gemini_generate(prompt)