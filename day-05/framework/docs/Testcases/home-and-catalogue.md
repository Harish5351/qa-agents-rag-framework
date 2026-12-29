# Test cases: Home and catalogue

Stories: [home-and-catalogue.md](../Stories/home-and-catalogue.md). Requirements: [BRD.md](../BRD.md).

- **Basis:** "Observed" cases check what the site was seen to do. "Assumed" cases check expected behaviour that the business has not confirmed, so a failure may lead to a decision, not a defect.
- **Expected result:** the numbers match the step numbers.
- **Independence:** each case sets up its own data. Start with a new private browser window, and use only made-up details.

## Summary

| ID | Title | Story | Criteria | Priority | Type | Basis |
|---|---|---|---|---|---|---|
| [TC-HOM-001](#tc-hom-001-verify-that-the-categories-are-shown-in-the-correct-order) | Verify that the categories are shown in the correct order | US-001 | 1 | High | Positive | Observed |
| [TC-HOM-002](#tc-hom-002-verify-that-the-first-page-lists-9-products-with-their-details) | Verify that the first page lists 9 products with their details | US-002 | 1, 2 | High | Positive | Observed |
| [TC-HOM-003](#tc-hom-003-verify-that-phones-lists-only-the-7-phones) | Verify that Phones lists only the 7 phones | US-003 | 1 | High | Positive | Observed |
| [TC-HOM-004](#tc-hom-004-verify-that-laptops-lists-only-the-6-laptops) | Verify that Laptops lists only the 6 laptops | US-003 | 1 | High | Positive | Observed |
| [TC-HOM-005](#tc-hom-005-verify-that-monitors-lists-only-the-2-monitors) | Verify that Monitors lists only the 2 monitors | US-003 | 1 | High | Positive | Observed |
| [TC-HOM-006](#tc-hom-006-verify-that-the-categories-heading-shows-the-full-list-again) | Verify that the CATEGORIES heading shows the full list again | US-003 | 2 | High | Positive | Observed |
| [TC-HOM-007](#tc-hom-007-verify-that-next-lists-the-other-6-products) | Verify that Next lists the other 6 products | US-004 | 1 | Medium | Positive | Observed |
| [TC-HOM-008](#tc-hom-008-verify-that-next-is-not-offered-on-the-last-page) | Verify that Next is not offered on the last page | US-004 | 2 | Medium | Boundary | Observed |
| [TC-HOM-009](#tc-hom-009-verify-that-previous-returns-to-the-first-page-of-products) | Verify that Previous returns to the first page of products | US-005 | 1 | Medium | Positive | Assumed |
| [TC-HOM-010](#tc-hom-010-verify-that-the-first-page-has-no-previous-page) | Verify that the first page has no previous page | US-005 | 2 | Medium | Boundary | Assumed |
| [TC-HOM-011](#tc-hom-011-verify-that-paging-in-a-category-lists-only-that-category) | Verify that paging in a category lists only that category | US-005 | 3 | Medium | Negative | Assumed |
| [TC-HOM-012](#tc-hom-012-verify-that-the-banner-has-3-slides) | Verify that the banner has 3 slides | US-006 | 1 | Low | Positive | Observed |
| [TC-HOM-013](#tc-hom-013-verify-that-the-banner-moves-by-itself) | Verify that the banner moves by itself | US-006 | 2 | Low | Positive | Observed |
| [TC-HOM-014](#tc-hom-014-verify-that-the-arrows-move-the-banner) | Verify that the arrows move the banner | US-006 | 3 | Low | Positive | Observed |
| [TC-HOM-015](#tc-hom-015-verify-that-the-indicators-open-the-matching-slide) | Verify that the indicators open the matching slide | US-006 | 4 | Low | Positive | Observed |
| [TC-HOM-016](#tc-hom-016-verify-that-a-guest-sees-the-guest-menu-on-every-page) | Verify that a guest sees the guest menu on every page | US-007 | 1, 2 | Medium | Positive | Observed |
| [TC-HOM-017](#tc-hom-017-verify-that-a-customer-sees-the-customer-menu-on-every-page) | Verify that a customer sees the customer menu on every page | US-007 | 1, 3 | Medium | Positive | Observed |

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

### TC-HOM-001: Verify that the categories are shown in the correct order

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-001 |
| **Title** | Verify that the categories are shown in the correct order |
| **Prerequisite** | Not logged in |
| **Description** | Checks that the home page shows the CATEGORIES heading with Phones, Laptops and Monitors under it. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Look at the category list |
| **Expected result** | 1. The home page opens<br>2. The heading is CATEGORIES. Phones, Laptops and Monitors are under it, in that order |

### TC-HOM-002: Verify that the first page lists 9 products with their details

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-002 |
| **Title** | Verify that the first page lists 9 products with their details |
| **Prerequisite** | Not logged in |
| **Description** | Checks the number of products on the first page, and that each has a name, price, description and image. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Count the products<br>3. Check each product<br>4. Compare names and prices with the test data |
| **Expected result** | 1. The home page opens and the product list loads<br>2. 9 products are listed<br>3. Each has a name, a price in dollars, a description and an image that loads<br>4. They match the products marked page 1 |

### TC-HOM-003: Verify that Phones lists only the 7 phones

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-003 |
| **Title** | Verify that Phones lists only the 7 phones |
| **Prerequisite** | Not logged in |
| **Description** | Checks that choosing the Phones category shows every phone and nothing else. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose Phones<br>3. Count the products<br>4. Compare the names with the test data |
| **Expected result** | 1. The home page opens<br>2. The product list is updated<br>3. 7 products are listed<br>4. All 7 are in the category Phones, and no other product is listed |

### TC-HOM-004: Verify that Laptops lists only the 6 laptops

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-004 |
| **Title** | Verify that Laptops lists only the 6 laptops |
| **Prerequisite** | Not logged in |
| **Description** | Checks that choosing the Laptops category shows every laptop and nothing else. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose Laptops<br>3. Count the products<br>4. Compare the names with the test data |
| **Expected result** | 1. The home page opens<br>2. The product list is updated<br>3. 6 products are listed<br>4. All 6 are in the category Laptops, and no other product is listed |

### TC-HOM-005: Verify that Monitors lists only the 2 monitors

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-005 |
| **Title** | Verify that Monitors lists only the 2 monitors |
| **Prerequisite** | Not logged in |
| **Description** | Checks that choosing the Monitors category shows every monitor and nothing else. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose Monitors<br>3. Count the products<br>4. Compare the names with the test data |
| **Expected result** | 1. The home page opens<br>2. The product list is updated<br>3. 2 products are listed<br>4. All 2 are in the category Monitors, and no other product is listed |

### TC-HOM-006: Verify that the CATEGORIES heading shows the full list again

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-006 |
| **Title** | Verify that the CATEGORIES heading shows the full list again |
| **Prerequisite** | Not logged in |
| **Description** | Checks that a shopper can clear the category filter. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose Monitors<br>3. Choose the CATEGORIES heading |
| **Expected result** | 1. The home page opens<br>2. 2 products are listed<br>3. The full list is shown again, starting with the 9 page 1 products |

### TC-HOM-007: Verify that Next lists the other 6 products

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-007 |
| **Title** | Verify that Next lists the other 6 products |
| **Prerequisite** | Not logged in |
| **Description** | Checks that the second page shows the products that are not on the first page. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose Next<br>3. Compare the names with the test data |
| **Expected result** | 1. 9 products are listed<br>2. 6 products are listed<br>3. They match the products marked page 2. No page 1 product is listed |

### TC-HOM-008: Verify that Next is not offered on the last page

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-008 |
| **Title** | Verify that Next is not offered on the last page |
| **Prerequisite** | Not logged in |
| **Description** | Checks that a shopper cannot page past the end of the product list. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose Next<br>3. Look at the paging options |
| **Expected result** | 1. 9 products are listed, and Next is offered<br>2. 6 products are listed<br>3. Next is not offered |

### TC-HOM-009: Verify that Previous returns to the first page of products

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-009 |
| **Title** | Verify that Previous returns to the first page of products |
| **Prerequisite** | Not logged in |
| **Description** | Checks that going back from the second page shows the same products as before. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose Next<br>3. Choose Previous |
| **Expected result** | 1. 9 products are listed<br>2. 6 products are listed<br>3. The same 9 page 1 products are listed again |

### TC-HOM-010: Verify that the first page has no previous page

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-010 |
| **Title** | Verify that the first page has no previous page |
| **Prerequisite** | Not logged in |
| **Description** | Checks that a shopper cannot page back past the start of the product list. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Look at the paging options<br>3. If Previous can be used, choose it |
| **Expected result** | 1. 9 products are listed<br>2. Previous is not offered, or it cannot be used<br>3. The same 9 products are still listed |

### TC-HOM-011: Verify that paging in a category lists only that category

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-011 |
| **Title** | Verify that paging in a category lists only that category |
| **Prerequisite** | Not logged in |
| **Description** | Checks that the paging options do not bring in products from other categories. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose Phones<br>3. Choose each paging option that is offered<br>4. Repeat steps 2 and 3 for Laptops and Monitors |
| **Expected result** | 1. The home page opens<br>2. 7 phones are listed<br>3. Only phones are listed. If no paging option is offered, this step passes<br>4. Only products in the chosen category are listed |

### TC-HOM-012: Verify that the banner has 3 slides

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-012 |
| **Title** | Verify that the banner has 3 slides |
| **Prerequisite** | Not logged in |
| **Description** | Checks the number of slides in the promotion banner, and that their images load. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Count the indicators<br>3. View every slide |
| **Expected result** | 1. The banner is shown<br>2. There are 3<br>3. There are 3 different slides, and each image loads |

### TC-HOM-013: Verify that the banner moves by itself

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-013 |
| **Title** | Verify that the banner moves by itself |
| **Prerequisite** | Not logged in |
| **Description** | Checks that the promotion banner changes slide without any action from the shopper. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Note the current slide and keep the pointer away from the banner<br>3. Wait up to 15 seconds |
| **Expected result** | 1. The banner is shown<br>2. A slide is shown<br>3. A different slide is shown |

### TC-HOM-014: Verify that the arrows move the banner

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-014 |
| **Title** | Verify that the arrows move the banner |
| **Prerequisite** | Not logged in |
| **Description** | Checks that the next and previous arrows change the slide in the right direction. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Note the current slide and choose the next arrow<br>3. Choose the previous arrow |
| **Expected result** | 1. The banner is shown<br>2. The next slide is shown<br>3. The slide noted in step 2 is shown again |

### TC-HOM-015: Verify that the indicators open the matching slide

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-015 |
| **Title** | Verify that the indicators open the matching slide |
| **Prerequisite** | Not logged in |
| **Description** | Checks that each indicator tested opens the slide in the same position. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Choose the third indicator<br>3. Choose the first indicator |
| **Expected result** | 1. The banner is shown<br>2. The third slide is shown<br>3. The first slide is shown |

### TC-HOM-016: Verify that a guest sees the guest menu on every page

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-016 |
| **Title** | Verify that a guest sees the guest menu on every page |
| **Prerequisite** | Not logged in |
| **Description** | Checks the main menu on the home, product and cart pages for a shopper who is not logged in. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Look at the main menu<br>3. Open any product and look at the main menu<br>4. Open the cart and look at the main menu |
| **Expected result** | 1. The home page opens<br>2. It offers Home, Contact, About us, Cart, Log in and Sign up. Log out is not offered<br>3. The same options are offered<br>4. The same options are offered |

### TC-HOM-017: Verify that a customer sees the customer menu on every page

| Field | Details |
|---|---|
| **TC ID** | TC-HOM-017 |
| **Title** | Verify that a customer sees the customer menu on every page |
| **Prerequisite** | A customer account created for this test (username and password noted). Logged in |
| **Description** | Checks the main menu on the home, product and cart pages for a logged-in customer. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Look at the main menu<br>3. Open any product and look at the main menu<br>4. Open the cart and look at the main menu |
| **Expected result** | 1. The home page opens<br>2. It offers Home, Contact, About us, Cart and Log out, and shows the username. Log in and Sign up are not offered<br>3. The same options and username are shown<br>4. The same options and username are shown |
