# User stories: Cart

Source: [BRD.md](../BRD.md), section 5, "Cart".

All of these stories are **Observed**: they describe what the live site does today.

| Story | Title | Requirement | Business requirement | Priority | Basis |
|---|---|---|---|---|---|
| [US-011](#us-011-see-the-products-and-total-in-my-cart) | See the products and total in my cart | FR-010 | BR-003 | High | Observed |
| [US-012](#us-012-remove-a-product-from-my-cart) | Remove a product from my cart | FR-011 | BR-003 | High | Observed |
| [US-013](#us-013-keep-my-cart-between-visits) | Keep my cart between visits | FR-012 | BR-003 | Medium | Observed |

"Shopper" means a guest or a customer. Adding a product to the cart is covered by [US-010](product.md#us-010-add-a-product-to-the-cart).

## US-011: See the products and total in my cart

**As a** shopper, **I want** to see the products in my cart and what they cost together, **so that** I can check my choices before ordering.

**Acceptance criteria**

1. **Given** I have products in my cart, **when** I open the cart, **then** each one has a row with its image, name and price.
2. **Given** I have products in my cart, **when** I open the cart, **then** the total is the sum of the prices in the rows.
3. **Given** I have added the same product twice, **when** I open the cart, **then** it has two rows, and both prices count towards the total.
4. **Given** my cart is empty, **when** I open the cart, **then** no rows and no amount are shown.

**Open point:** BRD open question 9 asks whether adding a product twice should give two rows, as today, or one row with a quantity. Criterion 3 would change if the business chooses a quantity.

## US-012: Remove a product from my cart

**As a** shopper, **I want** to remove a product from my cart, **so that** I only buy what I want.

**Acceptance criteria**

1. **Given** I have several products in my cart, **when** I remove one, **then** only that row is removed, and the total is updated to match the remaining rows.
2. **Given** I have the same product in two rows, **when** I remove one of them, **then** the other row stays.
3. **Given** I have one product in my cart, **when** I remove it, **then** no rows and no amount are shown.

## US-013: Keep my cart between visits

**As a** customer, **I want** my cart to be kept for me, **so that** I can leave and finish my purchase later.

**Acceptance criteria**

1. **Given** I am a guest or a customer with products in my cart, **when** I reload the page, **then** the same products and total are shown.
2. **Given** I am a customer with products in my cart, **when** I log out and log in again, **then** the same products are in my cart.
3. **Given** I am a customer with products in my cart, **when** I log out and the cart is opened as a guest, **then** my products are not shown.

**Open point:** BRD open question 8 asks whether a guest's cart should move to their account when they log in. This was not tested and is not covered here.
