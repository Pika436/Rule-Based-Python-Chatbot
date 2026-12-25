
# Rule-Based AI Chatbot Using Python

import datetime
import re
import json
import os

# JSON file name
FILE_NAME = "responses.json"

# Get user's name
name = input("Enter your name: ").strip()

# Time-based greeting
presenthour = datetime.datetime.now().hour

if 5 <= presenthour < 12:
    print("Good morning", name)
elif 12 <= presenthour < 17:
    print("Good afternoon", name)
elif 17 <= presenthour < 21:
    print("Good evening", name)
else:
    print("Good night", name)

print("\nNamaste! Welcome to your ChatBot!")
print("You can ask me questions. Type 'bye' to exit.")

# Predefined responses
responses = {
    "hello": "Hi, how can I help you!",
    "who are you": "I am your Rule-Based AI Chatbot.",
    "how are you": "I am fine.",
    "motivate me": "Keep going! Every bug in code makes you a better developer.",
    "thank you": "Great to hear that! You're welcome.",
    "good morning": "Good morning, have a nice day.",
    "good night": "Good night, sweet dreams."
}


# FUNCTION 1: Load responses from JSON file
def loadResponses():

    if os.path.exists(FILE_NAME):

        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

                if isinstance(data, dict):
                    return data

                print("Warning: Invalid response data in JSON file.")

        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read JSON file.")

    return {}


# Load previously learned responses
responses.update(loadResponses())


# FUNCTION 2: Save responses into JSON file
def saveResponses():

    try:
        with open(FILE_NAME, "w") as file:
            json.dump(responses, file, indent=4)

    except OSError:
        print("Bot: Unable to save responses.")


# FUNCTION 3: Get response from chatbot
def getResponseOfBot(userQuestion):

    userQuestion = userQuestion.lower().strip()

    for eachkey in responses:

        pattern = r"\b" + re.escape(eachkey) + r"\b"

        if re.search(pattern, userQuestion):
            return responses[eachkey]

    return None


# MAIN CHATBOT LOOP
while True:

    userinput = input("\nPlease ask your question: ").strip()

    # Check empty input
    if userinput == "":
        print("Bot: Please enter something.")
        continue

    # Exit condition
    if userinput.lower() in ["bye", "exit", "quit"]:
        print("Bot: Goodbye!")
        break

    # Get chatbot response
    reply = getResponseOfBot(userinput)

    if reply is not None:
        print("Bot Response:", reply)

    else:
        print("Bot Response: I am not able to tell yet. I'm still learning.")

        learn = input("Would you like to teach me? (yes/no): ")

        if learn.lower().strip() == "yes":

            newresponse = input("Enter the answer: ").strip()

            if newresponse:

                print("Your answer is:", newresponse)

                confirm = input("Should I save this answer? (yes/no): ")

                if confirm.lower().strip() == "yes":

                    responses[userinput.lower().strip()] = newresponse

                    # Save new response permanently
                    saveResponses()

                    print("Bot: Thank you! Your answer has been saved.")

                else:
                    print("Bot: Okay! I have not saved this answer.")

            else:
                print("Bot: Empty answers cannot be saved.")

        else:
            print("Bot: Okay! Maybe I will learn it later.")


print("\nThank you for chatting!")
