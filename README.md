# QA Automation - Saucedemo

Práctica de QA Automation con Playwright + Python

## Cómo correr los tests

# Correr todos los tests
pytest -v

# Correr un archivo específico
pytest .\tests\e2e\test_login.py -v
pytest .\tests\e2e\test_cart.py -v

# Correr una función específica
pytest -v -k "test_check_un_producto_en_carrito"

# Correr tests que contengan una palabra en el nombre
pytest -v -k "carrito"
pytest -v -k "login"

## Reporte HTML
Se genera automáticamente en reports/report.html al correr cualquier test