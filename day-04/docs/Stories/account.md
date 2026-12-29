# User stories: Account

Source: [BRD.md](../BRD.md), section 5, "Account".

**Observed** stories describe what the live site does today. **Assumed** stories describe expected behaviour that the business still needs to confirm.

| Story | Title | Requirement | Business requirement | Priority | Basis |
|---|---|---|---|---|---|
| [US-020](#us-020-create-an-account) | Create an account | FR-019 | BR-005 | High | Observed |
| [US-021](#us-021-be-told-why-my-sign-up-failed) | Be told why my sign up failed | FR-020 | BR-005 | High | Observed |
| [US-022](#us-022-log-in-to-my-account) | Log in to my account | FR-021 | BR-005 | High | Observed |
| [US-023](#us-023-be-told-why-my-log-in-failed) | Be told why my log in failed | FR-022 | BR-005 | High | Observed |
| [US-024](#us-024-log-out-of-my-account) | Log out of my account | FR-023 | BR-005 | High | Observed |
| [US-025](#us-025-close-a-form-without-submitting-it) | Close a form without submitting it | FR-028 | BR-005 | Medium | Observed for sign up, assumed for the other forms |
| [US-026](#us-026-use-a-password-that-meets-the-minimum-standard) | Use a password that meets the minimum standard | FR-029 | BR-005 | Medium | Assumed |

"Visitor" means anyone using the site. A customer is a visitor with an account.

## US-020: Create an account

**As a** visitor, **I want** to create an account, **so that** I can log in as a customer.

**Acceptance criteria**

1. **Given** I have opened Sign up, **when** I submit a new username and a password, **then** I see "Sign up successful."
2. **Given** I have just signed up, **when** I look at the main menu, **then** I am not logged in yet, and I can log in separately with my new details.

## US-021: Be told why my sign up failed

**As a** visitor, **I want** to be told why my sign up was rejected, **so that** I can correct it and try again.

**Acceptance criteria**

1. **Given** I have opened Sign up, **when** I submit it without a username, **then** I see "Please fill out Username and Password."
2. **Given** I have opened Sign up, **when** I submit it without a password, **then** I see "Please fill out Username and Password."
3. **Given** a username is already taken, **when** I sign up with it, **then** I see "This user already exist."

## US-022: Log in to my account

**As a** customer, **I want** to log in to my account, **so that** the store recognises me.

**Acceptance criteria**

1. **Given** I have an account, **when** I log in with the correct details, **then** I see "Welcome" with my username.
2. **Given** I am logged in, **when** I reload the page, **then** I am still logged in.

## US-023: Be told why my log in failed

**As a** customer, **I want** to be told why my log in was rejected, **so that** I can correct my details.

**Acceptance criteria**

1. **Given** I have opened Log in, **when** I submit it without a username or without a password, **then** I see "Please fill out Username and Password."
2. **Given** I have opened Log in, **when** I submit an unknown username, **then** I see "User does not exist."
3. **Given** I have an account, **when** I log in with a wrong password, **then** I see "Wrong password."
4. **Given** I have an account, **when** I enter my username or password with different upper and lower case letters, **then** I am not logged in.

## US-024: Log out of my account

**As a** customer, **I want** to log out, **so that** nobody else can use my account on this device.

**Acceptance criteria**

1. **Given** I am logged in, **when** I log out, **then** the home page opens.
2. **Given** I have logged out, **when** I look at the main menu, **then** Log in and Sign up are offered again.

## US-025: Close a form without submitting it

**As a** visitor, **I want** to close a form without submitting it, **so that** I can change my mind.

**Needs confirmation:** criteria 2 to 4 are assumed. The BRD has no open question for them, so they should be raised with the business.

**Acceptance criteria**

1. **Given** I have filled in the sign up form, **when** I close it, **then** no account is created.
2. **Given** I have filled in the log in form, **when** I close it, **then** I am not logged in.
3. **Given** I have filled in the order form, **when** I close it, **then** no order is placed and my cart is unchanged.
4. **Given** I have filled in the contact form, **when** I close it, **then** no message is sent.

## US-026: Use a password that meets the minimum standard

**As a** customer, **I want** my password to meet a minimum standard, **so that** my account is harder to break into.

**Needs confirmation:** BRD open question 6 asks which rules apply to usernames and passwords. No rule was seen on the site, so this story cannot be built or tested until the standard is defined.

**Acceptance criteria**

1. **Given** the business has defined a password standard, **when** I sign up with a password that does not meet it, **then** the sign up is rejected and no account is created.
2. **Given** the business has defined a password standard, **when** I sign up with a password that just meets it, **then** the account is created.
