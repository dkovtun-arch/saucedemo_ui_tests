def test_add_to_cart_updates_badge(login_page, products_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    assert products_page.get_cart_badge_value() == "1"


def test_add_multiple_items_updates_badge(login_page, products_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.add_bike_light_to_cart()
    assert products_page.get_cart_badge_value() == "2"


def test_sort_products_by_price_low_to_high(login_page, products_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.sort_by("lohi")
    prices = products_page.get_inventory_prices()
    assert prices == sorted(prices)


def test_sort_products_by_name_a_to_z(login_page, products_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.sort_by("az")
    names = products_page.get_inventory_names()
    assert names == sorted(names)


def test_sort_products_by_price_high_to_low(login_page, products_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.sort_by("hilo")
    prices = products_page.get_inventory_prices()
    assert prices == sorted(prices, reverse=True)


def test_sort_products_by_name_z_to_a(login_page, products_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.sort_by("za")
    names = products_page.get_inventory_names()
    assert names == sorted(names, reverse=True)


def test_logout_from_menu(login_page, products_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.logout()
    assert login_page.is_login_button_visible() is True


def test_remove_item_from_products_updates_badge(
    login_page, products_page, standard_user
):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.add_backpack_to_cart()
    products_page.remove_backpack_from_cart()
    assert products_page.get_cart_badge_value() == "0"


def test_open_product_details(
    login_page, products_page, product_details_page, standard_user
):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])

    products_page.open_first_item_details()
    assert product_details_page.get_name() != ""
    assert product_details_page.get_price().startswith("$")
    product_details_page.back_to_products()
    assert products_page.get_inventory_count() > 0
