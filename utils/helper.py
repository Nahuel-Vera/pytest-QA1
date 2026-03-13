from pages.login_page import LoginPage
from utils.test_data import PASSWORD

def hacer_login(page, username):
    login = LoginPage(page)
    login.navigate()
    login.login(username, PASSWORD)