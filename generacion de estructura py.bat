@echo off
setlocal
 
echo ==============================
echo  Inicializando proyecto QA
echo  Playwright + Python
echo ==============================
 
:: ---- CARPETAS PRINCIPALES ----
mkdir tests
mkdir tests\e2e
mkdir tests\api
mkdir pages
mkdir utils
mkdir reports
mkdir data
 
:: ---- ARCHIVOS DE TESTS ----
type nul > tests\__init__.py
type nul > tests\e2e\__init__.py
type nul > tests\e2e\test_login.py
type nul > tests\e2e\test_cart.py
type nul > tests\e2e\test_checkout.py
type nul > tests\api\__init__.py
 
:: ---- PAGE OBJECT MODEL ----
type nul > pages\__init__.py
type nul > pages\base_page.py
type nul > pages\login_page.py
type nul > pages\inventory_page.py
type nul > pages\cart_page.py
 
:: ---- UTILIDADES ----
type nul > utils\__init__.py
type nul > utils\test_data.py
 
:: ---- ARCHIVOS RAIZ ----
type nul > conftest.py
type nul > pytest.ini
type nul > requirements.txt
type nul > .gitignore
type nul > .env
type nul > README.md
 
:: ---- CONTENIDO BASE: requirements.txt ----
echo playwright>> requirements.txt
echo pytest>> requirements.txt
echo pytest-playwright>> requirements.txt
echo pytest-html>> requirements.txt
echo python-dotenv>> requirements.txt
 
:: ---- CONTENIDO BASE: pytest.ini ----
echo [pytest]>> pytest.ini
echo testpaths = tests>> pytest.ini
echo addopts = --headed --html=reports/report.html>> pytest.ini
 
:: ---- CONTENIDO BASE: .gitignore ----
echo env/>> .gitignore
echo .env>> .gitignore
echo reports/>> .gitignore
echo __pycache__/>> .gitignore
echo .pytest_cache/>> .gitignore
 
:: ---- CONTENIDO BASE: conftest.py ----
echo from playwright.sync_api import sync_playwright >> conftest.py
echo import pytest >> conftest.py
echo. >> conftest.py
echo @pytest.fixture(scope="session") >> conftest.py
echo def browser(): >> conftest.py
echo     with sync_playwright() as p: >> conftest.py
echo         browser = p.chromium.launch(headless=False) >> conftest.py
echo         yield browser >> conftest.py
echo         browser.close() >> conftest.py
echo. >> conftest.py
echo @pytest.fixture >> conftest.py
echo def page(browser): >> conftest.py
echo     page = browser.new_page() >> conftest.py
echo     yield page >> conftest.py
echo     page.close() >> conftest.py
 
echo.
echo Estructura QA creada correctamente!
echo ==============================
 
:: ---- VIRTUAL ENVIRONMENT ----
echo.
echo ==============================
echo  Generando el environment
echo ==============================
 
python -m venv env
 
echo Environment generado!
 
:: ---- INSTALAR DEPENDENCIAS ----
echo.
echo ==============================
echo  Instalando dependencias
echo ==============================
 
call env\Scripts\activate
pip install -r requirements.txt
playwright install chromium
 
echo.
echo ==============================
echo  Todo listo! Tu proyecto QA
echo  esta configurado.
echo ==============================
echo.
echo Estructura generada:
echo  tests/e2e/     - tus tests
echo  pages/         - Page Object Model
echo  utils/         - datos y helpers
echo  reports/       - resultados
echo  conftest.py    - config global
echo.
 
pause