# Stock Portfolio Manager

## Overview
The **Stock Portfolio Manager** is a simple Python console application that allows users to track and manage their stock investments. Users can input stock symbols and quantities, calculate individual and total investment values, and optionally save their portfolio summary to a text file.  

This project demonstrates the use of Python dictionaries, loops, input validation, arithmetic operations, and file handling — key concepts for backend development.

---

## Features
- Displays available stocks with predefined prices.  
- Allows the user to enter multiple stocks and quantities in a single session.  
- Validates user input to ensure only positive integers are accepted for quantities.  
- Calculates and displays the total investment value of the portfolio.  
- Optionally saves the portfolio summary to a text file for future reference.  
- Provides a clear and organized console output for better user experience.

---

## Technologies Used
- Python 3  
- Core Python libraries: `built-in file handling` (for optional saving)

---

## How It Works
1. The program starts with a **predefined dictionary of stock symbols and prices**.  
2. Users are prompted to **enter a stock symbol**.  
3. The program validates whether the stock symbol exists.  
   - If not, the user is asked to enter a valid symbol.  
4. If the stock symbol exists, the user is prompted to **enter the quantity of shares**.  
5. The program calculates the **value of the entered stock** (`price * quantity`) and adds it to the **total investment**.  
6. The user can repeat steps 2–5 to add multiple stocks.  
7. After finishing, the user can **choose to save the portfolio summary to a text file**.  
8. The program displays a **detailed summary of all stocks entered** along with the total investment and exits.

---

## Usage

### Running the Program
1. Clone or download the repository.  
2. Open the terminal or command prompt in the project directory.  
3. Run the program with:

```bash
python Stock_portfolio_tracker.py
