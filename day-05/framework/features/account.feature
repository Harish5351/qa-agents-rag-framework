Feature: Account
  Visitors create an account, log in and log out.

  @TC-ACC-001 @smoke
  Scenario: Verify that a visitor can create an account and then log in
    Given the visitor is on the home page
    When the visitor signs up with new details
    Then the expected alert is shown
    And the visitor is not logged in
    When the customer logs in with the same details
    Then the customer is logged in

  @TC-ACC-002 @regression @negative
  Scenario: Verify that a sign up without a username is rejected
    Given the visitor is on the home page
    When the visitor signs up with only a password
    Then the expected alert is shown

  @TC-ACC-003 @regression @negative
  Scenario: Verify that a sign up without a password is rejected
    Given the visitor is on the home page
    When the visitor signs up with only a username
    Then the expected alert is shown

  @TC-ACC-004 @regression @negative
  Scenario: Verify that a username that is taken is rejected
    Given a customer account exists
    When the visitor signs up with a username that is taken
    Then the expected alert is shown
    When the visitor closes the sign up form
    And the customer logs in with the correct details
    Then the customer is logged in

  @TC-ACC-005 @smoke
  Scenario: Verify that a customer can log in and stays logged in after a reload
    Given a customer account exists
    When the customer logs in with the correct details
    Then the customer is logged in
    When the home page is reloaded
    Then the customer is logged in

  @TC-ACC-006 @regression @negative
  Scenario Outline: Verify that a log in with missing details is rejected
    Given a customer account exists
    When the visitor tries to log in with <details>
    Then the expected alert is shown
    And the visitor is not logged in

    Examples:
      | details                   |
      | only a password           |
      | the correct username only |
      | no details                |

  @TC-ACC-007 @regression @negative
  Scenario: Verify that a log in with an unknown username is rejected
    Given the visitor is on the home page
    When the visitor tries to log in with an unknown username
    Then the expected alert is shown
    And the visitor is not logged in

  @TC-ACC-008 @regression @negative
  Scenario: Verify that a log in with a wrong password is rejected
    Given a customer account exists
    When the visitor tries to log in with a wrong password
    Then the expected alert is shown
    And the visitor is not logged in

  @TC-ACC-009 @regression
  Scenario Outline: Verify that the username and password are case sensitive
    Given a customer account exists
    When the visitor tries to log in with <details>
    Then an error alert is shown
    And the visitor is not logged in

    Examples:
      | details                    |
      | the username in lower case |
      | the password in lower case |

  @TC-ACC-010 @regression
  Scenario: Verify that a customer can log out
    Given a customer is logged in
    When the shopper opens the cart
    Then the customer is logged in
    When the customer logs out
    Then the home page is shown
    And the visitor is not logged in

  @TC-ACC-011 @regression @negative
  Scenario: Verify that closing the sign up form creates no account
    Given the visitor is on the home page
    When the visitor enters new details in the sign up form and closes it
    Then no alert is shown
    When the visitor tries to log in with the same details
    Then the expected alert is shown

  @TC-ACC-012 @regression @negative @assumed
  Scenario: Verify that closing the log in form does not log the customer in
    Given a customer account exists
    When the customer enters the correct details in the log in form and closes it
    Then no alert is shown
    When the home page is reloaded
    Then the visitor is not logged in

  @TC-ACC-013 @regression @negative @assumed
  Scenario: Verify that closing the order form places no order
    Given the products are in the cart
    When the shopper opens the cart
    And the shopper starts an order
    And the shopper enters the order details and closes the form
    Then no alert is shown
    And no purchase confirmation is shown
    When the shopper reloads the cart
    Then the cart shows the expected products and total

  @TC-ACC-014 @regression @negative @assumed
  Scenario: Verify that closing the contact form sends no message
    Given the visitor is on the home page
    When the visitor opens the contact form
    And the visitor enters the contact details and closes the form
    Then no alert is shown

  @TC-ACC-017 @regression @negative
  Scenario: Verify that a sign up with an empty form is rejected
    Given the visitor is on the home page
    When the visitor signs up with no details
    Then the expected alert is shown
