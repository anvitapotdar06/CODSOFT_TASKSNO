

import string
import re

# Step 1: Define chatbot responses and keywords

intents = {
    "greeting": {
        "keywords": ["hello", "hi", "hey", "good morning"],
        "response": "Hello! Welcome to my AI chatbot."
    },

    "introduction": {
        "keywords": ["name", "who are you"],
        "response": "I am a Rule-Based AI Chatbot developed using Python."
    },

    "ai_information": {
        "keywords": ["ai", "artificial", "intelligence"],
        "response": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence."
    },

    "help": {
        "keywords": ["help", "options", "features"],
        "response": "I can greet you, introduce myself and answer basic AI-related questions."
    },

    "creator": {
        "keywords": ["creator", "creators", "who made you" , "developed by","who created you" ],
                                                                         
        "response": "I was developed as part of the CodSoft AI Internship."
    }


}


# Step 2: Create a function to process user messagesc

def get_response(message):

    # Convert message into lowercase and remove punctuation
    message = message.lower()
    message = message.translate(str.maketrans("", "", string.punctuation))

    # Convert message into individual words
    words = message.split()

    responses = []

    # Step 3: Check all available intents
    for intent, details in intents.items():

        keywords = details["keywords"]

        # Check whether any keyword matches
        if any(
            re.search(rf"\b{re.escape(keyword)}\b",message)
                for keyword in keywords
        ):

            responses.append(details["response"])

    # Step 4: Return matching responses
    if responses:
        return "\n".join(responses)

    else:
        return "Oops! feels like I cannot help you with that, can you ask me something else?"


# Step 5: Start chatbot

print("===================================")
print("       MY AI CHATBOT")
print("===================================")

print("Hello! I am your AI assistant.")
print("Type 'bye' to exit the chatbot.")

while True:

    user_input = input("\nYou: ")

    if user_input.lower().strip() in ["bye", "exit", "quit"]:
        print("Chatbot: Goodbye! Have a nice day!")
        break

    if not user_input.strip():
        print("Chatbot: Please enter a message.")
        continue

    answer = get_response(user_input)

    print("Chatbot:", answer)
