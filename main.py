import random
import re
from datetime import datetime

BOT_NAME = "Chatty"

# Each rule: (regex pattern, list of possible responses)
RULES = [
    (r"\b(hi|hello|hey|hola)\b",
     ["Hello! How can I help you today?",
      "Hey there! What's on your mind?",
      "Hi! Nice to meet you."]),

    (r"\b(how are you|how r u|how's it going)\b",
     ["I'm doing great, thanks for asking! How about you?",
      "All good on my side. How are you?"]),

    (r"\bmy name is (\w+)",
     ["Nice to meet you, {0}!",
      "Hello {0}, great to have you here."]),

    (r"\b(your name|who are you)\b",
     [f"I'm {BOT_NAME}, a simple Python chatbot."]),

    (r"\b(time)\b",
     ["__TIME__"]),

    (r"\b(date|today)\b",
     ["__DATE__"]),

    (r"\b(joke|funny)\b",
     ["Why do programmers prefer dark mode? Because light attracts bugs!",
      "Why did the developer go broke? Because he used up all his cache.",
      "There are 10 kinds of people: those who understand binary and those who don't."]),

    (r"\b(help|what can you do)\b",
     ["I can chat, tell jokes, tell the time and date, and learn your name. "
      "Try: 'my name is Sam', 'tell me a joke', or 'what time is it?'"]),

    (r"\b(thanks|thank you)\b",
     ["You're welcome!", "Anytime!", "Happy to help!"]),
]

FALLBACKS = [
    "Hmm, I'm not sure I understand. Could you rephrase that?",
    "Interesting! Tell me more.",
    "I'm still learning. Try asking for 'help' to see what I can do.",
]

EXIT_WORDS = {"bye", "quit", "exit", "goodbye"}


def get_response(user_input: str) -> str:
    """Return a response by matching the input against the rules."""
    text = user_input.lower().strip()

    for pattern, responses in RULES:
        match = re.search(pattern, text)
        if match:
            reply = random.choice(responses)
            if reply == "__TIME__":
                return "The time is " + datetime.now().strftime("%I:%M %p")
            if reply == "__DATE__":
                return "Today is " + datetime.now().strftime("%A, %d %B %Y")
            # Fill in captured groups (e.g. the user's name)
            if match.groups():
                return reply.format(*[g.capitalize() for g in match.groups()])
            return reply

    return random.choice(FALLBACKS)


def main():
    print(f"{BOT_NAME}: Hi! I'm {BOT_NAME}. Type 'help' for ideas, or 'bye' to exit.")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{BOT_NAME}: Goodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in EXIT_WORDS:
            print(f"{BOT_NAME}: Goodbye! Have a great day!")
            break

        print(f"{BOT_NAME}: {get_response(user_input)}")


if __name__ == "__main__":
    main()