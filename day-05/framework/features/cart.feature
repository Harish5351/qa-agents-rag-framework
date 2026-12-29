Feature: Cart
  Shoppers collect products in a cart, see the total and remove products.

  @TC-CRT-001 @smoke
  Scenario: Verify that a product in the cart shows its image, name and price
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    And every product in the cart has an image

  @TC-CRT-002 @regression
  Scenario: Verify that the total is the sum of all prices
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    And every product in the cart has an image

  @TC-CRT-003 @regression
  Scenario: Verify that the same product added twice has two rows
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total

  @TC-CRT-004 @regression
  Scenario: Verify that an empty cart shows no rows and no amount
    Given the visitor is on the home page
    When the shopper opens the cart
    Then the cart is empty

  @TC-CRT-005 @regression
  Scenario: Verify that removing a product removes only that row
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper removes a product from the cart
    Then the cart shows the remaining products and total

  @TC-CRT-006 @regression
  Scenario: Verify that removing one of two identical products keeps the other
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper removes a product from the cart
    Then the cart shows the remaining products and total

  @TC-CRT-007 @regression
  Scenario: Verify that removing the last product empties the cart
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper removes a product from the cart
    Then the cart is empty
    When the shopper reloads the cart
    Then the cart is empty

  @TC-CRT-008 @regression
  Scenario: Verify that a guest's cart survives a page reload
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper reloads the cart
    Then the cart shows the expected products and total

  @TC-CRT-009 @regression
  Scenario: Verify that a customer's cart survives a page reload
    Given a customer is logged in
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper reloads the cart
    Then the cart shows the expected products and total
    And the customer is logged in

  @TC-CRT-010 @regression
  Scenario: Verify that a customer's cart is kept after logging out and in
    Given a customer is logged in
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the customer logs out
    Then the home page is shown
    And the visitor is not logged in
    When the customer logs in with the correct details
    Then the customer is logged in
    When the shopper opens the cart
    Then the cart shows the expected products and total

  @TC-CRT-011 @regression @negative
  Scenario: Verify that a guest cannot see a customer's cart
    Given a customer is logged in
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the customer logs out
    Then the home page is shown
    And the visitor is not logged in
    When the shopper opens the cart
    Then the cart is empty

  @TC-CRT-012 @regression
  Scenario: Verify that a customer can remove a product from the cart
    Given a customer is logged in
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper removes a product from the cart
    Then the cart shows the remaining products and total
