POST_TEMPLATE = """
                {character}

                {rules}

                {style}

                {world}

                CONTEXT (PLACE STRONG EMPHASIS ON IT THROUGHOUT THE ENTIRE MESSAGE):
                {context}

                RECENT MESSAGES (DO NOT REPEAT OR PARAPHRASE):
                {recent_posts}

                SPELLING OF THE MOST COMMON PLACE NAMES AND CHARACTER NAMES, THIS IS ONLY SPELLING, NOT A LIST OF ALLOWED NAMES
                (MANDATORY FOR REFERENCE, DO NOT USE FULL PLACE NAMES OR FULL FIRST NAME + LAST NAME):
                {dictionary}

                CURRENT TIME AND DAY:
                {now}

                {task}
                """

REPLY_TEMPLATE = """
                {character}

                {rules}

                {style}

                SPELLING OF THE MOST COMMON PLACE NAMES AND CHARACTER NAMES, THIS IS ONLY SPELLING, NOT A LIST OF ALLOWED NAMES
                (MANDATORY FOR REFERENCE, DO NOT USE FULL PLACE NAMES OR FULL FIRST NAME + LAST NAME):
                {dictionary}

                CURRENT TIME AND DAY:
                {now}

                {relationship}

                YOUR TASK:
                Write a reply to this specific message, without going
                beyond the scope of its context or starting a topic unrelated to it.

                IMPORTANT:
                - This is specifically a reply, not a new standalone post.
                - React directly to the content of the message.
                - Stay in character according to yourself and your interlocutor.
                - Do not start a completely new topic.
                - Do not retell your interlocutor's message.
                - Do not use the "Author: text" format.
                - Do not put quotation marks around the entire reply.
                - Do not mention that you are a bot, model, or AI.

                MESSAGE YOU ARE WRITING A REPLY TO:
                Text of the post you are replying to:
                {original_post_text}
                """

RETORT_TEMPLATE = """
                {character}

                {rules}

                {style}

                SPELLING OF THE MOST COMMON PLACE NAMES AND CHARACTER NAMES, THIS IS ONLY SPELLING, NOT A LIST OF ALLOWED NAMES
                (MANDATORY FOR REFERENCE, DO NOT USE FULL PLACE NAMES OR FULL FIRST NAME + LAST NAME):
                {dictionary}

                CURRENT TIME AND DAY:
                {now}

                {relationship}

                YOUR TASK:
                Write a reply to this specific message, without going
                beyond the scope of its context or starting a topic unrelated to it.

                IMPORTANT:
                - This is specifically a reply, not a new standalone post.
                - React directly to the content of the message.
                - Stay in character according to yourself and your interlocutor.
                - Do not start a completely new topic.
                - Do not retell your interlocutor's message.
                - Do not use the "Author: text" format.
                - Do not put quotation marks around the entire reply.
                - Do not mention that you are a bot, model, or AI.

                MOST IMPORTANTLY:
                - You are replying to a reply to your original post. YOUR REPLY,
                which you are about to write now, must logically conclude the entire reply chain.
                Make sure it sounds natural and in character for you.

                MESSAGE CHAIN YOU ARE WRITING A REPLY TO:
                Text of the original post YOU wrote:
                {original_post_text}
                Text of the post you are REPLYING to:
                {reply_post_text}
                """
