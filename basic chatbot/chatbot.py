def get_reply(user_input):
    """Return a predefined reply based on what the user typed."""
    user_input = user_input.lower().strip()

    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


def main():
    print("Chatbot: Hello! Type 'hello', 'how are you', or 'bye'.\n")

    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print("Chatbot:", reply, "\n")

        # Stop the loop when the user says bye
        if user_input.lower().strip() == "bye":
            break


main()
