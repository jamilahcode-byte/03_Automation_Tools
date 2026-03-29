import logging
logging.basicConfig(level=logging.INFO)

username = "Kalid"
password = "2345"

login_user = input("Entrr username: ")
login_pass = input("Enter password: ")

if login_user == username and login_pass == password:
    logging.info("Login successful!")
else:
    logging.error("Login failed!")