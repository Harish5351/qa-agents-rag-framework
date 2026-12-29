# User stories: Contact and About us

Source: [BRD.md](../BRD.md), section 5, "Contact and About us".

**Observed** stories describe what the live site does today. **Assumed** stories describe expected behaviour that the business still needs to confirm.

| Story | Title | Requirement | Business requirement | Priority | Basis |
|---|---|---|---|---|---|
| [US-027](#us-027-send-a-message-to-the-store) | Send a message to the store | FR-024 | BR-006 | Medium | Observed |
| [US-028](#us-028-know-that-my-message-is-checked-and-delivered) | Know that my message is checked and delivered | FR-025 | BR-006 | High | Assumed |
| [US-029](#us-029-watch-the-company-video) | Watch the company video | FR-026 | BR-006 | Low | Observed |

"Visitor" means anyone using the site. A customer is a visitor with an account.

## US-027: Send a message to the store

**As a** visitor, **I want** to send a message to the store, **so that** I can ask a question or give feedback.

**Acceptance criteria**

1. **Given** I am on the site, **when** I open Contact, **then** the form asks for my email, name and message.
2. **Given** I have filled in the contact form, **when** I send it, **then** I see "Thanks for the message!!"

## US-028: Know that my message is checked and delivered

**As a** visitor, **I want** my message to be checked and delivered to the store, **so that** I can rely on the store receiving it.

**Needs confirmation:** BRD open question 4 asks whether contact messages are meant to be stored or sent to anyone. The error texts are not yet defined.

**Acceptance criteria**

1. **Given** I have opened Contact, **when** I send the form without a message, **then** it is rejected with a message.
2. **Given** I have opened Contact, **when** I send the form with an invalid email, **then** it is rejected with a message.
3. **Given** I have filled in the form correctly, **when** I send it, **then** the message reaches the store unchanged.

**Note:** the team has no access to the store's internal systems, so only the store owner can confirm criterion 3.

## US-029: Watch the company video

**As a** visitor, **I want** to watch a video about the company, **so that** I can learn about the store.

**Acceptance criteria**

1. **Given** I am on the site, **when** I open About us, **then** a video is shown.
2. **Given** the video is shown, **when** I start it, **then** it plays.
3. **Given** the video is playing, **when** I close About us, **then** it stops.
