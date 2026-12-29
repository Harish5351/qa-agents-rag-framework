# User stories: Home and catalogue

Source: [BRD.md](../BRD.md), section 5, "Home and catalogue".

**Observed** stories describe what the live site does today. **Assumed** stories describe expected behaviour that the business still needs to confirm.

| Story | Title | Requirement | Business requirement | Priority | Basis |
|---|---|---|---|---|---|
| [US-001](#us-001-see-the-product-categories) | See the product categories | FR-001 | BR-001 | High | Observed |
| [US-002](#us-002-see-the-product-list) | See the product list | FR-002 | BR-001 | High | Observed |
| [US-003](#us-003-filter-products-by-category) | Filter products by category | FR-003 | BR-001 | High | Observed |
| [US-004](#us-004-move-to-the-next-page) | Move to the next page | FR-004 | BR-001 | Medium | Observed |
| [US-005](#us-005-keep-my-place-and-category-while-paging) | Keep my place and category while paging | FR-005 | BR-001 | Medium | Assumed |
| [US-006](#us-006-see-featured-products-in-the-banner) | See featured products in the banner | FR-006 | BR-001 | Low | Observed |
| [US-007](#us-007-use-the-main-menu-on-every-page) | Use the main menu on every page | FR-027 | BR-001 | Medium | Observed |

"Shopper" means a guest or a customer.

## US-001: See the product categories

**As a** shopper, **I want** to see the product categories on the home page, **so that** I know what the store sells and where to start.

**Acceptance criteria**

1. **Given** I am a shopper, **when** I open the home page, **then** I see the heading CATEGORIES with Phones, Laptops and Monitors under it, in that order.

## US-002: See the product list

**As a** shopper, **I want** to see products with their main details on the home page, **so that** I can spot ones that interest me.

**Acceptance criteria**

1. **Given** I am a shopper, **when** I open the home page, **then** the first page lists 9 products.
2. **Given** the product list is shown, **when** I look at any product in it, **then** I see its name, price in dollars, description and image.

## US-003: Filter products by category

**As a** shopper, **I want** to list only one category of products, **so that** I can find what I need without looking through everything.

**Acceptance criteria**

1. **Given** I am on the home page, **when** I choose a category, **then** only the products in that category are listed:

   | Category | Products listed |
   |---|---|
   | Phones | 7 |
   | Laptops | 6 |
   | Monitors | 2 |

2. **Given** I have chosen a category, **when** I choose the CATEGORIES heading, **then** the full product list is shown again.

## US-004: Move to the next page

**As a** shopper, **I want** to move to the next page of products, **so that** I can see the whole range.

**Acceptance criteria**

1. **Given** I am on the first page of the full product list, **when** I choose Next, **then** the other 6 products are listed.
2. **Given** I am on the last page, **when** I look at the paging options, **then** Next is not offered.

## US-005: Keep my place and category while paging

**As a** shopper, **I want** paging to keep my place and my chosen category, **so that** I do not lose track of what I was looking at.

**Needs confirmation:** BRD open question 5 asks whether paging should stay within the category, and whether Previous should be hidden on the first page.

**Acceptance criteria**

1. **Given** I have moved from the first page to the second, **when** I choose Previous, **then** the products I saw on the first page are listed again.
2. **Given** I am on the first page, **when** I look at the paging options, **then** there is no previous page to go to.
3. **Given** I have chosen a category, **when** I use any paging option that is offered, **then** only products in that category are listed.

**Note:** every category currently has fewer than 9 products. If categories use the same page size as the full list, testing criterion 3 across two pages needs a category with more than 9 products.

## US-006: See featured products in the banner

**As a** shopper, **I want** to browse featured products in a banner, **so that** I can discover products the store is promoting.

**Acceptance criteria**

1. **Given** I am on the home page, **when** I look at the banner, **then** it has 3 slides.
2. **Given** the banner is shown, **when** I wait without touching it, **then** it moves to another slide by itself.
3. **Given** the banner is shown, **when** I choose the next or previous arrow, **then** the next or previous slide is shown.
4. **Given** the banner is shown, **when** I choose an indicator, **then** the matching slide is shown.

## US-007: Use the main menu on every page

**As a** shopper, **I want** the same main menu on every page, **so that** I can reach any part of the store from wherever I am.

**Acceptance criteria**

1. **Given** I am on any page, **when** I look at the main menu, **then** it offers Home, Contact, About us and Cart.
2. **Given** I am a guest, **when** I look at the main menu, **then** it also offers Log in and Sign up, and does not offer Log out.
3. **Given** I am a logged-in customer, **when** I look at the main menu, **then** it also shows Log out and my username, and does not offer Log in or Sign up.
