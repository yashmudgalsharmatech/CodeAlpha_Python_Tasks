# Task 4: Basic Rule-Based Chatbot

def get_reply(user_message):
    msg = user_message.lower().strip()
    
    if msg in ["hi", "hello", "hey"]:
        return "Hi! How can I help you today?"
    elif "how are you" in msg:
        return "I'm doing fine, thanks for asking! How about you?"
    elif "your name" in msg or "who are you" in msg:
        return "I am a simple rule-based chatbot built using Python."
    elif "help" in msg:
        return "You can greet me ('hello'), ask 'how are you', or type 'bye' to exit."
    elif msg in ["bye", "exit", "quit"]:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I didn't understand that. Try typing 'hello' or 'help'."

print("Chatbot is online! (Type 'bye' to exit)\n")

while True:
    user_text = input("You: ")
    bot_response = get_reply(user_text)
    print("Bot:", bot_response)
    
    if user_text.lower().strip() in ["bye", "exit", "quit"]:
        break
