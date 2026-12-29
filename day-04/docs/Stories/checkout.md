# User stories: Checkout

Source: [BRD.md](../BRD.md), section 5, "Checkout".

**Observed** stories describe what the live site does today. **Assumed** stories describe expected behaviour that the business still needs to confirm.

| Story | Title | Requirement | Business requirement | Priority | Basis |
|---|---|---|---|---|---|
| [US-014](#us-014-start-an-order-from-the-cart) | Start an order from the cart | FR-013 | BR-004 | High | Observed |
| [US-015](#us-015-be-told-when-required-details-are-missing) | Be told when required details are missing | FR-014 | BR-004 | High | Observed |
| [US-016](#us-016-get-a-confirmation-of-my-order) | Get a confirmation of my order | FR-015 | BR-004 | High | Observed |
| [US-017](#us-017-see-the-correct-date-on-my-confirmation) | See the correct date on my confirmation | FR-016 | BR-004 | Medium | Assumed |
| [US-018](#us-018-be-stopped-from-ordering-with-an-empty-cart) | Be stopped from ordering with an empty cart | FR-017 | BR-004 | High | Assumed |
| [US-019](#us-019-have-my-order-details-checked) | Have my order details checked | FR-018 | BR-004 | High | Assumed |

"Shopper" means a guest or a customer.

## US-014: Start an order from the cart

**As a** shopper, **I want** to start an order from my cart, **so that** I can buy the products I chose.

**Acceptance criteria**

1. **Given** I have products in my cart, **when** I start an order, **then** the order form shows the cart total.
2. **Given** the order form is open, **when** I look at its fields, **then** it asks for name, country, city, credit card, month and year.

## US-015: Be told when required details are missing

**As a** shopper, **I want** to be told when I leave out a required detail, **so that** I can correct my order.

**Acceptance criteria**

1. **Given** the order form is open, **when** I submit it without a name, **then** I see "Please fill out Name and Creditcard." and no order is placed.
2. **Given** the order form is open, **when** I submit it without a credit card, **then** I see "Please fill out Name and Creditcard." and no order is placed.
3. **Given** I have entered only a name and credit card, **when** I submit the order, **then** it is accepted, because the other details are optional.

**Open point:** the month and year are optional here, but [US-019](#us-019-have-my-order-details-checked) expects the expiry date to be checked. The business needs to confirm whether an empty expiry date is accepted.

## US-016: Get a confirmation of my order

**As a** shopper, **I want** to see a confirmation after I order, **so that** I know that my purchase went through and what it cost.

**Acceptance criteria**

1. **Given** I have products in my cart and have entered valid details, **when** I submit the order, **then** I see "Thank you for your purchase!" with an ID, amount, card number and name.
2. **Given** the confirmation is shown, **when** I compare its amount with the cart total, **then** they are equal.
3. **Given** the confirmation is shown, **when** I choose OK, **then** the home page opens.
4. **Given** I have closed the confirmation with OK, **when** I open the cart, **then** it is empty.

**Open points:** BRD open question 3 asks whether the confirmation should show the full card number or only the last digits. Open question 4 asks whether orders are stored or sent to anyone.

## US-017: See the correct date on my confirmation

**As a** shopper, **I want** the confirmation to show the date of my order, **so that** I have a correct record of my purchase.

**Needs confirmation:** the BRD has no open question for this requirement, so it should be raised with the business.

**Acceptance criteria**

1. **Given** I have placed an order, **when** I look at the date on the confirmation, **then** it is the day on which I placed the order.

## US-018: Be stopped from ordering with an empty cart

**As a** shopper, **I want** to be told when I try to order with an empty cart, **so that** I do not place an order for nothing.

**Needs confirmation:** BRD open question 1 asks whether an order with an empty cart should be refused. The message text is not yet defined.

**Acceptance criteria**

1. **Given** my cart is empty, **when** I try to place an order, **then** I see a message and no order is placed.

## US-019: Have my order details checked

**As a** shopper, **I want** my order details to be checked before the order is accepted, **so that** I can correct mistakes.

**Needs confirmation:** BRD open question 2 asks which rules apply to the card number, expiry date and name. The message texts are not yet defined.

**Acceptance criteria**

1. **Given** the order form is open, **when** I submit a card number that is not a number, **then** the order is rejected with a message that names the problem.
2. **Given** the order form is open, **when** I submit an impossible expiry date, **then** the order is rejected with a message that names the problem.
3. **Given** the order form is open, **when** I submit an expiry date in the past, **then** the order is rejected with a message that names the problem.
4. **Given** the order form is open, **when** I submit a name made only of spaces, **then** the order is rejected with a message that names the problem.
