import asyncio
import random
from scripts.generator import generate_post, generate_reply, generate_retort
from scripts.telegram_handler import send_message
from scripts import state
from scripts.thread_state import *
import datetime

INTERVAL = (60 * 60 * 2) + (random.uniform(0.1, 1.0)*60*60) # seconds
#INTERVAL = 120 # test


async def original_post():
    print(datetime.datetime.now())
    print(f"Turn: {state.get_turn()}, Count: {state.post_count}")

    text = await generate_post()
    sent_message = await send_message(text)

    add_open_thread(
        starter=state.get_turn(),
        starter_text=text,
        starter_message_id=sent_message.message_id
    )

    print(f"Posted message ID: {sent_message.message_id}")
    print()
    state.post_count += 1


async def reply_post():
    print(datetime.datetime.now())
    thread = get_latest_open_thread()
    print(f"Replying to a thread with ID: {thread['id']}")

    text = await generate_reply()
    sent_message = await send_message(text, reply_to_message_id=thread['starter_message_id'])

    mark_thread_replied(
        thread_id=thread['id'],
        responder=state.get_turn(),
        response_text=text,
        response_message_id=sent_message.message_id
    )

    print(f"Replied with message ID: {sent_message.message_id}")
    print()
    state.post_count += 1


async def retort_post():
    print(datetime.datetime.now())
    thread = get_latest_replied_thread()
    print(f"Retorting to a thread with ID: {thread['id']}")

    text = await generate_retort()
    sent_message = await send_message(text, reply_to_message_id=thread['response_message_id'])

    mark_thread_closed_with_retort(
        thread_id=thread['id'],
        retort_text=text,
        retort_message_id=sent_message.message_id
    )

    print(f"Retorted with message ID: {sent_message.message_id}")
    print()
    state.post_count += 1


async def scheduler_loop():
    while True:
        open_thread = get_latest_open_thread()
        replied_thread = get_latest_replied_thread()

        if replied_thread:
            if random.random() <= 0.8:
                await retort_post()
            else:
                await original_post()
        elif open_thread:
            if random.random() <= 0.7:
                await reply_post()
            else:
                await original_post()
        else:
            await original_post()

        await asyncio.sleep(INTERVAL)
