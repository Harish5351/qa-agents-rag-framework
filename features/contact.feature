Feature: Contact and About us
  Visitors send a message to the store and watch the company video.

  Background:
    Given the visitor is on the home page

  @TC-CON-001 @smoke
  Scenario: Verify that a visitor can fill in and send the contact form
    When the visitor opens the contact form
    Then the contact form asks for all details
    When the visitor sends the contact form
    Then the expected alert is shown

  @TC-CON-002 @regression @negative @assumed
  Scenario: Verify that a contact form without a message is rejected
    When the visitor opens the contact form
    And the visitor sends the contact form
    Then an error alert is shown
    And the message is not accepted

  @TC-CON-003 @regression @negative @assumed
  Scenario: Verify that a contact form with an invalid email is rejected
    When the visitor opens the contact form
    And the visitor sends the contact form
    Then an error alert is shown
    And the message is not accepted

  @TC-CON-005 @regression
  Scenario: Verify that the company video plays and stops when About us is closed
    When the visitor plays the company video
    Then the video plays
    When the visitor closes About us
    Then the video stops
