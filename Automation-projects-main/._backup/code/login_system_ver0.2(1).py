import logging
logging.basicConfig(level=logging.INFO)
logging.info("=" * 30)
logging.info("===LOGIN SYSTEM TOOL===".center(35))


username = "Kalid"
password = "2345"

attempts = 0

while attempts < 3:
    login_user = input("Entrr username: ")
    login_pass = input("Enter password: ")
    if login_user == username and login_pass == password:
        logging.info("✅️ Login successful!")
        break
    else:
        logging.error("❌️ Login failed!")
        attempts += 1