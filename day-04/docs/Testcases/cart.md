# Test cases: Cart

Stories: [cart.md](../Stories/cart.md). Requirements: [BRD.md](../BRD.md).

- **Basis:** "Observed" cases check what the site was seen to do. "Assumed" cases check expected behaviour that the business has not confirmed, so a failure may lead to a decision, not a defect.
- **Expected result:** the numbers match the step numbers.
- **Independence:** each case sets up its own data. Start with a new private browser window, and use only made-up details.
- **Adding products:** to add a product, open it from the home page, choose Add to cart and close the message.

## Summary

| ID | Title | Story | Criteria | Priority | Type | Basis |
|---|---|---|---|---|---|---|
| [TC-CRT-001](#tc-crt-001-verify-that-a-product-in-the-cart-shows-its-image-name-and-price) | Verify that a product in the cart shows its image, name and price | US-011 | 1, 2 | High | Positive | Observed |
| [TC-CRT-002](#tc-crt-002-verify-that-the-total-is-the-sum-of-all-prices) | Verify that the total is the sum of all prices | US-011 | 1, 2 | High | Positive | Observed |
| [TC-CRT-003](#tc-crt-003-verify-that-the-same-product-added-twice-has-two-rows) | Verify that the same product added twice has two rows | US-011 | 3 | High | Positive | Observed |
| [TC-CRT-004](#tc-crt-004-verify-that-an-empty-cart-shows-no-rows-and-no-amount) | Verify that an empty cart shows no rows and no amount | US-011 | 4 | High | Boundary | Observed |
| [TC-CRT-005](#tc-crt-005-verify-that-removing-a-product-removes-only-that-row) | Verify that removing a product removes only that row | US-012 | 1 | High | Positive | Observed |
| [TC-CRT-006](#tc-crt-006-verify-that-removing-one-of-two-identical-products-keeps-the-other) | Verify that removing one of two identical products keeps the other | US-012 | 2 | High | Positive | Observed |
| [TC-CRT-007](#tc-crt-007-verify-that-removing-the-last-product-empties-the-cart) | Verify that removing the last product empties the cart | US-012 | 3 | High | Boundary | Observed |
| [TC-CRT-008](#tc-crt-008-verify-that-a-guests-cart-survives-a-page-reload) | Verify that a guest's cart survives a page reload | US-013 | 1 | Medium | Positive | Observed |
| [TC-CRT-009](#tc-crt-009-verify-that-a-customers-cart-survives-a-page-reload) | Verify that a customer's cart survives a page reload | US-013 | 1 | Medium | Positive | Observed |
| [TC-CRT-010](#tc-crt-010-verify-that-a-customers-cart-is-kept-after-logging-out-and-in) | Verify that a customer's cart is kept after logging out and in | US-013 | 2 | Medium | Positive | Observed |
| [TC-CRT-011](#tc-crt-011-verify-that-a-guest-cannot-see-a-customers-cart) | Verify that a guest cannot see a customer's cart | US-013 | 3 | Medium | Negative | Observed |
| [TC-CRT-012](#tc-crt-012-verify-that-a-customer-can-remove-a-product-from-the-cart) | Verify that a customer can remove a product from the cart | US-012 | 1 | High | Positive | Observed |

## Test data

Names and prices read from the live store on 24 December 2026. Recheck them before each test cycle, because the site is a shared demo.

| Product | Price | Category | Page |
|---|---|---|---|
| Samsung galaxy s6 | $360 | Phones | 1 |
| Nokia lumia 1520 | $820 | Phones | 1 |
| Apple monitor 24 | $400 | Monitors | 2 |

## Test cases

### TC-CRT-001: Verify that a product in the cart shows its image, name and price

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-001 |
| **Title** | Verify that a product in the cart shows its image, name and price |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks the cart row and total for a single product. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6<br>2. Open the cart<br>3. Check the total |
| **Expected result** | 1. The product added message is shown<br>2. There is one row, with the product image, the name Samsung galaxy s6 and the price 360<br>3. The total is 360 |

### TC-CRT-002: Verify that the total is the sum of all prices

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-002 |
| **Title** | Verify that the total is the sum of all prices |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks the cart total with three different products. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6, Nokia lumia 1520, Apple monitor 24<br>2. Open the cart<br>3. Check the total |
| **Expected result** | 1. The product added message is shown each time<br>2. There are 3 rows, one for each product, with the correct images, names and prices<br>3. The total is 1580 |

### TC-CRT-003: Verify that the same product added twice has two rows

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-003 |
| **Title** | Verify that the same product added twice has two rows |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks that each addition of a product has its own row and counts towards the total. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6, twice<br>2. Open the cart<br>3. Check the total |
| **Expected result** | 1. The product added message is shown each time<br>2. There are two rows for Samsung galaxy s6, each with the price 360<br>3. The total is 720 |

### TC-CRT-004: Verify that an empty cart shows no rows and no amount

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-004 |
| **Title** | Verify that an empty cart shows no rows and no amount |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks the cart page when nothing has been added. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open the cart<br>3. Look at the total |
| **Expected result** | 1. The home page opens<br>2. The cart page opens with no product rows<br>3. No amount is shown |

### TC-CRT-005: Verify that removing a product removes only that row

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-005 |
| **Title** | Verify that removing a product removes only that row |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks that the other products stay and the total is updated. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6, Nokia lumia 1520, Apple monitor 24<br>2. Open the cart<br>3. Delete Nokia lumia 1520<br>4. Check the total |
| **Expected result** | 1. The product added message is shown each time<br>2. There are 3 rows, and the total is 1580<br>3. Only that row is removed. Samsung galaxy s6 and Apple monitor 24 remain<br>4. The total is 760 |

### TC-CRT-006: Verify that removing one of two identical products keeps the other

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-006 |
| **Title** | Verify that removing one of two identical products keeps the other |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks that deleting one row does not delete another row for the same product. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6, twice<br>2. Open the cart<br>3. Delete one of the rows |
| **Expected result** | 1. The product added message is shown each time<br>2. There are two rows, and the total is 720<br>3. One Samsung galaxy s6 row remains, and the total is 360 |

### TC-CRT-007: Verify that removing the last product empties the cart

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-007 |
| **Title** | Verify that removing the last product empties the cart |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks the cart after its only product is deleted. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6<br>2. Open the cart<br>3. Delete the row<br>4. Reload the page |
| **Expected result** | 1. The product added message is shown<br>2. There is one row, and the total is 360<br>3. No rows and no amount are shown<br>4. The cart is still empty |

### TC-CRT-008: Verify that a guest's cart survives a page reload

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-008 |
| **Title** | Verify that a guest's cart survives a page reload |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks that a shopper who is not logged in keeps their products after a reload. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6, Apple monitor 24<br>2. Open the cart<br>3. Reload the page |
| **Expected result** | 1. The product added message is shown each time<br>2. There are 2 rows, and the total is 760<br>3. The same 2 products and the total 760 are shown |

### TC-CRT-009: Verify that a customer's cart survives a page reload

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-009 |
| **Title** | Verify that a customer's cart survives a page reload |
| **Prerequisite** | A customer account created for this test (username and password noted). Logged in. The cart is empty |
| **Description** | Checks that a logged-in customer keeps their products after a reload. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6, Apple monitor 24<br>2. Open the cart<br>3. Reload the page |
| **Expected result** | 1. The product added message is shown each time<br>2. There are 2 rows, and the total is 760<br>3. The customer is still logged in, and the same 2 products and the total 760 are shown |

### TC-CRT-010: Verify that a customer's cart is kept after logging out and in

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-010 |
| **Title** | Verify that a customer's cart is kept after logging out and in |
| **Prerequisite** | A customer account created for this test (username and password noted). Logged in. The cart is empty |
| **Description** | Checks that a customer can return later and find the same products. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6<br>2. Open the cart<br>3. Log out<br>4. Log in with the same account<br>5. Open the cart |
| **Expected result** | 1. The product added message is shown<br>2. Samsung galaxy s6 is shown, and the total is 360<br>3. The home page opens, and Log in is offered<br>4. The username is shown<br>5. Samsung galaxy s6 is shown, and the total is 360 |

### TC-CRT-011: Verify that a guest cannot see a customer's cart

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-011 |
| **Title** | Verify that a guest cannot see a customer's cart |
| **Prerequisite** | A customer account created for this test (username and password noted). The guest cart in this browser is empty. Logged in as the customer |
| **Description** | Checks that a customer's products are hidden after they log out. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6<br>2. Open the cart<br>3. Log out<br>4. Open the cart as a guest |
| **Expected result** | 1. The product added message is shown<br>2. Samsung galaxy s6 is shown<br>3. The home page opens, and Log in is offered<br>4. Samsung galaxy s6 is not shown, and the cart is empty |

### TC-CRT-012: Verify that a customer can remove a product from the cart

| Field | Details |
|---|---|
| **TC ID** | TC-CRT-012 |
| **Title** | Verify that a customer can remove a product from the cart |
| **Prerequisite** | A customer account created for this test (username and password noted). Logged in. The cart is empty |
| **Description** | Checks that a logged-in customer can remove one product, and that the others stay. |
| **Steps** | 1. Add to the cart: Samsung galaxy s6, Nokia lumia 1520, Apple monitor 24<br>2. Open the cart<br>3. Delete Nokia lumia 1520<br>4. Check the total |
| **Expected result** | 1. The product added message is shown each time<br>2. There are 3 rows, and the total is 1580<br>3. Only that row is removed. Samsung galaxy s6 and Apple monitor 24 remain<br>4. The total is 760 |
