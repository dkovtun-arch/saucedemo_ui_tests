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

## TC-013 - Invalid Login (Missing Username)
**Steps**
1. Open the login page.
2. Leave username empty and enter a password.
3. Click Login.

**Expected Result**
- Error message "Username is required" is shown.

**Automation**
- Implemented: [tests/test_login.py](../tests/test_login.py)

## TC-014 - Invalid Login (Missing Password)
**Steps**
1. Open the login page.
2. Enter username and leave password empty.
3. Click Login.

**Expected Result**
- Error message "Password is required" is shown.

**Automation**
- Implemented: [tests/test_login.py](../tests/test_login.py)

## TC-015 - Login Page Title
**Steps**
1. Open the login page.

**Expected Result**
- Page title is "Swag Labs".

**Automation**
- Implemented: [tests/test_login.py](../tests/test_login.py)

## TC-016 - Sort Products by Price (High to Low)
**Preconditions**
- Logged in as standard_user

**Steps**
1. Select sort option "Price (high to low)".

**Expected Result**
- Products are sorted by descending price.

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## TC-017 - Sort Products by Name (Z to A)
**Preconditions**
- Logged in as standard_user

**Steps**
1. Select sort option "Name (Z to A)".

**Expected Result**
- Products are sorted by name in descending order.

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## TC-018 - Remove Item from Products Page
**Preconditions**
- Logged in as standard_user
- One item added to cart

**Steps**
1. Remove item from products page.

**Expected Result**
- Cart badge shows "0".

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## TC-019 - Open Product Details
**Preconditions**
- Logged in as standard_user

**Steps**
1. Open first product details.
2. Verify name and price are shown.
3. Return back to products.

**Expected Result**
- Product details page shows name and price.
- Products page is displayed after return.

**Automation**
- Implemented: [tests/test_products.py](../tests/test_products.py)

## TC-020 - Cart Shows Item Details
**Preconditions**
- Logged in as standard_user
- One item in cart

**Steps**
1. Open cart.
2. Verify item name and price.

**Expected Result**
- Item name and price are visible.

**Automation**
- Implemented: [tests/test_cart.py](../tests/test_cart.py)

## TC-021 - Continue Shopping from Cart
**Preconditions**
- Logged in as standard_user
- One item in cart

**Steps**
1. Open cart.
2. Click Continue Shopping.

**Expected Result**
- Products list is visible.

**Automation**
- Implemented: [tests/test_cart.py](../tests/test_cart.py)

## TC-022 - Checkout Validation (Missing First Name)
**Preconditions**
- Logged in as standard_user
- One item in cart

**Steps**
1. Start checkout.
2. Leave first name empty and continue.

**Expected Result**
- Error message "First Name is required" is shown.

**Automation**
- Implemented: [tests/test_checkout.py](../tests/test_checkout.py)

## TC-023 - Checkout Validation (Missing Last Name)
**Preconditions**
- Logged in as standard_user
- One item in cart

**Steps**
1. Start checkout.
2. Leave last name empty and continue.

**Expected Result**
- Error message "Last Name is required" is shown.

**Automation**
- Implemented: [tests/test_checkout.py](../tests/test_checkout.py)

## TC-024 - Checkout Summary Totals
**Preconditions**
- Logged in as standard_user
- One item in cart

**Steps**
1. Start checkout and continue to overview.
2. Verify item total + tax equals total.

**Expected Result**
- Summary totals are consistent.

**Automation**
- Implemented: [tests/test_checkout.py](../tests/test_checkout.py)

## Planned Test Cases
- None
