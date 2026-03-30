# Simple CLI Chatbot

print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        print("🤖 Chatbot: Hello! How can I help you?")

    elif "how are you" in user_input:
        print("🤖 Chatbot: I'm just a program, but I'm doing great! 😊")

    elif "your name" in user_input:
        print("🤖 Chatbot: I'm a simple Python chatbot.")

    elif "help" in user_input:
        print("🤖 Chatbot: I can respond to greetings and simple questions.")

    elif "bye" in user_input:
        print("🤖 Chatbot: Goodbye! Have a nice day 👋")
        break

    else:
        print("🤖 Chatbot: Sorry, I don't understand that.")