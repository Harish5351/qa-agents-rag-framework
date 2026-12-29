# Test cases: Account

Stories: [account.md](../Stories/account.md). Requirements: [BRD.md](../BRD.md).

- **Basis:** "Observed" cases check what the site was seen to do. "Assumed" cases check expected behaviour that the business has not confirmed, so a failure may lead to a decision, not a defect.
- **Expected result:** the numbers match the step numbers.
- **Independence:** each case sets up its own data. Start with a new private browser window, and use only made-up details.

## Summary

| ID | Title | Story | Criteria | Priority | Type | Basis |
|---|---|---|---|---|---|---|
| [TC-ACC-001](#tc-acc-001-verify-that-a-visitor-can-create-an-account-and-then-log-in) | Verify that a visitor can create an account and then log in | US-020 | 1, 2 | High | Positive | Observed |
| [TC-ACC-002](#tc-acc-002-verify-that-a-sign-up-without-a-username-is-rejected) | Verify that a sign up without a username is rejected | US-021 | 1 | High | Negative | Observed |
| [TC-ACC-003](#tc-acc-003-verify-that-a-sign-up-without-a-password-is-rejected) | Verify that a sign up without a password is rejected | US-021 | 2 | High | Negative | Observed |
| [TC-ACC-004](#tc-acc-004-verify-that-a-username-that-is-taken-is-rejected) | Verify that a username that is taken is rejected | US-021 | 3 | High | Negative | Observed |
| [TC-ACC-005](#tc-acc-005-verify-that-a-customer-can-log-in-and-stays-logged-in-after-a-reload) | Verify that a customer can log in and stays logged in after a reload | US-022 | 1, 2 | High | Positive | Observed |
| [TC-ACC-006](#tc-acc-006-verify-that-a-log-in-with-missing-details-is-rejected) | Verify that a log in with missing details is rejected | US-023 | 1 | High | Negative | Observed |
| [TC-ACC-007](#tc-acc-007-verify-that-a-log-in-with-an-unknown-username-is-rejected) | Verify that a log in with an unknown username is rejected | US-023 | 2 | High | Negative | Observed |
| [TC-ACC-008](#tc-acc-008-verify-that-a-log-in-with-a-wrong-password-is-rejected) | Verify that a log in with a wrong password is rejected | US-023 | 3 | High | Negative | Observed |
| [TC-ACC-009](#tc-acc-009-verify-that-the-username-and-password-are-case-sensitive) | Verify that the username and password are case sensitive | US-023 | 4 | High | Boundary | Observed |
| [TC-ACC-010](#tc-acc-010-verify-that-a-customer-can-log-out) | Verify that a customer can log out | US-024 | 1, 2 | High | Positive | Observed |
| [TC-ACC-011](#tc-acc-011-verify-that-closing-the-sign-up-form-creates-no-account) | Verify that closing the sign up form creates no account | US-025 | 1 | Medium | Negative | Observed |
| [TC-ACC-012](#tc-acc-012-verify-that-closing-the-log-in-form-does-not-log-the-customer-in) | Verify that closing the log in form does not log the customer in | US-025 | 2 | Medium | Negative | Assumed |
| [TC-ACC-013](#tc-acc-013-verify-that-closing-the-order-form-places-no-order) | Verify that closing the order form places no order | US-025 | 3 | Medium | Negative | Assumed |
| [TC-ACC-014](#tc-acc-014-verify-that-closing-the-contact-form-sends-no-message) | Verify that closing the contact form sends no message | US-025 | 4 | Medium | Negative | Assumed |
| [TC-ACC-015](#tc-acc-015-verify-that-a-password-below-the-minimum-standard-is-rejected) | Verify that a password below the minimum standard is rejected | US-026 | 1 | Medium | Negative | Assumed |
| [TC-ACC-016](#tc-acc-016-verify-that-a-password-that-just-meets-the-minimum-standard-is-accepted) | Verify that a password that just meets the minimum standard is accepted | US-026 | 2 | Medium | Boundary | Assumed |
| [TC-ACC-017](#tc-acc-017-verify-that-a-sign-up-with-an-empty-form-is-rejected) | Verify that a sign up with an empty form is rejected | US-021 | 1, 2 | High | Negative | Observed |

## Test data

| Item | Value |
|---|---|
| New username | QaUser_ followed by the date and time, such as QaUser_20261224_1930. Use a new one for each case |
| Password | The value of `TEST_PASSWORD` in `.env` (made up, never a real password) |
| Unknown username | NoUser_ followed by the date and time |

Accounts stay on the shared demo site, and the BRD describes no way to delete them.

## Test cases

### TC-ACC-001: Verify that a visitor can create an account and then log in

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-001 |
| **Title** | Verify that a visitor can create an account and then log in |
| **Prerequisite** | Not logged in |
| **Description** | Checks sign up with new details, and that the new account works. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Sign up, and enter a new username and the password<br>3. Submit the form<br>4. Close the message and look at the main menu<br>5. Log in with the new details |
| **Expected result** | 1. The home page opens<br>2. The details are entered<br>3. "Sign up successful." is shown<br>4. Log in is still offered, and no username is shown<br>5. "Welcome" is shown with the new username |

### TC-ACC-002: Verify that a sign up without a username is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-002 |
| **Title** | Verify that a sign up without a username is rejected |
| **Prerequisite** | Not logged in |
| **Description** | Checks that the username is required. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Sign up, and enter only the password<br>3. Submit the form |
| **Expected result** | 1. The home page opens<br>2. The username is empty<br>3. "Please fill out Username and Password." is shown |

### TC-ACC-003: Verify that a sign up without a password is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-003 |
| **Title** | Verify that a sign up without a password is rejected |
| **Prerequisite** | Not logged in |
| **Description** | Checks that the password is required. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Sign up, and enter only a new username<br>3. Submit the form |
| **Expected result** | 1. The home page opens<br>2. The password is empty<br>3. "Please fill out Username and Password." is shown |

### TC-ACC-004: Verify that a username that is taken is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-004 |
| **Title** | Verify that a username that is taken is rejected |
| **Prerequisite** | A customer account created for this test (username and password noted). Not logged in |
| **Description** | Checks that two accounts cannot have the same username. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Sign up, and enter the username of the existing account and a different password<br>3. Submit the form<br>4. Close the form and log in with the original password |
| **Expected result** | 1. The home page opens<br>2. The details are entered<br>3. "This user already exist." is shown<br>4. The customer is logged in, so the existing account is unchanged |

### TC-ACC-005: Verify that a customer can log in and stays logged in after a reload

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-005 |
| **Title** | Verify that a customer can log in and stays logged in after a reload |
| **Prerequisite** | A customer account created for this test (username and password noted). Not logged in |
| **Description** | Checks log in with the correct details, and the page after a reload. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Log in, enter the correct username and password, and submit<br>3. Reload the page |
| **Expected result** | 1. The home page opens<br>2. "Welcome" is shown with the username<br>3. "Welcome" is still shown with the username |

### TC-ACC-006: Verify that a log in with missing details is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-006 |
| **Title** | Verify that a log in with missing details is rejected |
| **Prerequisite** | A customer account created for this test (username and password noted). Not logged in |
| **Description** | Checks log in without a username, without a password, and without both. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Log in, enter only the password, and submit<br>3. Close the message, enter only the username, and submit<br>4. Close the message, leave both fields empty, and submit |
| **Expected result** | 1. The home page opens<br>2. "Please fill out Username and Password." is shown<br>3. "Please fill out Username and Password." is shown<br>4. "Please fill out Username and Password." is shown |

### TC-ACC-007: Verify that a log in with an unknown username is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-007 |
| **Title** | Verify that a log in with an unknown username is rejected |
| **Prerequisite** | Not logged in |
| **Description** | Checks the message for a username that has no account. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Log in, enter the unknown username and any password, and submit<br>3. Close the message and the form, and look at the main menu |
| **Expected result** | 1. The home page opens<br>2. "User does not exist." is shown<br>3. Log in is still offered, and no username is shown |

### TC-ACC-008: Verify that a log in with a wrong password is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-008 |
| **Title** | Verify that a log in with a wrong password is rejected |
| **Prerequisite** | A customer account created for this test (username and password noted). Not logged in |
| **Description** | Checks the message for a password that does not match the account. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Log in, enter the correct username and "Wrong-Pass-1", and submit<br>3. Close the message and the form, and look at the main menu |
| **Expected result** | 1. The home page opens<br>2. "Wrong password." is shown<br>3. Log in is still offered, and no username is shown |

### TC-ACC-009: Verify that the username and password are case sensitive

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-009 |
| **Title** | Verify that the username and password are case sensitive |
| **Prerequisite** | A customer account created for this test (username and password noted). Not logged in |
| **Description** | Checks that a different use of upper and lower case is not accepted. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Log in, enter the username in lower case and the correct password, and submit<br>3. Close the message, enter the correct username and the password in lower case, and submit |
| **Expected result** | 1. The home page opens<br>2. An error message is shown, and the customer is not logged in<br>3. An error message is shown, and the customer is not logged in |

### TC-ACC-010: Verify that a customer can log out

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-010 |
| **Title** | Verify that a customer can log out |
| **Prerequisite** | A customer account created for this test (username and password noted). Logged in |
| **Description** | Checks the page and the main menu after logging out. |
| **Steps** | 1. Open the cart<br>2. Log out<br>3. Look at the main menu |
| **Expected result** | 1. The cart opens, and the username is shown<br>2. The home page opens<br>3. Log in and Sign up are offered, and the username is not shown |

### TC-ACC-011: Verify that closing the sign up form creates no account

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-011 |
| **Title** | Verify that closing the sign up form creates no account |
| **Prerequisite** | Not logged in |
| **Description** | Checks that details entered in a closed sign up form are not used. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Sign up, and enter a new username and the password<br>3. Close the form without submitting it<br>4. Log in with the same details |
| **Expected result** | 1. The home page opens<br>2. The details are entered<br>3. The form closes, and no message is shown<br>4. "User does not exist." is shown |

### TC-ACC-012: Verify that closing the log in form does not log the customer in

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-012 |
| **Title** | Verify that closing the log in form does not log the customer in |
| **Prerequisite** | A customer account created for this test (username and password noted). Not logged in |
| **Description** | Checks that details entered in a closed log in form are not used. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Log in, and enter the correct username and password<br>3. Close the form without submitting it<br>4. Reload the page and look at the main menu |
| **Expected result** | 1. The home page opens<br>2. The details are entered<br>3. The form closes, and no message is shown<br>4. Log in is still offered, and no username is shown |

### TC-ACC-013: Verify that closing the order form places no order

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-013 |
| **Title** | Verify that closing the order form places no order |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks that a closed order form leaves the cart unchanged. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter "Test Shopper" as the name and 4111111111111111 as the credit card<br>3. Close the form without submitting it<br>4. Reload the cart |
| **Expected result** | 1. The order form opens<br>2. The details are entered<br>3. The form closes, and no purchase confirmation is shown<br>4. Samsung galaxy s6 is still in the cart, and the total is 360 |

### TC-ACC-014: Verify that closing the contact form sends no message

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-014 |
| **Title** | Verify that closing the contact form sends no message |
| **Prerequisite** | Not logged in |
| **Description** | Checks that a closed contact form does not show the thank-you message. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Contact, and enter qa.tester@example.com, "Test Visitor" and "Test message"<br>3. Close the form without sending it |
| **Expected result** | 1. The home page opens<br>2. The details are entered<br>3. The form closes, and "Thanks for the message!!" is not shown |

### TC-ACC-015: Verify that a password below the minimum standard is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-015 |
| **Title** | Verify that a password below the minimum standard is rejected |
| **Prerequisite** | Not logged in. The business has defined the password standard. **Blocked until then** |
| **Description** | Checks that a password that does not meet the standard cannot be used. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Sign up, and enter a new username and a password that just fails the standard<br>3. Submit the form<br>4. Try to log in with the same details |
| **Expected result** | 1. The home page opens<br>2. The details are entered<br>3. The sign up is rejected, and "Sign up successful." is not shown<br>4. "User does not exist." is shown |

### TC-ACC-016: Verify that a password that just meets the minimum standard is accepted

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-016 |
| **Title** | Verify that a password that just meets the minimum standard is accepted |
| **Prerequisite** | Not logged in. The business has defined the password standard. **Blocked until then** |
| **Description** | Checks the lowest password strength that is allowed. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Sign up, and enter a new username and a password that just meets the standard<br>3. Submit the form<br>4. Log in with the same details |
| **Expected result** | 1. The home page opens<br>2. The details are entered<br>3. "Sign up successful." is shown<br>4. "Welcome" is shown with the username |

### TC-ACC-017: Verify that a sign up with an empty form is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-ACC-017 |
| **Title** | Verify that a sign up with an empty form is rejected |
| **Prerequisite** | Not logged in |
| **Description** | Checks the message when both the username and password are missing. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Sign up, and leave both fields empty<br>3. Submit the form |
| **Expected result** | 1. The home page opens<br>2. The username and password are empty<br>3. "Please fill out Username and Password." is shown |
