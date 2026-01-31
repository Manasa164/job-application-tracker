from database import create_table, connect_db

def add_application():
    company = input("Company Name: ")
    role = input("Role: ")
    status = input("Status (Applied/Interview/Rejected/Selected): ")
    date = input("Applied Date (YYYY-MM-DD): ")
    notes = input("Notes (optional): ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO job_applications 
    (company_name, role, status, applied_date, notes)
    VALUES (?, ?, ?, ?, ?)
    """, (company, role, status, date, notes))

    conn.commit()
    conn.close()
    print("✅ Job application added successfully.\n")

def view_applications():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM job_applications")
    rows = cursor.fetchall()

    if not rows:
        print("No applications found.\n")
    else:
        for row in rows:
            print(row)
        print()

    conn.close()

def update_status():
    job_id = input("Enter Application ID: ")
    new_status = input("New Status: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE job_applications
    SET status = ?
    WHERE id = ?
    """, (new_status, job_id))

    conn.commit()
    conn.close()
    print("🔄 Status updated.\n")

def delete_application():
    job_id = input("Enter Application ID to delete: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM job_applications WHERE id = ?", (job_id,))
    conn.commit()
    conn.close()
    print("🗑 Application deleted.\n")

def menu():
    create_table()

    while True:
        print("==== Job Application Tracker ====")
        print("1. Add Application")
        print("2. View Applications")
        print("3. Update Status")
        print("4. Delete Application")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_application()
        elif choice == "2":
            view_applications()
        elif choice == "3":
            update_status()
        elif choice == "4":
            delete_application()
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    menu()
