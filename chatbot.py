import re

def chatbot_response(user_input):
    user_input = user_input.lower()

    if re.search(r'\b(hi|hello|hey)\b', user_input):
        return "Hello! How can I help you today?"

    elif re.search(r'\b(your name|who are you)\b', user_input):
        return "I'm a simple rule-based chatbot built in Python."

    elif re.search(r'\b(how are you)\b', user_input):
        return "I'm doing well, thank you! How about you?"

    elif re.search(r'\b(help|support)\b', user_input):
        return "Sure, I can help you. Please tell me your issue."

    elif re.search(r'\b(thanks|thank you)\b', user_input):
        return "You're welcome! 😊"

    elif re.search(r'\b(bye|exit|quit)\b', user_input):
        return "Goodbye! Have a nice day."

    else:
        return "I'm sorry, I didn't understand that. Can you rephrase it?"

def main():
    print("🤖 Welcome to Rule-Based Chatbot!")
    print("Type 'bye' or 'exit' to end the conversation.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ['bye', 'exit', 'quit']:
            print("Bot: Goodbye! 👋")
            break

        response = chatbot_response(user_input)
        print(f"Bot: {response}")

if __name__ == "__main__":
    main()
