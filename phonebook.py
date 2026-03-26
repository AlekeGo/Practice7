import csv
from connect import get_connection

def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        phone VARCHAR(20)
    );
    """)
    conn.commit()
    cur.close()
    conn.close()

def insert_from_console():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO contacts (name, phone) VALUES (%s, %s)", (name, phone))
    conn.commit()
    cur.close()
    conn.close()

def insert_from_csv():
    conn = get_connection()
    cur = conn.cursor()
    with open("contacts.csv", newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            cur.execute("INSERT INTO contacts (name, phone) VALUES (%s, %s)", (row[0], row[1]))
    conn.commit()
    cur.close()
    conn.close()

def show_all():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM contacts")
    rows = cur.fetchall()
    for row in rows:
        print(row)
    cur.close()
    conn.close()

def search_by_name():
    name = input("Enter name to search: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM contacts WHERE name ILIKE %s", (f"%{name}%",))
    rows = cur.fetchall()
    for row in rows:
        print(row)
    cur.close()
    conn.close()

def search_by_phone_prefix():
    prefix = input("Enter phone prefix: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM contacts WHERE phone LIKE %s", (f"{prefix}%",))
    rows = cur.fetchall()
    for row in rows:
        print(row)
    cur.close()
    conn.close()

def update_contact():
    name = input("Enter name to update: ")
    print("What do you want to update?")
    print("1. Name")
    print("2. Phone")
    choice = input("Choose 1 or 2: ")
    conn = get_connection()
    cur = conn.cursor()
    if choice == "1":
        new_name = input("Enter new name: ")
        cur.execute("UPDATE contacts SET name=%s WHERE name=%s", (new_name, name))
    elif choice == "2":
        new_phone = input("Enter new phone: ")
        cur.execute("UPDATE contacts SET phone=%s WHERE name=%s", (new_phone, name))
    else:
        print("Invalid choice")
        cur.close()
        conn.close()
        return
    conn.commit()
    cur.close()
    conn.close()
    print("Contact updated!")

def delete_contact():
    print("Delete by:")
    print("1. Name")
    print("2. Phone")
    choice = input("Choose 1 or 2: ")
    conn = get_connection()
    cur = conn.cursor()
    if choice == "1":
        name = input("Enter name to delete: ")
        cur.execute("DELETE FROM contacts WHERE name=%s", (name,))
    elif choice == "2":
        phone = input("Enter phone to delete: ")
        cur.execute("DELETE FROM contacts WHERE phone=%s", (phone,))
    else:
        print("Invalid choice")
        cur.close()
        conn.close()
        return
    conn.commit()
    cur.close()
    conn.close()
    print("Contact deleted!")

def menu():
    create_table() 
    while True:
        print("\n1. Add contact")
        print("2. Import CSV")
        print("3. Show all")
        print("4. Search by name")
        print("5. Search by phone prefix")
        print("6. Update contact")
        print("7. Delete contact")
        print("0. Exit")

        choice = input("Choose: ")

        if choice == "1":
            insert_from_console()
        elif choice == "2":
            insert_from_csv()
        elif choice == "3":
            show_all()
        elif choice == "4":
            search_by_name()
        elif choice == "5":
            search_by_phone_prefix()
        elif choice == "6":
            update_contact()
        elif choice == "7":
            delete_contact()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()