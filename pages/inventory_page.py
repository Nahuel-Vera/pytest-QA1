class InventoryPage:

    def __init__(self, page):
        self.page = page

    def agregar_producto_al_carrito(self, producto):
        self.page.click(f"[data-test='add-to-cart-{producto}']")

    def ir_al_carrito(self):
        self.page.click("[data-test='shopping-cart-link']")

    def get_cantidad_carrito(self):
        return self.page.text_content("[data-test='shopping-cart-badge']")