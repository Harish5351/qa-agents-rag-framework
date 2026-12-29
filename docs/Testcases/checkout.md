# Test cases: Checkout

Stories: [checkout.md](../Stories/checkout.md). Requirements: [BRD.md](../BRD.md).

- **Basis:** "Observed" cases check what the site was seen to do. "Assumed" cases check expected behaviour that the business has not confirmed, so a failure may lead to a decision, not a defect.
- **Expected result:** the numbers match the step numbers.
- **Independence:** each case sets up its own data. Start with a new private browser window, and use only made-up details.

## Summary

| ID | Title | Story | Criteria | Priority | Type | Basis |
|---|---|---|---|---|---|---|
| [TC-CHK-001](#tc-chk-001-verify-that-the-order-form-shows-the-cart-total-and-all-fields) | Verify that the order form shows the cart total and all fields | US-014 | 1, 2 | High | Positive | Observed |
| [TC-CHK-002](#tc-chk-002-verify-that-an-order-without-a-name-is-refused) | Verify that an order without a name is refused | US-015 | 1 | High | Negative | Observed |
| [TC-CHK-003](#tc-chk-003-verify-that-an-order-without-a-credit-card-is-refused) | Verify that an order without a credit card is refused | US-015 | 2 | High | Negative | Observed |
| [TC-CHK-004](#tc-chk-004-verify-that-an-order-with-an-empty-form-is-refused) | Verify that an order with an empty form is refused | US-015 | 1, 2 | High | Negative | Observed |
| [TC-CHK-005](#tc-chk-005-verify-that-an-order-with-only-a-name-and-credit-card-is-accepted) | Verify that an order with only a name and credit card is accepted | US-015 | 3 | High | Boundary | Observed |
| [TC-CHK-006](#tc-chk-006-verify-that-a-guest-can-place-an-order-and-gets-a-confirmation) | Verify that a guest can place an order and gets a confirmation | US-016 | 1, 2, 3, 4 | High | Positive | Observed |
| [TC-CHK-007](#tc-chk-007-verify-that-a-customer-can-place-an-order-and-gets-a-confirmation) | Verify that a customer can place an order and gets a confirmation | US-016 | 1, 2, 3, 4 | High | Positive | Observed |
| [TC-CHK-008](#tc-chk-008-verify-that-the-amount-is-correct-for-an-order-with-two-products) | Verify that the amount is correct for an order with two products | US-016 | 2 | High | Positive | Observed |
| [TC-CHK-009](#tc-chk-009-verify-that-the-confirmation-shows-the-date-of-the-order) | Verify that the confirmation shows the date of the order | US-017 | 1 | Medium | Positive | Assumed |
| [TC-CHK-010](#tc-chk-010-verify-that-an-order-with-an-empty-cart-is-refused) | Verify that an order with an empty cart is refused | US-018 | 1 | High | Negative | Assumed |
| [TC-CHK-011](#tc-chk-011-verify-that-a-card-number-that-is-not-a-number-is-rejected) | Verify that a card number that is not a number is rejected | US-019 | 1 | High | Negative | Assumed |
| [TC-CHK-012](#tc-chk-012-verify-that-an-impossible-expiry-date-is-rejected) | Verify that an impossible expiry date is rejected | US-019 | 2 | High | Negative | Assumed |
| [TC-CHK-013](#tc-chk-013-verify-that-an-expiry-date-in-the-past-is-rejected) | Verify that an expiry date in the past is rejected | US-019 | 3 | High | Negative | Assumed |
| [TC-CHK-014](#tc-chk-014-verify-that-a-name-made-only-of-spaces-is-rejected) | Verify that a name made only of spaces is rejected | US-019 | 4 | High | Negative | Assumed |

## Test data

| Item | Value |
|---|---|
| Product | Samsung galaxy s6, $360. For two products, add Apple monitor 24, $400 |
| Name | Test Shopper |
| Country | Testland |
| City | Test City |
| Credit card | 4111111111111111 (a made-up test number, never a real card) |
| Month and year | 12 and 2030 |

Prices were read from the live store on 24 December 2026. Recheck them before each test cycle, because the site is a shared demo.

## Test cases

### TC-CHK-001: Verify that the order form shows the cart total and all fields

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-001 |
| **Title** | Verify that the order form shows the cart total and all fields |
| **Prerequisite** | Not logged in. Samsung galaxy s6 and Apple monitor 24 are the only products in the cart |
| **Description** | Checks the total and the fields on the order form. |
| **Steps** | 1. Open the cart<br>2. Start an order<br>3. Check the total on the form<br>4. Check the fields |
| **Expected result** | 1. The total is 760<br>2. The order form opens<br>3. It is 760<br>4. The form asks for name, country, city, credit card, month and year |

### TC-CHK-002: Verify that an order without a name is refused

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-002 |
| **Title** | Verify that an order without a name is refused |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks that the name is required. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter the valid order details from the test data, but leave the name empty<br>3. Submit the order<br>4. Close the message and the form, and open the cart |
| **Expected result** | 1. The order form opens<br>2. The details are shown in the form<br>3. "Please fill out Name and Creditcard." is shown. No purchase confirmation is shown<br>4. Samsung galaxy s6 is still in the cart |

### TC-CHK-003: Verify that an order without a credit card is refused

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-003 |
| **Title** | Verify that an order without a credit card is refused |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks that the credit card is required. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter the valid order details from the test data, but leave the credit card empty<br>3. Submit the order<br>4. Close the message and the form, and open the cart |
| **Expected result** | 1. The order form opens<br>2. The details are shown in the form<br>3. "Please fill out Name and Creditcard." is shown. No purchase confirmation is shown<br>4. Samsung galaxy s6 is still in the cart |

### TC-CHK-004: Verify that an order with an empty form is refused

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-004 |
| **Title** | Verify that an order with an empty form is refused |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks the message when both required details are missing. |
| **Steps** | 1. Open the cart and start an order<br>2. Leave every field empty and submit the order<br>3. Close the message and the form, and open the cart |
| **Expected result** | 1. The order form opens<br>2. "Please fill out Name and Creditcard." is shown. No purchase confirmation is shown<br>3. Samsung galaxy s6 is still in the cart |

### TC-CHK-005: Verify that an order with only a name and credit card is accepted

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-005 |
| **Title** | Verify that an order with only a name and credit card is accepted |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks that country, city, month and year are optional. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter only the name and credit card from the test data<br>3. Submit the order |
| **Expected result** | 1. The order form opens<br>2. The other fields are empty<br>3. "Thank you for your purchase!" is shown |

### TC-CHK-006: Verify that a guest can place an order and gets a confirmation

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-006 |
| **Title** | Verify that a guest can place an order and gets a confirmation |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks the full purchase for a shopper who is not logged in. |
| **Steps** | 1. Open the cart<br>2. Start an order<br>3. Enter the valid order details from the test data<br>4. Submit the order<br>5. Compare the confirmation with the cart total and the test data<br>6. Choose OK<br>7. Open the cart |
| **Expected result** | 1. The total is 360<br>2. The order form opens<br>3. The details are shown in the form<br>4. "Thank you for your purchase!" is shown with an ID, amount, card number and name<br>5. The amount is 360, and the card number and name are the ones entered<br>6. The home page opens<br>7. The cart is empty |

### TC-CHK-007: Verify that a customer can place an order and gets a confirmation

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-007 |
| **Title** | Verify that a customer can place an order and gets a confirmation |
| **Prerequisite** | A customer account created for this test (username and password noted). Logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks the full purchase for a logged-in customer. |
| **Steps** | 1. Open the cart<br>2. Start an order<br>3. Enter the valid order details from the test data<br>4. Submit the order<br>5. Compare the confirmation with the cart total and the test data<br>6. Choose OK<br>7. Open the cart |
| **Expected result** | 1. The total is 360<br>2. The order form opens<br>3. The details are shown in the form<br>4. "Thank you for your purchase!" is shown with an ID, amount, card number and name<br>5. The amount is 360, and the card number and name are the ones entered<br>6. The home page opens<br>7. The cart is empty |

### TC-CHK-008: Verify that the amount is correct for an order with two products

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-008 |
| **Title** | Verify that the amount is correct for an order with two products |
| **Prerequisite** | Not logged in. Samsung galaxy s6 and Apple monitor 24 are the only products in the cart |
| **Description** | Checks that the confirmed amount equals the total of several products. |
| **Steps** | 1. Open the cart<br>2. Start an order<br>3. Enter the valid order details from the test data<br>4. Submit the order |
| **Expected result** | 1. The total is 760<br>2. The order form opens<br>3. The details are shown in the form<br>4. The confirmation is shown, and the amount is 760 |

### TC-CHK-009: Verify that the confirmation shows the date of the order

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-009 |
| **Title** | Verify that the confirmation shows the date of the order |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart. Today's date is noted |
| **Description** | Checks the day, month and year on the confirmation. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter the valid order details from the test data<br>3. Submit the order<br>4. Compare the date with today's date |
| **Expected result** | 1. The order form opens<br>2. The details are shown in the form<br>3. The confirmation is shown with a date<br>4. The day, month and year are all the same |

### TC-CHK-010: Verify that an order with an empty cart is refused

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-010 |
| **Title** | Verify that an order with an empty cart is refused |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks that an order needs at least one product. |
| **Steps** | 1. Open the cart<br>2. Try to start an order. If the order form opens, enter the valid order details from the test data and submit it |
| **Expected result** | 1. No products are shown<br>2. A message is shown, and no purchase confirmation is shown |

### TC-CHK-011: Verify that a card number that is not a number is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-011 |
| **Title** | Verify that a card number that is not a number is rejected |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks the card number before the order is accepted. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter the valid order details from the test data, but use "abcd" as the credit card<br>3. Submit the order<br>4. Close the message and the form, and open the cart |
| **Expected result** | 1. The order form opens<br>2. The details are shown in the form<br>3. The order is rejected with a message that names the problem. No purchase confirmation is shown<br>4. Samsung galaxy s6 is still in the cart |

### TC-CHK-012: Verify that an impossible expiry date is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-012 |
| **Title** | Verify that an impossible expiry date is rejected |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks that the expiry month must exist. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter the valid order details from the test data, but use 13 as the month<br>3. Submit the order<br>4. Close the message and the form, and open the cart |
| **Expected result** | 1. The order form opens<br>2. The details are shown in the form<br>3. The order is rejected with a message that names the problem. No purchase confirmation is shown<br>4. Samsung galaxy s6 is still in the cart |

### TC-CHK-013: Verify that an expiry date in the past is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-013 |
| **Title** | Verify that an expiry date in the past is rejected |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks that an expired card is not accepted. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter the valid order details from the test data, but use 01 as the month and 2020 as the year<br>3. Submit the order<br>4. Close the message and the form, and open the cart |
| **Expected result** | 1. The order form opens<br>2. The details are shown in the form<br>3. The order is rejected with a message that names the problem. No purchase confirmation is shown<br>4. Samsung galaxy s6 is still in the cart |

### TC-CHK-014: Verify that a name made only of spaces is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-CHK-014 |
| **Title** | Verify that a name made only of spaces is rejected |
| **Prerequisite** | Not logged in. Samsung galaxy s6 is the only product in the cart |
| **Description** | Checks that spaces do not count as a name. |
| **Steps** | 1. Open the cart and start an order<br>2. Enter the valid order details from the test data, but use three spaces as the name<br>3. Submit the order<br>4. Close the message and the form, and open the cart |
| **Expected result** | 1. The order form opens<br>2. The details are shown in the form<br>3. The order is rejected with a message that names the problem. No purchase confirmation is shown<br>4. Samsung galaxy s6 is still in the cart |
