def test_valid_login(login_page, products_page, standard_user):
    login_page.open()
    login_page.login(standard_user["username"], standard_user["password"])
    assert products_page.get_inventory_count() > 0


def test_locked_out_user_login(login_page, locked_out_user):
    login_page.open()
    login_page.login(locked_out_user["username"], locked_out_user["password"])
    assert "Epic sadface" in login_page.get_error_message()


def test_invalid_login_empty_credentials(login_page):
    login_page.open()
    login_page.login("", "")
    assert "Username is required" in login_page.get_error_message()


def test_invalid_login_incorrect_credentials(login_page):
    login_page.open()
    login_page.login("invalid_user", "invalid_password")
    assert "do not match" in login_page.get_error_message()
