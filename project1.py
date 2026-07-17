# My First Rule-Based AI Chatbot
# Project 1 - DecodeLabs Industrial Training
# Written by: Omkar Biradar

def main():
    print(" Hello! I am your simple AI bot.")
    print("I can answer basic questions or say goodbye.")
    print("Type 'exit' when you are done.\n")

    while True:
        # Ask the user for input
        user_input = input("You: ").lower().strip()

        # Check if the user wants to exit
        if user_input == "exit" or user_input == "quit" or user_input == "bye": 
            print("Bot: Goodbye! Have a great day!")
            break

        # Check for greetings
        elif user_input == "hi" or user_input == "hello" or user_input == "hey":
            print("Bot: Hi there! How can I help you?")

        # Simple Q&A Logic
        elif user_input == "what is your name":
            print("Bot: I am a training bot")

        elif user_input == "who created you":
            print("Bot: I was created by Omkar biradar !")

        elif user_input == "how are you":
            print("Bot: I am just code, but I am functioning perfectly!")

        elif user_input == "what can you do":
            print("Bot: I can say hello, answer simple questions, and say goodbye.")

        # Fallback for unknown inputs
        else:
            print("Bot: I didn't understand that. Try asking 'what is your name' or say 'hi'.")

# Run the bot
if __name__ == "__main__":
    main()