import csv
from datetime import datetime

# Predefined categories and payment modes
CATEGORIES = ['Food', 'Transport', 'Bills', 'Shopping', 'Health', 'Education', 'Other']
MODES = ['Cash', 'UPI', 'Card', 'NetBanking']

CSV_FILE = "expenses.csv"

# Ensure CSV file exists with header
def initialize_csv():
    try:
        with open(CSV_FILE, 'r', encoding='utf-8-sig') as f:
            pass
    except FileNotFoundError:
        with open(CSV_FILE, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['date','category','description','amount','mode'])

# Add a new expense
def add_expense():
    print("\n--- Add Expense ---")
    
    # Date validation
    while True:
        date_input = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            break
        except ValueError:
            print("❌ Invalid date format. Use YYYY-MM-DD.")
    
    # Category validation (case-insensitive)
    while True:
        cat_input = input(f"Category ({', '.join(CATEGORIES)}): ").strip()
        if cat_input.lower() in [c.lower() for c in CATEGORIES]:
            category = next(c for c in CATEGORIES if c.lower() == cat_input.lower())
            break
        print("❌ Invalid category.")
    
    description = input("Description (optional): ").strip()
    
    # Amount validation
    while True:
        amount = input("Amount: ").strip()
        try:
            amount_val = float(amount)
            if amount_val > 0:
                break
            else:
                print("❌ Amount must be positive.")
        except ValueError:
            print("❌ Invalid amount. Enter a number.")
    
    # Mode validation (case-insensitive)
    while True:
        mode_input = input(f"Mode ({', '.join(MODES)}): ").strip()
        if mode_input.lower() in [m.lower() for m in MODES]:
            mode = next(m for m in MODES if m.lower() == mode_input.lower())
            break
        print("❌ Invalid payment mode.")
    
    # Append to CSV
    with open(CSV_FILE, 'a', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow([date_input, category, description, amount_val, mode])
    
    print("✅ Expense added successfully.")

# List all expenses
def list_expenses():
    try:
        with open(CSV_FILE, newline='', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            expenses = list(reader)
            if not expenses:
                print("\n--- All Expenses ---\nNo expenses recorded yet.")
                return
            
            print("\n--- All Expenses ---")
            total = 0
            for e in expenses:
                date = e.get('date','').strip()
                category = e.get('category','').strip()
                description = e.get('description','').strip()
                amount = float(e.get('amount',0))
                mode = e.get('mode','').strip()
                total += amount
                print(f"{date} | {category} | {description} | ₹{amount:.2f} | {mode}")
            print(f"\nTotal entries: {len(expenses)}, Total spent: ₹{total:.2f}")
    except FileNotFoundError:
        print("File not found!")

# Main menu
def main():
    initialize_csv()
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. List expenses")
        print("3. Exit")
        
        choice = input("Choose (1-3): ").strip()
        if choice == '1':
            add_expense()
        elif choice == '2':
            list_expenses()
        elif choice == '3':
            print("Exiting. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
