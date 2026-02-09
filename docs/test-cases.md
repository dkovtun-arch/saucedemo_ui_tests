# Test Cases (SauceDemo)

This document lists manual test cases that are covered by automated tests or planned for automation.

## TC-001 - Valid Login
**Preconditions**
- User exists: standard_user / secret_sauce

**Steps**
1. Open the login page.
2. Enter username and password.
3. Click Login.

**Expected Result**
- Products page is opened and inventory list is visible.

**Automation**
- Implemented: [tests/test_login.py](../tests/test_login.py)

## TC-002 - Locked Out User Login
**Preconditions**
- User exists: locked_out_user / secret_sauce

**Steps**
1. Open the login page.
2. Enter username and password.
3. Click Login.

**Expected Result**
- Error message is shown for locked out user.

**Automation**
- Implemented: [tests/test_login.py](../tests/test_login.py)

## TC-003 - Add Product to Cart Updates Badge
**Preconditions**
- Logged in as standard_user

**Steps**
1. Add Sauce Labs Backpack to cart.

**Expected Result**
- Cart badge shows "1".

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## TC-004 - Complete Checkout (Single Item)
**Preconditions**
- Logged in as standard_user
- One item in cart

**Steps**
1. Open cart.
2. Click Checkout.
3. Fill first name, last name, postal code.
4. Continue and Finish.

**Expected Result**
- Success message "Thank you for your order!" is shown.

**Automation**
- Implemented: [tests/test_checkout.py](../tests/test_checkout.py)

## TC-005 - Invalid Login (Empty Credentials)
**Steps**
1. Open the login page.
2. Leave username and password empty.
3. Click Login.

**Expected Result**
- Error message "Username is required" is shown.

**Automation**
- Implemented: [tests/test_login.py](../tests/test_login.py)

## TC-006 - Invalid Login (Incorrect Credentials)
**Steps**
1. Open the login page.
2. Enter incorrect username and password.
3. Click Login.

**Expected Result**
- Error message indicates invalid credentials.

**Automation**
- Implemented: [tests/test_login.py](../tests/test_login.py)

## TC-007 - Add Multiple Items to Cart
**Preconditions**
- Logged in as standard_user

**Steps**
1. Add Sauce Labs Backpack to cart.
2. Add Sauce Labs Bike Light to cart.

**Expected Result**
- Cart badge shows "2".

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## TC-008 - Remove Item from Cart
**Preconditions**
- Logged in as standard_user
- One item in cart

**Steps**
1. Open cart.
2. Remove the item.

**Expected Result**
- Cart is empty.

**Automation**
- Implemented: [tests/test_cart.py](../tests/test_cart.py)

## TC-009 - Sort Products by Price (Low to High)
**Preconditions**
- Logged in as standard_user

**Steps**
1. Select sort option "Price (low to high)".

**Expected Result**
- Products are sorted by ascending price.

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## TC-010 - Sort Products by Name (A to Z)
**Preconditions**
- Logged in as standard_user

**Steps**
1. Select sort option "Name (A to Z)".

**Expected Result**
- Products are sorted by name in ascending order.

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## TC-011 - Checkout Validation (Missing Postal Code)
**Preconditions**
- Logged in as standard_user
- One item in cart

**Steps**
1. Open cart and start checkout.
2. Fill first name and last name.
3. Leave postal code empty and continue.

**Expected Result**
- Error message "Postal Code is required" is shown.

**Automation**
- Implemented: [tests/test_checkout.py](../tests/test_checkout.py)

## TC-012 - Logout from Menu
**Preconditions**
- Logged in as standard_user

**Steps**
1. Open menu and click Logout.

**Expected Result**
- Login page is displayed.

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## Planned Test Cases
- None
