# Test cases: Product

Stories: [product.md](../Stories/product.md). Requirements: [BRD.md](../BRD.md).

- **Basis:** "Observed" cases check what the site was seen to do. "Assumed" cases check expected behaviour that the business has not confirmed, so a failure may lead to a decision, not a defect.
- **Expected result:** the numbers match the step numbers.
- **Independence:** each case sets up its own data. Start with a new private browser window, and use only made-up details.

## Summary

| ID | Title | Story | Criteria | Priority | Type | Basis |
|---|---|---|---|---|---|---|
| [TC-PRD-001](#tc-prd-001-verify-that-the-product-page-shows-all-product-details) | Verify that the product page shows all product details | US-008 | 1, 2, 3 | High | Positive | Observed |
| [TC-PRD-002](#tc-prd-002-verify-that-every-listed-product-opens-its-own-page) | Verify that every listed product opens its own page | US-008 | 1 | High | Positive | Observed |
| [TC-PRD-003](#tc-prd-003-verify-that-an-unknown-product-shows-a-clear-message) | Verify that an unknown product shows a clear message | US-009 | 1 | Medium | Negative | Assumed |
| [TC-PRD-004](#tc-prd-004-verify-that-an-unknown-product-cannot-be-added-to-the-cart) | Verify that an unknown product cannot be added to the cart | US-009 | 2 | Medium | Negative | Assumed |
| [TC-PRD-005](#tc-prd-005-verify-that-a-guest-can-add-a-product-to-the-cart) | Verify that a guest can add a product to the cart | US-010 | 1, 3 | High | Positive | Observed |
| [TC-PRD-006](#tc-prd-006-verify-that-a-customer-can-add-a-product-to-the-cart) | Verify that a customer can add a product to the cart | US-010 | 2, 3 | High | Positive | Observed |

## Test data

Names and prices read from the live store on 24 December 2026. Recheck them before each test cycle, because the site is a shared demo.

| Product | Price | Category | Page |
|---|---|---|---|
| Samsung galaxy s6 | $360 | Phones | 1 |
| Nokia lumia 1520 | $820 | Phones | 1 |
| Nexus 6 | $650 | Phones | 1 |
| Samsung galaxy s7 | $800 | Phones | 1 |
| Iphone 6 32gb | $790 | Phones | 1 |
| Sony xperia z5 | $320 | Phones | 1 |
| HTC One M9 | $700 | Phones | 1 |
| Sony vaio i5 | $790 | Laptops | 1 |
| Sony vaio i7 | $790 | Laptops | 1 |
| Apple monitor 24 | $400 | Monitors | 2 |
| MacBook air | $700 | Laptops | 2 |
| Dell i7 8gb | $700 | Laptops | 2 |
| 2017 Dell 15.6 Inch | $700 | Laptops | 2 |
| ASUS Full HD | $230 | Monitors | 2 |
| MacBook Pro | $1100 | Laptops | 2 |

## Test cases

### TC-PRD-001: Verify that the product page shows all product details

| Field | Details |
|---|---|
| **TC ID** | TC-PRD-001 |
| **Title** | Verify that the product page shows all product details |
| **Prerequisite** | Not logged in |
| **Description** | Checks the name, image, description, price, tax note and Add to cart on one product page. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Samsung galaxy s6<br>3. Check the details<br>4. Look next to the price<br>5. Look at the available actions |
| **Expected result** | 1. The home page opens<br>2. Its product page opens<br>3. The name is Samsung galaxy s6, the price is $360, and an image and a description are shown<br>4. "*includes tax" is shown<br>5. Add to cart is offered |

### TC-PRD-002: Verify that every listed product opens its own page

| Field | Details |
|---|---|
| **TC ID** | TC-PRD-002 |
| **Title** | Verify that every listed product opens its own page |
| **Prerequisite** | Not logged in |
| **Description** | Checks that each of the 15 products opens a page with its own details. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open the first product in the list<br>3. Repeat for all 15 products, using Next to reach page 2 |
| **Expected result** | 1. The home page opens<br>2. Its page opens, and the name and price match the test data<br>3. Every product opens its own page with the correct name and price, a description and an image |

### TC-PRD-003: Verify that an unknown product shows a clear message

| Field | Details |
|---|---|
| **TC ID** | TC-PRD-003 |
| **Title** | Verify that an unknown product shows a clear message |
| **Prerequisite** | Not logged in |
| **Description** | Checks what a shopper sees at an address for a product that does not exist. |
| **Steps** | 1. Open https://www.demoblaze.com/prod.html?idp_=9999<br>2. Look at the rest of the page |
| **Expected result** | 1. A message clearly says that the product was not found<br>2. No broken or placeholder product details are shown, such as an undefined name or price |

### TC-PRD-004: Verify that an unknown product cannot be added to the cart

| Field | Details |
|---|---|
| **TC ID** | TC-PRD-004 |
| **Title** | Verify that an unknown product cannot be added to the cart |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks that a product that does not exist never reaches the cart. |
| **Steps** | 1. Open https://www.demoblaze.com/prod.html?idp_=9999<br>2. Look for Add to cart, and choose it if it is offered<br>3. Open the cart |
| **Expected result** | 1. The page opens<br>2. It is not offered, or nothing is added and "Product added" is not shown<br>3. The cart is still empty |

### TC-PRD-005: Verify that a guest can add a product to the cart

| Field | Details |
|---|---|
| **TC ID** | TC-PRD-005 |
| **Title** | Verify that a guest can add a product to the cart |
| **Prerequisite** | Not logged in. The cart is empty |
| **Description** | Checks the confirmation message and the cart for a shopper who is not logged in. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Samsung galaxy s6<br>3. Choose Add to cart<br>4. Close the message and open the cart |
| **Expected result** | 1. The home page opens<br>2. Its product page opens<br>3. The message "Product added" is shown<br>4. Samsung galaxy s6 is in the cart |

### TC-PRD-006: Verify that a customer can add a product to the cart

| Field | Details |
|---|---|
| **TC ID** | TC-PRD-006 |
| **Title** | Verify that a customer can add a product to the cart |
| **Prerequisite** | A customer account created for this test (username and password noted). Logged in. The cart is empty |
| **Description** | Checks the confirmation message and the cart for a logged-in customer. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Samsung galaxy s6<br>3. Choose Add to cart<br>4. Close the message and open the cart |
| **Expected result** | 1. The home page opens, and the username is shown<br>2. Its product page opens<br>3. The message "Product added." is shown, with a full stop<br>4. Samsung galaxy s6 is in the cart |
