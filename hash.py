import bcrypt
import sqlite3

def setup_database():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash BLOB NOT NULL
    )
    ''')
    conn.commit()
    conn.close()

def hash_password(password: str):
    bytes_password = password.encode('utf-8')
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(bytes_password, salt)
    return hashed

def check_password(password: str, hashed_password: bytes):
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password)

setup_database()

def create_account():
    print("Create account:")
    username = input("Enter a username")
    password = input("Enter a password")

    hashed_val = hash_password(password)

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (username,password_hash) VALUES (?,?)',(username,hashed_val))
    conn.commit()
    conn.close()

def login():
    print("Login to your account:")
    username2 = input("Enter your username")
    password2 = input("Enter your password")

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT password_hash FROM users WHERE username = ?',(username2,))
    hashed_val = cursor.fetchall()[0][0]
    conn.commit()
    conn.close()

    is_correct = check_password(password2, hashed_val)
    print(f"Password Match: {is_correct}")

using = True
while using == True:
    choice = input("Create account:1 Login:2 Quit:3 ")
    if choice == "1":
        create_account()
    elif choice == "2":
        login()
    else:
        using = False
