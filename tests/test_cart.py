def test_remove_item_from_cart(login_page, products_page, cart_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.go_to_cart()

    cart_page.remove_backpack()
    assert cart_page.get_items_count() == 0
