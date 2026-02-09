def test_complete_checkout(
    login_page, products_page, cart_page, standard_user, checkout_data
):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.go_to_cart()

    cart_page.checkout(
        checkout_data["first_name"],
        checkout_data["last_name"],
        checkout_data["postal_code"],
    )

    assert cart_page.get_complete_header() == "Thank you for your order!"


def test_checkout_missing_postal_code(
    login_page, products_page, cart_page, standard_user, checkout_data
):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.go_to_cart()

    cart_page.start_checkout()
    cart_page.fill_checkout_info(
        checkout_data["first_name"],
        checkout_data["last_name"],
        "",
    )
    cart_page.continue_checkout()

    assert "Postal Code is required" in cart_page.get_checkout_error()
