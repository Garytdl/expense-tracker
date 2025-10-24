import csv
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

FILENAME = "expenses.csv"

def add_expense():
    date = input("Date (YYYY-MM-DD): ") or datetime.now().strftime("$Y-%m-%d")
    category = input("Category (e.g., Food, Travel, Bills): ")
    description = input("Description: ")
    amount = float(input("Amount: "))

    with open(FILENAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, description, amount])
    print("Expense added successfully!\n")

def view_summary():
    try:
        df = pd.read_csv(FILENAME, names=["Date", "Category", "Description", "Amount"])

        if df.empty or df["Amount"].isnull().all():
            print("\nNo expenses recorded yet. \n")
            return
        
        print("\nTotal spent by category:")
        print(df.groupby("Category")["Amount"].sum())

        df.groupby("Category")["Amount"].sum().plot(kind="bar", title="Expenses by Category")
        plt.xlabel("Category")
        plt.ylabel("Total ($)")
        plt.show()

    except FileNotFoundError:
        print("No expenses recorded yet.\n")

def view_all_expenses():
    try:
        df = pd.read_csv(FILENAME, names=["Date", "Category", "Description", "Amount"])
        if df.empty:
            print("\nNo expenses recorded yet.\n")
            return
        
        print("\n==== All Expenses ====")
        for idx, row in df.iterrows():
            print(f"{idx+1}. Date: {row['Date']}, Category: {row['Category']}, "
                  f"Description: {row['Description']}, Amount: ${float(row['Amount']):.2f}")
    except FileNotFoundError:
        print("\nNo expenses recorded yet. Please add an expense first.\n")


def main():
    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. View All Expenses")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_summary()
        elif choice == "3":
            view_all_expenses()
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "":
            # Ignore accidental blank input
            continue
        else:
            print("Invalid choice, please try again.\n")

if __name__ == "__main__":
    main()
