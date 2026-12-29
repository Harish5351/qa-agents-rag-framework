# Test case review: Cart

cart.md: 3 requirements, 3 stories, 10 acceptance criteria, 11 test cases

**Reviewed:** `docs/Testcases/cart.md`

**Verdict:** Changes needed

**Coverage:**

| Requirement | Story | Criterion | Test cases | Coverage |
|---|---|---|---|---|
| FR-010 | US-011 | 1. Each product has a row with image, name and price | TC-CRT-001, 002 | Covered |
| | | 2. The total is the sum of the prices | TC-CRT-001, 002 | Covered |
| | | 3. Same product twice has two rows | TC-CRT-003 | Covered |
| | | 4. Empty cart shows no rows and no amount | TC-CRT-004 | Covered |
| FR-011 | US-012 | 1. Only the removed row goes, and the total is updated | TC-CRT-005 | **Partly covered** |
| | | 2. Removing one of two identical rows keeps the other | TC-CRT-006 | Covered |
| | | 3. Removing the only product empties the cart | TC-CRT-007 | Covered |
| FR-012 | US-013 | 1. Same products and total after a reload | TC-CRT-008 (guest), 009 (customer) | Covered |
| | | 2. Cart is kept after logging out and in | TC-CRT-010 | Covered |
| | | 3. Customer's products are not shown to a guest | TC-CRT-011 | Covered |

**Findings:**

| # | Test case or criterion | Severity | Check | Issue | Suggested fix |
|---|---|---|---|---|---|
| 1 | US-012 criterion 1 | Medium | Coverage | The story file says '"Shopper" means a guest or a customer', but all three removal cases (TC-CRT-005 to 007) start with "Not logged in". Removing a product as a logged-in customer is never tested | Add a case: "Verify that a customer can remove a product from the cart" |
| 2 | TC-CRT-002 | Low | Complete | Criterion 1 says "each one has a row with its image, name and price", but step 2 expects only "the correct names and prices". Images are checked for a single product only, in TC-CRT-001 | Change it to "the correct images, names and prices" |
| 3 | TC-CRT-003, TC-CRT-006 | Low | Consistent | The summary table gives the type as "Boundary", but the stories state no limit on how many times a product can be added | Change the type to Positive for both |

**Cannot be run yet:** None

**Open questions:**

1. Should adding the same product twice give two rows, as today, or one row with a quantity? (BRD open question 9) TC-CRT-003 and 006 would change if the business chooses a quantity.
2. Should a guest's cart move to their account when they log in? (BRD open question 8) The story says this "is not covered here", so no case is missing today.

**Summary:** "2 of 3 requirements covered, 9 of 10 criteria covered, 11 test cases reviewed, 3 findings."
