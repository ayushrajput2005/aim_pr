
print("Bot: Hello! I am a simple chatbot.")
print("Bot: Type 'bye' to exit.")

while True:
    message = input("You: ").lower().strip()

    if message == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break
    elif "hello" in message or message == "hi":
        print("Bot: Hi! How can I help you?")
    elif "how are you" in message:
        print("Bot: I am fine. Thank you!")
    elif "your name" in message:
        print("Bot: I am a simple chatbot.")
    elif "what is ai" in message:
        print("Bot: AI stands for Artificial Intelligence.")
    else:
        print("Bot: Sorry, I do not understand.")

"""
EXPLANATION AND THEORY: This practical implements a simple rule-based chatbot using string-pattern matching and fixed
if-elif-else rules. The program continuously reads a message, converts it to lowercase using
lower(), and removes surrounding whitespace using strip(). Converting input to lowercase makes
greeting and question matching case-insensitive, while strip prevents extra spaces from
affecting an exact goodbye check. The in operator tests whether a short phrase occurs anywhere
in the normalized message, and == is used for exact comparison with goodbye.

The hello or hi pattern returns a greeting, how are you returns a friendly predefined reply,
your name identifies the chatbot, and what is ai explains Artificial Intelligence. If no rule
matches, the chatbot gives a default message indicating that it does not understand. Typing bye
prints Goodbye and executes break, which ends the while loop. This is a rule-based or pattern-
based agent rather than a machine-learning or natural-language-processing chatbot because every
response is programmed directly.

The practical demonstrates text normalization, conditional branching, pattern matching,
predefined knowledge, an interactive loop, and its limitation that it cannot understand
unrestricted language.
"""
