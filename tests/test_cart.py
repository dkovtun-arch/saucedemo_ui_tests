def test_remove_item_from_cart(login_page, products_page, cart_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.go_to_cart()

    cart_page.remove_backpack()
    assert cart_page.get_items_count() == 0


def test_cart_shows_item_details(login_page, products_page, cart_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.go_to_cart()

    names = cart_page.get_item_names()
    prices = cart_page.get_item_prices()
    assert len(names) == 1
    assert "Sauce Labs Backpack" in names[0]
    assert prices[0] > 0


def test_continue_shopping_returns_to_products(
    login_page, products_page, cart_page, standard_user
):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.go_to_cart()

    cart_page.continue_shopping()
    assert products_page.get_inventory_count() > 0
