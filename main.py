from datetime import date
from analysis import monthly_report, show_charts
from models import Expense, Income
from storage import save_data, read_data, write_all_data

budgets = {"Food": 3000, "Shopping": 2000, "Transport": 1500, "Education": 2000, "Other": 1000}

def add_transaction():
    print("\\n1. Expense\\n2. Income")
    choice = input("Choose type: ").strip()
    if choice not in ("1", "2"):
        print("Invalid choice.")
        return
    kind = "Expense" if choice == "1" else "Income"
    category = input("Enter category: ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return
    try:
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Enter a valid amount.")
        return
    today = str(date.today())
    obj = Expense(today, category, amount) if kind == "Expense" else Income(today, category, amount)
    obj.show()
    save_data(obj.date, kind, obj.category, obj.amount)
    print("Transaction saved successfully!")
    if kind == "Expense" and category in budgets:
        spent = sum(float(r[3]) for r in read_data() if r[1] == "Expense" and r[2].title() == category and r[0][:7] == today[:7])
        limit = budgets[category]
        print(f"Budget: Rs. {limit:.2f} | Spent: Rs. {spent:.2f}")
        print("Warning! Budget crossed!" if spent > limit else f"Budget remaining: Rs. {limit-spent:.2f}")

def view_all_transactions():
    rows = read_data()
    if not rows:
        print("No transactions found.")
        return
    print("\\nALL TRANSACTIONS")
    for i, r in enumerate(rows, 1):
        print(f"{i}. {r[0]} | {r[1]} | {r[2]} | Rs. {float(r[3]):.2f}")

def search_transactions():
    rows = read_data()
    term = input("Search by category or date: ").strip().lower()
    found = [r for r in rows if term and (term in r[0].lower() or term in r[2].lower())]
    if not found:
        print("No matching transactions found.")
    else:
        for i, r in enumerate(found, 1):
            print(f"{i}. {r[0]} | {r[1]} | {r[2]} | Rs. {float(r[3]):.2f}")

def delete_transaction():
    rows = read_data()
    if not rows:
        print("No transactions to delete.")
        return
    view_all_transactions()
    try:
        n = int(input("Enter transaction number to delete (0 to cancel): "))
    except ValueError:
        print("Enter a valid number.")
        return
    if n == 0:
        print("Deletion cancelled.")
    elif 1 <= n <= len(rows):
        removed = rows.pop(n-1)
        write_all_data(rows)
        print(f"Deleted {removed[1]} - {removed[2]}.")
    else:
        print("Invalid transaction number.")

def main():
    while True:
        print("\\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Transaction\\n2. Monthly Report\\n3. Show Charts")
        print("4. View All Transactions\\n5. Search Transactions\\n6. Delete Transaction\\n7. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            add_transaction()
        elif choice == "2":
            month = input("Enter month (YYYY-MM): ").strip()
            if len(month) == 7 and month[4] == "-" and month[:4].isdigit() and month[5:].isdigit() and 1 <= int(month[5:]) <= 12:
                monthly_report(read_data(), month)
            else:
                print("Enter month like 2026-12.")
        elif choice == "3":
            show_charts(read_data())
        elif choice == "4":
            view_all_transactions()
        elif choice == "5":
            search_transactions()
        elif choice == "6":
            delete_transaction()
        elif choice == "7":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
