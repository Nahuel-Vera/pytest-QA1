import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.test_data import USUARIOS_VALIDOS, PASSWORD
from utils.helper import hacer_login
# Agregar un producto al carrito y verificar que el badge muestre 1 - Hecho
# Agregar dos productos y verificar que el badge muestre 2 - Hecho
# Agregar un producto, ir al carrito y verificar que el producto aparece en la lista
# Agregar un producto y luego removerlo, verificar que el badge desaparece


# Agregar un producto al carrito y verificar que el badge muestre 1
@pytest.mark.parametrize("username", USUARIOS_VALIDOS)
def test_check_un_producto_en_carrito(page, username):
    # Login
    hacer_login(page, username)

    # Agregar producto
    inventory = InventoryPage(page)
    inventory.agregar_producto_al_carrito("sauce-labs-backpack")
    
    # Verificar badge del carrito
    assert inventory.get_cantidad_carrito() == "1"


# Agregar dos productos y verificar que el badge muestre 2
@pytest.mark.parametrize("username", USUARIOS_VALIDOS)
def test_check_dos_productos_en_carrito(page, username):
    # Login
    hacer_login(page, username)

    # Agregar dos productos
    inventory = InventoryPage(page)
    inventory.agregar_producto_al_carrito("sauce-labs-backpack")
    inventory.agregar_producto_al_carrito("sauce-labs-bike-light")
    
    # Verificar badge del carrito
    assert inventory.get_cantidad_carrito() == "2"
    
# Agregar un producto, ir al carrito y verificar que el producto aparece en la lista
@pytest.mark.parametrize("username", USUARIOS_VALIDOS)
def test_verificacion_de_producto_en_lista_de_carrito(page, username):
    # Login
    hacer_login(page, username)

    # Agregar producto
    inventory = InventoryPage(page)
    inventory.agregar_producto_al_carrito("sauce-labs-backpack")
    inventory.ir_al_carrito()

    # Verificar que está en el carrito
    cart = CartPage(page)
    productos = cart.get_productos_en_carrito()
    assert "Sauce Labs Backpack" in productos


# Agregar un producto y luego removerlo, verificar que el badge desaparece
@pytest.mark.parametrize("username", USUARIOS_VALIDOS)
def test_agregar_y_remover_producto(page, username):
    # Login
    hacer_login(page, username)

    # Agregar producto
    inventory = InventoryPage(page)
    inventory.agregar_producto_al_carrito("sauce-labs-backpack")
    inventory.ir_al_carrito()

    # Verificar que está en el carrito
    cart = CartPage(page)
    productos = cart.get_productos_en_carrito()
    assert "Sauce Labs Backpack" in productos

    # Remover y verificar que el badge desaparece
    cart.remover_producto("sauce-labs-backpack")
    assert page.locator("[data-test='shopping-cart-badge']").count() == 0