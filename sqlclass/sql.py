
import sqlite3

# Connect to database
conn = sqlite3.connect("example.db")
cursor = conn.cursor()

# Create table if it does not exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
""")

# Get existing columns
cursor.execute("PRAGMA table_info(users)")
columns = [column[1] for column in cursor.fetchall()]

# Add address column if missing
if "address" not in columns:
    cursor.execute("ALTER TABLE users ADD COLUMN address TEXT")

# Add email column if missing
if "email" not in columns:
    cursor.execute("ALTER TABLE users ADD COLUMN email TEXT")

# Add phone column if missing
if "phone" not in columns:
    cursor.execute("ALTER TABLE users ADD COLUMN phone TEXT")

# Make email unique
cursor.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS
    unique_email ON users(email)
""")

# User information
users = [
    ("Mia Chen", "Albany, Auckland", "mia@example.com", "0211234567"),
    ("Noah Patel", "Takapuna, Auckland", "noah@example.com", "0212345678"),
    ("Ava Wilson", "Glenfield, Auckland", "ava@example.com", "0213456789"),
    ("Leo Martin", "Browns Bay, Auckland", "leo@example.com", "0214567890"),
]

# Insert users
cursor.executemany("""
    INSERT INTO users (name, address, email, phone)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(email) DO NOTHING
""", users)

# Save changes
conn.commit()

# Display users
cursor.execute("""
    SELECT name, email, phone
    FROM users
    ORDER BY id
""")

for row in cursor.fetchall():
    print(row)

# Close connection
conn.close()


sql = "SELECT * FROM users WHERE name='Noah Patel"
cursor.execute(sql)
result = cursor.fetchall()
