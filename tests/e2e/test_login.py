import pytest
from pages.login_page import LoginPage
from utils.test_data import USUARIOS_VALIDOS, PASSWORD, USUARIOS_BLOQUEADOS

@pytest.mark.parametrize("username", USUARIOS_VALIDOS)
def test_login_usuarios_validos(page, username):
    login = LoginPage(page)
    login.navigate()
    login.login(username, PASSWORD)
    assert page.url == "https://www.saucedemo.com/inventory.html"

@pytest.mark.parametrize("username", USUARIOS_BLOQUEADOS)
def test_login_usuario_bloqueado(page, username):
    login = LoginPage(page)
    login.navigate()
    login.login(username, PASSWORD)
    error = login.get_error_message()
    assert "locked out" in error


def test_login_fallido(page):
    login = LoginPage(page)
    login.navigate()
    login.login("usuario_malo", "clave_mala")
    error = login.get_error_message()
    assert "Username and password do not match" in error

