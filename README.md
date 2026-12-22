# Personal Expense Tracker

## Description

A Python-based personal expense tracker that allows users to record and manage their expenses, monitor their monthly income and calculate their remaining balance. The application uses JSON to store financial data, allowing information to be saved between sessions.

## Features

- Record expenses by category, amount and date.
- View all recorded expenses.
- Validate user input and handle invalid entries.
- Prevent negative income and expense amounts.
- Save and load financial data using JSON.
- Calculate total expenses and remaining balance.
- Identify expenses recorded in December.

## Technologies Used

- Python
- JSON
- Datetime
- pytest
- Git and GitHub

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/jharris71/Personal-Expense-Tracker.git
   ```

2. Navigate to the project folder:

   ```bash
   cd Personal-Expense-Tracker
   ```

3. Install pytest:

   ```bash
   pip install pytest
   ```

4. Run the application:

   ```bash
   python Main.py
   ```

## How to Use

1. Enter your name and monthly income.
2. Select an option from the main menu.
3. Add an expense by entering its category, amount and transaction date.
4. View all previously recorded expenses.
5. Select Exit to save your information and display your financial summary.

## Testing

Automated tests are written using pytest to check key functionality within the application.

To run the tests, use:

```bash
python -m pytest -v
```

The tests cover:

- Expense creation and updating.
- Income validation.
- Adding expenses.
- Remaining balance calculations.

## Project Structure

```text
Personal-Expense-Tracker/
│
├── Main.py
├── test_main.py
├── .gitignore
└── README.md
```

## Future Improvements

- Add the ability to edit and delete expenses.
- Introduce monthly and yearly expense summaries.
- Add graphical representations of spending.
- Develop a graphical user interface (GUI).
