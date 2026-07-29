"""
Basic Rule-Based Chatbot
-------------------------
A simple chatbot that responds to user inputs
using basic if-elif conditions.

Author: Ayush Kumar
Internship: CodeAlpha - Python Programming
Task: Task 4 - Basic Chatbot
"""

import random


# Function to return greeting response
def greet():
    responses = [
        "Hello! How can I help you?",
        "Hi there! What can I do for you?",
        "Hey! Nice to meet you 😊"
    ]
    return random.choice(responses)


# Function to return goodbye message
def goodbye():
    responses = [
        "Goodbye! Have a great day!",
        "See you later!",
        "Bye! Take care 😊"
    ]
    return random.choice(responses)


# Main chatbot function
def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower().strip()

        # Greetings
        if user_input in ["hello", "hi", "hey"]:
            print("Bot:", greet())

        # Asking chatbot condition
        elif "how are you" in user_input:
            print("Bot: I'm fine, thanks! How about you?")

        # Asking name
        elif "your name" in user_input:
            print("Bot: I'm a simple chatbot created for internship project.")

        # Help
        elif "help" in user_input:
            print("Bot: I can respond to greetings, basic questions and say goodbye.")

        # Thank you
        elif "thank" in user_input:
            print("Bot: You're welcome! 😊")

        # Exit condition
        elif user_input == "bye":
            print("Bot:", goodbye())
            break

        # Default response
        else:
            print("Bot: Sorry, I didn't understand that. Can you try something else?")


# Run chatbot
if __name__ == "__main__":
    chatbot()
