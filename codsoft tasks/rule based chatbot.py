def chatbot_response(user_input):
    message = user_input.lower().strip()

    # Greeting
    if any(word in message for word in ["hello", "hi", "hey", "hii"]):
        return "Hello! Nice to meet you. How can I help you?"

    # Name
    elif "your name" in message or "who are you" in message:
        return "My name is RuleBot. I am a simple rule-based chatbot."

    # How are you
    elif "how are you" in message:
        return "I'm doing great! Thanks for asking."

    # Help
    elif "help" in message:
        return """I can answer these types of questions:

- Hello
- What is your name?
- How are you?
- What can you do?
- What is the weather?
- Tell me about Python
- Bye
"""

    # What can you do
    elif "what can you do" in message:
        return "I can answer simple questions using predefined rules."

    # Weather
    elif "weather" in message:
        return "I cannot check live weather, but I hope you have a nice day!"

    # Python
    elif "python" in message:
        return "Python is a popular programming language used for web development, automation, data science, and AI."

    # Thanks
    elif "thank you" in message or "thanks" in message:
        return "You're welcome!"

    # Goodbye
    elif any(word in message for word in ["bye", "goodbye", "exit", "quit"]):
        return "Goodbye! Have a great day!"

    # Unknown message
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can answer."


# Start chatbot
print("=" * 50)
print("       RULEBOT - RULE BASED CHATBOT")
print("=" * 50)
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.")
print()

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)

    print("Bot:", response)

    if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
        break