Feature: Checkout
  Shoppers place an order and get a confirmation.

  @TC-CHK-001 @regression
  Scenario: Verify that the order form shows the cart total and all fields
    Given the products are in the cart
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper starts an order
    Then the order form shows the cart total
    And the order form asks for all details

  @TC-CHK-002 @regression @negative
  Scenario: Verify that an order without a name is refused
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper tries to place the order
    Then the expected alert is shown
    And no purchase confirmation is shown
    When the shopper closes the order form and reloads the cart
    Then the cart shows the expected products and total

  @TC-CHK-003 @regression @negative
  Scenario: Verify that an order without a credit card is refused
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper tries to place the order
    Then the expected alert is shown
    And no purchase confirmation is shown
    When the shopper closes the order form and reloads the cart
    Then the cart shows the expected products and total

  @TC-CHK-004 @regression @negative
  Scenario: Verify that an order with an empty form is refused
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper tries to place the order
    Then the expected alert is shown
    And no purchase confirmation is shown
    When the shopper closes the order form and reloads the cart
    Then the cart shows the expected products and total

  @TC-CHK-005 @regression
  Scenario: Verify that an order with only a name and credit card is accepted
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper places the order
    Then the purchase is confirmed

  @TC-CHK-006 @smoke
  Scenario: Verify that a guest can place an order and gets a confirmation
    Given the products are in the cart
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper starts an order
    And the shopper places the order
    Then the purchase is confirmed
    And the confirmation matches the order
    When the shopper accepts the confirmation
    Then the home page is shown
    When the shopper opens the cart
    Then the cart is empty

  @TC-CHK-007 @regression
  Scenario: Verify that a customer can place an order and gets a confirmation
    Given a customer is logged in
    And the products are in the cart
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper starts an order
    And the shopper places the order
    Then the purchase is confirmed
    And the confirmation matches the order
    When the shopper accepts the confirmation
    Then the home page is shown
    When the shopper opens the cart
    Then the cart is empty

  @TC-CHK-008 @regression
  Scenario: Verify that the amount is correct for an order with two products
    Given the products are in the cart
    When the shopper opens the cart
    Then the cart shows the expected products and total
    When the shopper starts an order
    And the shopper places the order
    Then the purchase is confirmed
    And the confirmation matches the order

  @TC-CHK-009 @regression @assumed
  Scenario: Verify that the confirmation shows the date of the order
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper places the order
    Then the purchase is confirmed
    And the confirmation shows today's date

  @TC-CHK-010 @regression @negative @assumed
  Scenario: Verify that an order with an empty cart is refused
    Given the visitor is on the home page
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper tries to place the order
    Then a message is shown and the order is refused

  @TC-CHK-011 @regression @negative @assumed
  Scenario: Verify that a card number that is not a number is rejected
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper tries to place the order
    Then a message is shown and the order is refused
    And the message names the problem
    When the shopper closes the order form and reloads the cart
    Then the cart shows the expected products and total

  @TC-CHK-012 @regression @negative @assumed
  Scenario: Verify that an impossible expiry date is rejected
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper tries to place the order
    Then a message is shown and the order is refused
    And the message names the problem
    When the shopper closes the order form and reloads the cart
    Then the cart shows the expected products and total

  @TC-CHK-013 @regression @negative @assumed
  Scenario: Verify that an expiry date in the past is rejected
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper tries to place the order
    Then a message is shown and the order is refused
    And the message names the problem
    When the shopper closes the order form and reloads the cart
    Then the cart shows the expected products and total

  @TC-CHK-014 @regression @negative @assumed
  Scenario: Verify that a name made only of spaces is rejected
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper tries to place the order
    Then a message is shown and the order is refused
    And the message names the problem
    When the shopper closes the order form and reloads the cart
    Then the cart shows the expected products and total
