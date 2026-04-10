from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_inventory(page):
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(page)

    # Verify products
    assert inventory.get_product_count() > 0

    # Add to cart
    inventory.add_to_cart()
    assert inventory.get_cart_count() == "1"

    # Remove from cart
    inventory.remove_from_cart()