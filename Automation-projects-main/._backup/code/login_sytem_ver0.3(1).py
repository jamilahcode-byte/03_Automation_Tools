import logging
logging.basicConfig(level=logging.INFO)
logging.info("=" * 30)
logging.info("===LOGIN SYSTEM TOOL===".center(35))

username = "Kalid"
password = "2345"


def login_input():
    login_user = input("Entrr username: ")
    login_pass = input("Enter password: ")
    return login_user, login_pass

    
def login_check(login_user, login_pass):
    if login_user == username and login_pass == password:
        logging.info("✅️ Login successful!")
        return 0
    else:
        logging.error("❌️ Login failed!")
        


def main():
    attempts = 0
    while attempts < 3:
        
       name, password = login_input()
       result = login_check(name, password)
       if result == 0:
           break
       else:
           attempts += 1
main()       
        
    