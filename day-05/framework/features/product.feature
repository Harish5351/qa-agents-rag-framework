Feature: Product
  Shoppers review a product and add it to the cart.

  @TC-PRD-001 @regression
  Scenario: Verify that the product page shows all product details
    Given the visitor is on the home page
    When the visitor opens a product
    Then the product page shows the expected details
    And the product can be added to the cart

  @TC-PRD-002 @regression
  Scenario: Verify that every listed product opens its own page
    Given the visitor is on the home page
    When the visitor opens every listed product
    Then every product page shows the correct name and price
    And every product page has a description and an image

  @TC-PRD-003 @regression @negative @assumed
  Scenario: Verify that an unknown product shows a clear message
    When the visitor opens a product that does not exist
    Then a message says that the product was not found
    And no placeholder details are shown

  @TC-PRD-004 @regression @negative @assumed
  Scenario: Verify that an unknown product cannot be added to the cart
    When the visitor opens a product that does not exist
    And the visitor adds the product to the cart if that is offered
    Then the product is not reported as added
    When the shopper opens the cart
    Then the cart is empty

  @TC-PRD-005 @smoke
  Scenario: Verify that a guest can add a product to the cart
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total

  @TC-PRD-006 @regression
  Scenario: Verify that a customer can add a product to the cart
    Given a customer is logged in
    When the shopper adds the products to the cart
    Then the expected alert is shown for every product
    When the shopper opens the cart
    Then the cart shows the expected products and total
