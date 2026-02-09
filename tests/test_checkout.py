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


def test_checkout_missing_first_name(
    login_page, products_page, cart_page, standard_user, checkout_data
):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.go_to_cart()

    cart_page.start_checkout()
    cart_page.fill_checkout_info(
        "",
        checkout_data["last_name"],
        checkout_data["postal_code"],
    )
    cart_page.continue_checkout()

    assert "First Name is required" in cart_page.get_checkout_error()


def test_checkout_missing_last_name(
    login_page, products_page, cart_page, standard_user, checkout_data
):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.go_to_cart()

    cart_page.start_checkout()
    cart_page.fill_checkout_info(
        checkout_data["first_name"],
        "",
        checkout_data["postal_code"],
    )
    cart_page.continue_checkout()

    assert "Last Name is required" in cart_page.get_checkout_error()


def test_checkout_summary_totals(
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
        checkout_data["postal_code"],
    )
    cart_page.continue_checkout()

    item_total = cart_page.get_summary_item_total()
    tax = cart_page.get_summary_tax()
    total = cart_page.get_summary_total()
    assert round(item_total + tax, 2) == total
