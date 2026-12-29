# Test cases: Contact and About us

Stories: [contact-and-about-us.md](../Stories/contact-and-about-us.md). Requirements: [BRD.md](../BRD.md).

- **Basis:** "Observed" cases check what the site was seen to do. "Assumed" cases check expected behaviour that the business has not confirmed, so a failure may lead to a decision, not a defect.
- **Expected result:** the numbers match the step numbers.
- **Independence:** each case sets up its own data. Start with a new private browser window, and use only made-up details.

## Summary

| ID | Title | Story | Criteria | Priority | Type | Basis |
|---|---|---|---|---|---|---|
| [TC-CON-001](#tc-con-001-verify-that-a-visitor-can-fill-in-and-send-the-contact-form) | Verify that a visitor can fill in and send the contact form | US-027 | 1, 2 | Medium | Positive | Observed |
| [TC-CON-002](#tc-con-002-verify-that-a-contact-form-without-a-message-is-rejected) | Verify that a contact form without a message is rejected | US-028 | 1 | High | Negative | Assumed |
| [TC-CON-003](#tc-con-003-verify-that-a-contact-form-with-an-invalid-email-is-rejected) | Verify that a contact form with an invalid email is rejected | US-028 | 2 | High | Negative | Assumed |
| [TC-CON-004](#tc-con-004-verify-that-a-valid-message-reaches-the-store-unchanged) | Verify that a valid message reaches the store unchanged | US-028 | 3 | High | Positive | Assumed |
| [TC-CON-005](#tc-con-005-verify-that-the-company-video-plays-and-stops-when-about-us-is-closed) | Verify that the company video plays and stops when About us is closed | US-029 | 1, 2, 3 | Low | Positive | Observed |

## Test data

| Item | Value |
|---|---|
| Email | qa.tester@example.com |
| Invalid email | not-an-email |
| Name | Test Visitor |
| Message | Test message, please ignore |

## Test cases

### TC-CON-001: Verify that a visitor can fill in and send the contact form

| Field | Details |
|---|---|
| **TC ID** | TC-CON-001 |
| **Title** | Verify that a visitor can fill in and send the contact form |
| **Prerequisite** | Not logged in |
| **Description** | Checks the fields of the contact form and the thank-you message. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Contact<br>3. Enter the email, name and message from the test data<br>4. Send the form |
| **Expected result** | 1. The home page opens<br>2. The form asks for an email, name and message<br>3. The details are shown in the form<br>4. "Thanks for the message!!" is shown |

### TC-CON-002: Verify that a contact form without a message is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-CON-002 |
| **Title** | Verify that a contact form without a message is rejected |
| **Prerequisite** | Not logged in |
| **Description** | Checks that an empty message cannot be sent. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Contact, enter the email and name from the test data, and leave the message empty<br>3. Send the form |
| **Expected result** | 1. The home page opens<br>2. The message is empty<br>3. An error message is shown, and "Thanks for the message!!" is not shown |

### TC-CON-003: Verify that a contact form with an invalid email is rejected

| Field | Details |
|---|---|
| **TC ID** | TC-CON-003 |
| **Title** | Verify that a contact form with an invalid email is rejected |
| **Prerequisite** | Not logged in |
| **Description** | Checks that the email must be valid. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Contact, and enter the invalid email, and the name and message from the test data<br>3. Send the form |
| **Expected result** | 1. The home page opens<br>2. The details are shown in the form<br>3. An error message is shown, and "Thanks for the message!!" is not shown |

### TC-CON-004: Verify that a valid message reaches the store unchanged

| Field | Details |
|---|---|
| **TC ID** | TC-CON-004 |
| **Title** | Verify that a valid message reaches the store unchanged |
| **Prerequisite** | Not logged in. The store owner can look up received messages. **Blocked until then** |
| **Description** | Checks that the store receives exactly what the visitor sent. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open Contact, and enter the email and name from the test data, and the message followed by the date and time<br>3. Send the form<br>4. Ask the store owner to find the message |
| **Expected result** | 1. The home page opens<br>2. The details are shown in the form<br>3. "Thanks for the message!!" is shown<br>4. The message was received, and the email, name and text are exactly as sent |

### TC-CON-005: Verify that the company video plays and stops when About us is closed

| Field | Details |
|---|---|
| **TC ID** | TC-CON-005 |
| **Title** | Verify that the company video plays and stops when About us is closed |
| **Prerequisite** | Not logged in. The sound is on |
| **Description** | Checks the About us video from opening to closing. |
| **Steps** | 1. Open https://www.demoblaze.com/<br>2. Open About us<br>3. Start the video<br>4. Close About us while the video is playing |
| **Expected result** | 1. The home page opens<br>2. A video is shown<br>3. The video plays with moving pictures<br>4. About us closes, and no sound from the video is heard |
