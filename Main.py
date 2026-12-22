import json
import os
import datetime

#title function
def title():
    print("Expense_Tracker")


# Storing the User's Name
def get_name():
    name = input("What is your name?")
    return name


# Collecting monthly income
def get_earnings():
    while True:
        try:
            earnings = float(input("What is your monthly income? "))
            if earnings < 0:
                print("That is a negative number. please try again")
            else:
                break
        except ValueError:
            print("That is not a valid number. Please try again.")
    return earnings


#Display personal welcome message
def welcome(name, earnings):
    print(f"Welcome {name}\nyour monthly income is {earnings:.2f}")


class Expense:
    def __init__(self, category,amount, date):
        self.category = category
        self.amount = amount
        self.date = date
        
    def display_expense(self):
        print(f"{self.category}, {self.amount}, {self.date}")
        
    def display_category(self):
        print(self.category)
        
    def display_amount(self):
        print(self.amount)
        
    def display_date(self):
        print(self.date)

    def update_amount(self, new_amount):
        self.amount = new_amount


expenses = []


def add_expense():
    category = input("what is your expense category")
    while True:
        try:
            amount = float(input("how much have you spent? "))
            if amount < 0:
                print("That is a negative expense. please try again")
            else:
                break
        except ValueError:
            print("That is not a valid number. Please try again.")


    while True:
        date_user = input("What is the date of the transaction? (YYYY-MM-DD): ")
        try: 
            datetime.datetime.strptime(date_user, "%Y-%m-%d")
            break
        except ValueError:
            print("incorrect format please try again")
    expense = Expense(category, amount, date_user)
    expenses.append(expense)
    expense.display_expense()


# Start programme
def main():
    global expenses

    title()
    name = get_name()

    # Load saved information or collect new income
    if os.path.exists("expense_tracker.json"):
        with open("expense_tracker.json", "r") as file:
            tracker_data = json.load(file)

        earnings = tracker_data["earnings"]
        saved_expenses = tracker_data["expenses"]
        expenses = []
        
        for expense in saved_expenses:
            expense_object = Expense(
                expense["category"],
                expense["amount"],
                expense["date"]
            )
            expenses.append(expense_object)
    else:
        earnings = get_earnings()
        expenses = []

    welcome(name, earnings)


    while True:
        print("====EXPENSE TRACKER====")
        print("1. Add an Expense")
        print("2. View all Expenses")
        print("3. Exit")
        
        option = input("Please select an option:")
        
        if option == "1":
            add_expense()
        elif option == "2":
            if len(expenses) == 0:
                print("You have no expenses recorded yet.")
            else:
                for expense in expenses:
                    expense.display_expense()

        elif option == "3":
            print("Exit")
            break

        else:
            print("Invalid choice. Please try again")


    # Save information
    expenses_data = []

    for expense in expenses:
        expense_data = {
            "category": expense.category,
            "amount": expense.amount,
            "date": expense.date
        }
        expenses_data.append(expense_data)

    tracker_data = {
        "earnings": earnings,
        "expenses": expenses_data
    }

    with open("expense_tracker.json", "w") as file:
        json.dump(tracker_data, file)

    total_expenses = 0 

    for expense in expenses:
        total_expenses += expense.amount

    print(total_expenses)

    remaining_balance = earnings - total_expenses
    print(remaining_balance)

    print("===== FINANCIAL SUMMARY =====")
    print(f"Monthly Income: £ {earnings:.2f}")
    print(f"total expenses: £ {total_expenses:.2f}")
    print(f"remaing balance: £{remaining_balance:.2f}")


    december_total = 0

    for expense in expenses:
        date_expense = expense.date
        expense_month = date_expense[5:7]

        if expense_month == "12":
            print("This expense occurred in December")
            december_total += expense.amount
        else:
            print("This expense did not occur in December")

    print(december_total)


if __name__ == "__main__":
    main()







