# Functional Test Checklist

This checklist is used to verify that the Customer Support Ticket App's required features work as expected.

## Test environment

- Application: Customer Support Ticket App
- Test type: Manual functional testing
- Database: SQLite (`tickets.db`)

## 1. Create a Ticket

| ID | Test scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| TC-01 | Open the create-ticket form | Navigate to the Create Ticket page. | The ticket creation form is displayed. | Not tested |
| TC-02 | Create a ticket with valid details | Enter a name, valid email, subject and description; submit the form. | The ticket is created successfully and a confirmation or ticket details page is displayed. | Not tested |
| TC-03 | Check that a new ticket is saved | Create a ticket, then open the tickets list or refresh the page. | The new ticket appears in the list and its details are retained. | Not tested |
| TC-04 | Submit the form with required fields empty | Leave required fields blank and submit the form. | The application prevents submission or displays validation errors. | Not tested |
| TC-05 | Enter an invalid email address | Enter an incorrectly formatted email address and submit the form. | The application rejects the invalid email address or displays a validation message. | Not tested |

## 2. View Tickets

| ID | Test scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| TC-06 | View the tickets list | Navigate to the Tickets page. | The list of saved tickets is displayed. | Not tested |
| TC-07 | Check ticket information in the list | Compare a listed ticket with the details entered when it was created. | The ticket ID, subject and status (and any other displayed fields) are correct. | Not tested |
| TC-08 | Open a ticket | Select the View link for a ticket. | The correct ticket's details page opens. | Not tested |
| TC-09 | Open a ticket that does not exist | Enter or navigate to a ticket ID that is not in the database. | The application displays an appropriate not-found response or message. | Not tested |

## 3. Edit a Ticket

| ID | Test scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| TC-10 | Open the edit form | Select Edit for an existing ticket. | The edit form opens with the ticket's current information pre-filled. | Not tested |
| TC-11 | Update ticket details | Change one or more editable fields and save the form. | The application confirms the update and displays the updated information. | Not tested |
| TC-12 | Check that changes persist | Refresh the page or return to the tickets list and reopen the ticket. | The updated information is still displayed. | Not tested |
| TC-13 | Try to edit a non-existent ticket | Navigate to the edit page using an ID that does not exist. | The application displays an appropriate not-found response or message. | Not tested |

## 4. Ticket Status

| ID | Test scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| TC-14 | Check the default status | Create a new ticket without changing its status. | The ticket status is set to `Open` by default. | Not tested |
| TC-15 | Update the ticket status | Change an existing ticket's status to another status supported by the application and save. | The selected status is displayed for the ticket. | Not tested |
| TC-16 | Check that the status persists | Refresh the page or reopen the ticket. | The updated status remains saved. | Not tested |

## Test result summary

- Total test cases: 16
- Passed: To be completed
- Failed: To be completed
- Not tested: 16

## Notes

- Run each test against the application and record the actual result.
- Change the status from `Not tested` to `Pass` or `Fail` only after performing the test.
- If a feature is not implemented or is not required, mark its test cases as `Not applicable`.
