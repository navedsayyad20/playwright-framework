class InventoryPage:

    def __init__(self, page):
        self.page = page

    def get_product_count(self):
        return self.page.locator(".inventory_item").count()

    def add_to_cart(self):
        self.page.locator("button:has-text('Add to cart')").first.click()

    def remove_from_cart(self):
        self.page.locator("button:has-text('Remove')").first.click()

    def get_cart_count(self):
        return self.page.locator(".shopping_cart_badge").text_content()