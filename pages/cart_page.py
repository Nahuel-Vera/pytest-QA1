class CartPage:

    def __init__(self, page):
        self.page = page

    def get_productos_en_carrito(self):
        return self.page.locator("[data-test='inventory-item-name']").all_text_contents()

    def remover_producto(self, producto):
        self.page.click(f"[data-test='remove-{producto}']")
    
    def verificar_badge_aparecio(self):
        return self.page.locator("[data-test='shopping-cart-badge']").count() == 1
