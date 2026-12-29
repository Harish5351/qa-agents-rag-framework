# User stories: Product

Source: [BRD.md](../BRD.md), section 5, "Product".

**Observed** stories describe what the live site does today. **Assumed** stories describe expected behaviour that the business still needs to confirm.

| Story | Title | Requirement | Business requirement | Priority | Basis |
|---|---|---|---|---|---|
| [US-008](#us-008-view-a-products-details) | View a product's details | FR-007 | BR-002 | High | Observed |
| [US-009](#us-009-be-told-when-a-product-does-not-exist) | Be told when a product does not exist | FR-008 | BR-002 | Medium | Assumed |
| [US-010](#us-010-add-a-product-to-the-cart) | Add a product to the cart | FR-009 | BR-003 | High | Observed |

"Shopper" means a guest or a customer.

## US-008: View a product's details

**As a** shopper, **I want** to open a page for each product, **so that** I can review it before deciding to buy.

**Acceptance criteria**

1. **Given** a product is listed, **when** I open it, **then** its page shows that product's name, image, description and price.
2. **Given** I am on a product page, **when** I look at the price, **then** it is shown with "*includes tax".
3. **Given** I am on a product page, **when** I look at the available actions, **then** Add to cart is offered.

## US-009: Be told when a product does not exist

**As a** shopper, **I want** a clear message when a product does not exist, **so that** I understand what happened and do not try to buy it.

**Needs confirmation:** BRD open question 7 asks what a shopper should see. The message text is not yet defined.

**Acceptance criteria**

1. **Given** an address for a product that does not exist, **when** I open it, **then** I see a message that clearly says the product was not found.
2. **Given** I have opened that address, **when** I try to add the product to the cart, **then** I cannot, and my cart is unchanged.

## US-010: Add a product to the cart

**As a** shopper, **I want** to add a product to my cart, **so that** I can buy it when I am ready.

**Acceptance criteria**

1. **Given** I am a guest on a product page, **when** I choose Add to cart, **then** I see the message "Product added".
2. **Given** I am a logged-in customer on a product page, **when** I choose Add to cart, **then** I see the message "Product added."
3. **Given** I have added a product, **when** I open the cart, **then** that product is in it.

**Note:** the customer message ends with a full stop and the guest message does not. This is how the site behaves today.
