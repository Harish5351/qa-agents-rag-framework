Feature: Home and catalogue
  Shoppers browse the product list, the banner and the main menu.

  Background:
    Given the visitor is on the home page

  @TC-HOM-001 @regression
  Scenario: Verify that the categories are shown in the correct order
    Then the categories are shown in the expected order

  @TC-HOM-002 @smoke
  Scenario: Verify that the first page lists 9 products with their details
    Then the list shows the expected products and prices
    And every listed product has a description and an image

  @TC-HOM-003 @regression
  Scenario: Verify that Phones lists only the 7 phones
    When the visitor chooses a category
    Then only the expected products are listed

  @TC-HOM-004 @regression
  Scenario: Verify that Laptops lists only the 6 laptops
    When the visitor chooses a category
    Then only the expected products are listed

  @TC-HOM-005 @regression
  Scenario: Verify that Monitors lists only the 2 monitors
    When the visitor chooses a category
    Then only the expected products are listed

  @TC-HOM-006 @regression
  Scenario: Verify that the CATEGORIES heading shows the full list again
    When the visitor chooses a category
    And the visitor chooses the categories heading
    Then only the expected products are listed

  @TC-HOM-007 @regression
  Scenario: Verify that Next lists the other 6 products
    When the visitor goes to the next page of products
    Then only the expected products are listed

  @TC-HOM-008 @regression
  Scenario: Verify that Next is not offered on the last page
    Then the next page is offered
    When the visitor goes to the next page of products
    Then only the expected products are listed
    And the next page is not offered

  @TC-HOM-009 @regression @assumed
  Scenario: Verify that Previous returns to the first page of products
    When the visitor goes to the next page of products
    And the visitor goes to the previous page of products
    Then only the expected products are listed

  @TC-HOM-010 @regression @assumed
  Scenario: Verify that the first page has no previous page
    When the visitor uses the previous page option if it is offered
    Then only the expected products are listed

  @TC-HOM-011 @regression @negative @assumed
  Scenario Outline: Verify that paging in a category lists only that category
    When the visitor chooses "<category>" and then every paging option
    Then only "<category>" products were listed

    Examples:
      | category |
      | Phones   |
      | Laptops  |
      | Monitors |

  @TC-HOM-012 @regression
  Scenario: Verify that the banner has 3 slides
    Then the banner has the expected slides and every image loads

  @TC-HOM-013 @regression
  Scenario: Verify that the banner moves by itself
    When the visitor watches the banner
    Then the banner moves to another slide by itself

  @TC-HOM-014 @regression
  Scenario: Verify that the arrows move the banner
    When the visitor chooses the next arrow of the banner
    Then the following slide is shown
    When the visitor chooses the previous arrow of the banner
    Then the first noted slide is shown again

  @TC-HOM-015 @regression
  Scenario: Verify that the indicators open the matching slide
    When the visitor chooses banner indicator 3
    Then banner slide 3 is shown
    When the visitor chooses banner indicator 1
    Then banner slide 1 is shown

  @TC-HOM-016 @regression
  Scenario Outline: Verify that a guest sees the guest menu on every page
    When the visitor goes to the <page> page
    Then the main menu offers only the expected items

    Examples:
      | page    |
      | home    |
      | product |
      | cart    |

  @TC-HOM-017 @regression
  Scenario Outline: Verify that a customer sees the customer menu on every page
    Given a customer is logged in
    When the customer goes to the <page> page
    Then the customer is logged in
    And the main menu offers only the expected items

    Examples:
      | page    |
      | home    |
      | product |
      | cart    |
