from playwright.sync_api import sync_playwright 
import pytest

from pages.login_page import LoginPage
from utils.test_data import PASSWORD, USUARIOS_VALIDOS 



# scope="function" → reinicia el recurso antes de CADA test
# Es el más aislado. Garantiza que ningún test afecta al siguiente.
# Es el default si no especificás scope.
# @pytest.fixture(scope="function")

# scope="class" → reinicia el recurso una vez por CADA CLASE
# Todos los tests dentro de la misma clase comparten el recurso.
# Útil cuando agrupás tests relacionados en una clase.
# @pytest.fixture(scope="class")

# scope="module" → reinicia el recurso una vez por CADA ARCHIVO .py
# Todos los tests del mismo archivo comparten el recurso.
# Al pasar al siguiente archivo, se reinicia.
# @pytest.fixture(scope="module")

# scope="session" → el recurso se crea UNA SOLA VEZ para toda la corrida
# Todos los tests de todos los archivos comparten el mismo recurso.
# El más rápido pero el más riesgoso si los tests no son independientes.
# @pytest.fixture(scope="session")

@pytest.fixture(scope="function")
def browser(): 
    with sync_playwright() as p: 
        # browser = p.chromium.launch(headless=False, slow_mo=1000)
        browser = p.chromium.launch(headless=False)
        yield browser 
        browser.close() 
 
@pytest.fixture 
def page(browser): 
    page = browser.new_page() 
    yield page 
    page.close() 


