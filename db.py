import pymysql
from file_handler import save_to_json
def connect_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="admin321",
        database="finance_app"
    )
def signup(username, password):
    db = connect_db()
    cursor = db.cursor()

    try:

        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        db.commit()               # Save changes
        print("✅ Signup successful!")

    except pymysql.err.IntegrityError:
        print("⚠️ Username already exists!")

    db.close()
def login(username, password):
    db = connect_db()
    cursor = db.cursor()

    query = "SELECT id FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()

    cursor.close()
    db.close()

    if result:
        return result[0]  # Return user_id
    else:
        return None
def add_transaction(user_id, date, description, amount, tx_type, category):
    db = connect_db()
    cursor = db.cursor()

    query = """
        INSERT INTO transactions (user_id, date, description, amount, type, category)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    values = (user_id, date, description, amount, tx_type, category)

    try:
        cursor.execute(query, values)
        db.commit()
        print("✅ Transaction added successfully!")
    except Exception as e:
        print("❌ Failed to add transaction:", e)
    finally:
        cursor.close()
        db.close()
def view_transaction(user_id):
    db = connect_db()
    cursor = db.cursor()

    filter_choice = input("Filter by: 1. Category, 2. Date, 3. No filter: ")

    if filter_choice == "1":
        category = input("Enter category to filter: ").strip()
        query = """
            SELECT date, description, amount, type, category
            FROM transactions
            WHERE user_id = %s AND category = %s
            ORDER BY date DESC
        """
        cursor.execute(query, (user_id, category))

    elif filter_choice == "2":
        date = input("Enter date to filter (YYYY-MM-DD): ").strip()
        query = """
            SELECT date, description, amount, type, category
            FROM transactions
            WHERE user_id = %s AND date = %s
            ORDER BY date DESC
        """
        cursor.execute(query, (user_id, date))

    else:
        query = """
            SELECT date, description, amount, type, category
            FROM transactions
            WHERE user_id = %s
            ORDER BY date DESC
        """
        cursor.execute(query, (user_id,))

    # ✅ Fetch and print
    results = cursor.fetchall()
    if results:
        for row in results:
            date, description, amount, tx_type, category = row
            print(f"{date} | {tx_type} | Rs.{amount} | {category} | {description}")
    else:
        print("No transactions found.")

    cursor.close()
    db.close()
def generate_summary(user_id):
    db = connect_db()
    cursor = db.cursor()

    # Get total income
    cursor.execute(
        "SELECT SUM(amount) FROM transactions WHERE user_id = %s AND type = 'income'",
        (user_id,)
    )
    income = cursor.fetchone()[0] or 0

    # Get total expenses
    cursor.execute(
        "SELECT SUM(amount) FROM transactions WHERE user_id = %s AND type = 'expense'",
        (user_id,)
    )
    expenses = cursor.fetchone()[0] or 0

    # Calculate balance
    balance = income - expenses

    print("\n📊 Financial Summary:")
    print(f"Total Income:     Rs.{income}")
    print(f"Total Expenses:   Rs.{expenses}")
    print(f"Net Balance:      Rs.{balance}")

    cursor.close()
    db.close()
transaction = {
    "user_id": "user_id",
    "date": "date",
    "description": "description",
    "amount": "amount",
    "type": "tx_type",
    "category": "category"
}
save_to_json(transaction)



