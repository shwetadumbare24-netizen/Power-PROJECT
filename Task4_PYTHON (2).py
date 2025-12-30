
def chatbot_reply(user_input):
    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."

print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_message = input("You: ")
    reply = chatbot_reply(user_message)
    print("Chatbot:", reply)

    if user_message.lower() == "bye":
        break
