# Stock Portfolio Tracker

A beginner-friendly Python console project created for the CodeAlpha Python Programming Internship.

## Features

- Uses manually defined stock prices
- Accepts stock names and quantities
- Supports multiple stocks
- Handles duplicate stock entries
- Validates stock names and quantities
- Calculates investment for each stock
- Calculates the grand total
- Displays a formatted portfolio summary
- Saves results to `portfolio.csv`

## Hardcoded Stock Prices

```python
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
}
```

These prices are fixed examples and do not come from live stock APIs.

## Project Structure

```text
Stock Portfolio Tracker/
├── stock_tracker.py
├── portfolio.csv
└── README.md
```

## Requirements

- Python 3
- Terminal or command prompt

## How to Run

```bash
cd "Stock Portfolio Tracker"
python stock_tracker.py
```

## Sample Input

```text
Enter stock name: aapl
Enter quantity: 3
Add another stock? yes
Enter stock name: msft
Enter quantity: 2
Add another stock? no
```

## Sample Output

```text
====================================================
PORTFOLIO SUMMARY
====================================================
Stock       Quantity    Price       Investment
----------------------------------------------------
AAPL        3           $180.00     $540.00
MSFT        2           $400.00     $800.00
----------------------------------------------------
Grand Total Investment: $1340.00
====================================================
Portfolio saved successfully in portfolio.csv
```

## Code Explanation

### 1. Hardcoded Dictionary

`STOCK_PRICES` stores stock symbols and manually selected prices. A Python dictionary provides quick lookup using a stock name as the key.

### 2. Collecting User Input

The program uses `input()` to collect a stock symbol and quantity. Stock symbols are converted to uppercase so lower-case input is accepted.

### 3. Stock Validation

The program checks whether the entered symbol exists in `STOCK_PRICES`. Invalid symbols display an error and ask again.

### 4. Quantity Validation

`get_quantity()` converts input to an integer and verifies that it is greater than zero. A `try-except` block catches non-numeric input.

### 5. Multiple Stocks

A `while` loop continues until the user chooses not to add another stock.

### 6. Duplicate Stocks

If the user enters the same stock more than once, quantities are added together.

### 7. Investment Calculation

For each stock:

```text
investment = stock price × quantity
```

The grand total is calculated by adding all stock investments.

### 8. CSV File Handling

The portfolio is saved using Python's file-handling features. `open()` creates or overwrites `portfolio.csv`, and `file.write()` writes the summary.

## Technical Concepts Used

- Dictionaries
- Lists and strings
- `input()` and `print()`
- `while` and `for` loops
- `if-else` conditions
- Arithmetic operations
- `try-except` error handling
- CSV-style file handling
- Functions

## GitHub Upload Instructions

```bash
cd "Stock Portfolio Tracker"
git init
git add .
git commit -m "Create Stock Portfolio Tracker"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Stock-Portfolio-Tracker.git
git push -u origin main
```

Create a public repository named `Stock-Portfolio-Tracker` on GitHub before running the remote commands.

## LinkedIn Project Description

**Stock Portfolio Tracker – Python Project**

I created a beginner-friendly Stock Portfolio Tracker using Python for my CodeAlpha internship. The application accepts stock symbols and quantities, validates user input, calculates individual and total investments, supports multiple stock entries, and saves the result to a CSV file.

Technical concepts used: Python dictionaries, loops, conditional statements, arithmetic operations, input/output, validation, functions, and file handling. Stock prices are manually defined, and no live market API is used.

#Python #CodeAlpha #Internship #StockPortfolio #Programming #Project
