def categorize_dict(amount, category, expense_dict):
    if category in expense_dict:
        expense_dict[category].append(amount)
    else:
        print("Category not in list")

def dispaly_expense(expense_dict):
    print("Expence Summary:")
    total = 0
    for category, expense in expense_dict.items():
        category_total = sum(expense)
        print(f"{category} = ₹{category_total}")
        total+=category_total
    print(f"Total Expenses: ₹{total}")

expense_category = {"Food":[], "Transport":[], "Rent":[], "Bills": [], "Other":[]}

print("Welcome to the Expense Categorizer!\nEnter 'done' to finish.\n")


while True:
    amount = input("Enter expense amount: ")
    if amount.lower()=="done":
        break
    category = input("Enter the category of the Expense: ")
    try:
        categorize_dict(float(amount), category.title(), expense_category)
    except:
        print("Enter a valid amount.")
 
dispaly_expense(expense_category)
        
                        
                        