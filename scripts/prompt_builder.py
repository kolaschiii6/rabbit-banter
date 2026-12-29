import random, datetime
import importlib
from scripts.config import BOT_LOCALE
from scripts.state import get_turn
from scripts.memory_handler import load_memory

_tewi = importlib.import_module(f"personas.{BOT_LOCALE}.tewi_persona")
_reisen = importlib.import_module(f"personas.{BOT_LOCALE}.reisen_persona")
_templates = importlib.import_module(f"personas.{BOT_LOCALE}.templates")
_dictionary = importlib.import_module(f"personas.{BOT_LOCALE}.dictionary")

PERSONAS = {
    "tewi": {
        "character": _tewi.TEWI_CHARACTER,
        "rules": _tewi.TEWI_RULES,
        "style": _tewi.TEWI_STYLE,
        "world": _tewi.TEWI_WORLD,
        "task": _tewi.TEWI_TASK,
        "relationship": _tewi.RELATIONSHIP_WITH_REISEN,
    },
    "reisen": {
        "character": _reisen.REISEN_CHARACTER,
        "rules": _reisen.REISEN_RULES,
        "style": _reisen.REISEN_STYLE,
        "world": _reisen.REISEN_WORLD,
        "task": _reisen.REISEN_TASK,
        "relationship": _reisen.RELATIONSHIP_WITH_TEWI,
    },
}


def get_persona(name):
    if name not in PERSONAS:
        raise ValueError(f"Unknown persona: {name!r}")
    return PERSONAS[name]


def get_recent_posts():
    memory = load_memory()
    return memory["posts"]


tewi_last_context = None
reisen_last_context = None

def randomize_context():
    global tewi_last_context, reisen_last_context
    if get_turn() == "tewi":
        context = random.choice(_tewi.TEWI_CONTEXT)
        while context == tewi_last_context:
            context = random.choice(_tewi.TEWI_CONTEXT)
        tewi_last_context = context
        return context
    else:
        context = random.choice(_reisen.REISEN_CONTEXT)
        while context == reisen_last_context:
            context = random.choice(_reisen.REISEN_CONTEXT)
        reisen_last_context = context
        return context


def build_post_prompt():
    p = get_persona(get_turn())
    return _templates.POST_TEMPLATE.format(
        **p,
        context=randomize_context(),
        recent_posts=get_recent_posts(),
        dictionary=_dictionary.DICTIONARY,
        now=datetime.datetime.now().strftime("%d.%m.%Y %H:%M"),
    )


def build_reply_prompt(original_post_text):
    p = get_persona(get_turn())
    return _templates.REPLY_TEMPLATE.format(
        **p,
        dictionary=_dictionary.DICTIONARY,
        now=datetime.datetime.now().strftime("%d.%m.%Y %H:%M"),
        original_post_text=original_post_text
    )


def build_retort_prompt(original_post_text, reply_post_text):
    p = get_persona(get_turn())
    return _templates.RETORT_TEMPLATE.format(
        **p,
        dictionary=_dictionary.DICTIONARY,
        now=datetime.datetime.now().strftime("%d.%m.%Y %H:%M"),
        original_post_text=original_post_text,
        reply_post_text=reply_post_text
    )
