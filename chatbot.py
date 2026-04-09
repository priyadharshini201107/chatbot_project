# Simple Chatbot (Terminal Version)

print("Simple Chatbot 🤖")
print("Type 'bye' to exit\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hi" or user_input == "hello":
        print("Bot: Hello! How can I help you?")
    
    elif "name" in user_input:
        print("Bot: I am a simple chatbot.")
    
    elif "course" in user_input:
        print("Bot: We offer AI & Data Science course.")
    
    elif "fees" in user_input:
        print("Bot: The course fee is 5000.")
    
    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break
    
    else:
        print("Bot: Sorry, I didn't understand.")