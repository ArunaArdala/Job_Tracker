import sqlite3

class JobApplicationTracker:
    def __init__(self):
        self.conn = sqlite3.connect("jobs.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                date TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def add_application(self):
        company = input("Enter company name: ")
        role = input("Enter job role: ")
        date = input("Enter application date (DD-MM-YYYY): ")
        status = input("Enter status (Applied/Interview/Rejected/Offer): ")

        self.cursor.execute(
            "INSERT INTO jobs (company, role, date, status) VALUES (?, ?, ?, ?)",
            (company, role, date, status)
        )
        self.conn.commit()
        print("✅ Job application added successfully.")

    def view_applications(self):
        self.cursor.execute("SELECT * FROM jobs")
        rows = self.cursor.fetchall()

        if not rows:
            print("❌ No job applications found.")
            return

        print("\nID | Company | Role | Date | Status")
        print("-" * 50)
        for row in rows:
            print(row)

    def update_status(self):
        job_id = input("Enter Job ID to update: ")
        new_status = input("Enter new status: ")

        self.cursor.execute(
            "UPDATE jobs SET status = ? WHERE id = ?",
            (new_status, job_id)
        )
        self.conn.commit()
        print("✅ Status updated successfully.")

    def delete_application(self):
        job_id = input("Enter Job ID to delete: ")

        self.cursor.execute(
            "DELETE FROM jobs WHERE id = ?",
            (job_id,)
        )
        self.conn.commit()
        print("🗑️ Job application deleted.")

    def close(self):
        self.conn.close()


def main():
    tracker = JobApplicationTracker()

    while True:
        print("\n--- Job Application Tracker ---")
        print("1. Add Job Application")
        print("2. View Applications")
        print("3. Update Status")
        print("4. Delete Application")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                tracker.add_application()
            elif choice == "2":
                tracker.view_applications()
            elif choice == "3":
                tracker.update_status()
            elif choice == "4":
                tracker.delete_application()
            elif choice == "5":
                tracker.close()
                print("👋 Exiting application.")
                break
            else:
                print("❌ Invalid choice. Try again.")
        except Exception as e:
            print("⚠️ Error:", e)


if __name__ == "__main__":
    main()
