# Basic Python ChatBot

## Overview
The **Basic Python ChatBot** is a simple rule-based chatbot built using Python.  
It can respond to a few predefined greetings and questions. The chatbot runs in the console and provides basic interactive communication with the user.

This project demonstrates the use of Python functions, loops, conditionals, and user input/output.

---

## Features
- Responds to common greetings like "hello" and "hi".  
- Answers simple questions like "how are you?".  
- Supports exiting the chat gracefully with "bye" or "exit".  
- Handles unrecognized inputs with a default response.  

---

## Technologies Used
- Python 3 (built-in input/output and conditional statements)

---

## How It Works
1. The program starts by displaying a welcome message.  
2. It enters a **loop** to continuously receive user input.  
3. For each input, the chatbot checks for:
   - Greetings (`hello` or `hi`)  
   - Common questions (`how are you?`)  
   - Exit commands (`bye` or `exit`)  
4. If the input does not match any predefined responses, the chatbot replies with a default message.  
5. The loop continues until the user types "bye" or "exit", at which point the chatbot says goodbye and the program ends.

---

## Usage

### Running the Program
1. Clone or download the repository.  
2. Open the terminal or command prompt in the project directory.  
3. Run the program with:

```bash
python ChatBot.py
