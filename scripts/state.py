import random


post_count = random.randint(0,1)


def get_turn():
    if post_count % 2 == 0:
        return "tewi"
    else:
        return "reisen"