import matplotlib.pyplot as plt

def monthly_report(data, month):
    income = expense = 0.0
    categories = {}
    for r in data:
        if len(r) == 4 and r[0][:7] == month:
            amount = float(r[3])
            if r[1] == "Income":
                income += amount
            elif r[1] == "Expense":
                expense += amount
                categories[r[2]] = categories.get(r[2], 0) + amount
    print(f"\\nMONTHLY REPORT - {month}")
    if not categories and income == 0:
        print("No transactions found.")
        return
    for category, amount in sorted(categories.items()):
        print(f"{category}: Rs. {amount:.2f}")
    print(f"Total Income: Rs. {income:.2f}")
    print(f"Total Expense: Rs. {expense:.2f}")
    print(f"Balance: Rs. {income-expense:.2f}")

def show_charts(data):
    categories, months = {}, {}
    for r in data:
        if len(r) != 4:
            continue
        month, kind, category, amount = r[0][:7], r[1], r[2], float(r[3])
        if kind == "Expense":
            categories[category] = categories.get(category, 0) + amount
        months.setdefault(month, {"Income": 0, "Expense": 0})
        if kind in ("Income", "Expense"):
            months[month][kind] += amount
    if categories:
        plt.figure(figsize=(8, 5))
        plt.bar(categories.keys(), categories.values())
        plt.title("Expenses by Category")
        plt.xlabel("Category")
        plt.ylabel("Amount (Rs.)")
        plt.tight_layout()
        plt.show()
    else:
        print("No expenses to show.")
    if not months:
        print("No transactions available.")
        return
    names = sorted(months)
    plt.figure(figsize=(8, 5))
    plt.plot(names, [months[m]["Income"] for m in names], marker="o", label="Income")
    plt.plot(names, [months[m]["Expense"] for m in names], marker="o", label="Expense")
    plt.title("Income vs Expense")
    plt.xlabel("Month")
    plt.ylabel("Amount (Rs.)")
    plt.legend()
    plt.tight_layout()
    plt.show()
