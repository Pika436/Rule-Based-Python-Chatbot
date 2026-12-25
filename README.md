# Rule-Based Python Chatbot 🤖

## About the Project
This is a beginner-friendly Rule-Based Chatbot developed using Python. It interacts with users, answers predefined questions and learns new responses from users.

The chatbot also saves learned responses in a JSON file so that the responses are available even after restarting the program.

## Features
- Greets users according to the current time.
- Provides predefined responses to common questions.
- Uses Regular Expressions for pattern matching.
- Handles empty user inputs.
- Allows users to teach new responses.
- Asks for confirmation before saving new responses.
- Stores learned responses permanently using JSON.

## Technologies Used
- Python
- JSON
- datetime module
- re module
- os module

## Project Structure

```text
ChatBot/
│
├── main.py
├── responses.json
├── README.md
└── .gitignore
```

## How to Run the Project

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

## How to Use
1. Enter your name.
2. The chatbot greets you according to the current time.
3. Ask questions such as:
   - Hello
   - Who are you?
   - How are you?
   - Motivate me
4. If the chatbot doesn't know an answer, you can teach it.
5. Confirm whether you want to save the new response.
6. Type `bye` to exit.

## Future Improvements
- Improve chatbot response matching.
- Add admin approval for learned responses.
- Develop a graphical user interface (GUI).

## Author
Developed as a Python learning project.