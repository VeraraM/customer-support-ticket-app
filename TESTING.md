# Functional Test Checklist

This checklist is used to verify that the Customer Support Ticket App's required features work as expected.

## Test environment

- Application: Customer Support Ticket App
- Test type: Manual functional testing
- Database: SQLite (`tickets.db`)

## 1. Create a Ticket

| ID | Test scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| TC-01 | Open the create-ticket form | Navigate to the Create Ticket page. | The ticket creation form is displayed. | Tested |
| TC-02 | Create a ticket with valid details | Enter a name, valid email, subject and description; submit the form. | The ticket is created successfully and a confirmation or ticket details page is displayed. | Tested |
| TC-03 | Check that a new ticket is saved | Create a ticket, then open the tickets list or refresh the page. | The new ticket appears in the list and its details are retained. | Tested |
| TC-04 | Submit the form with required fields empty | Leave required fields blank and submit the form. | The application prevents submission or displays validation errors. | Tested |
| TC-05 | Enter an invalid email address | Enter an incorrectly formatted email address and submit the form. | The application rejects the invalid email address or displays a validation message. | Tested |

## 2. View Tickets

| ID | Test scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| TC-06 | View the tickets list | Navigate to the Tickets page. | The list of saved tickets is displayed. | Tested |
| TC-07 | Check ticket information in the list | Compare a listed ticket with the details entered when it was created. | The ticket ID, subject and status (and any other displayed fields) are correct. | Tested |
| TC-08 | Open a ticket | Select the View link for a ticket. | The correct ticket's details page opens. | Tested |
| TC-09 | Open a ticket that does not exist | Enter or navigate to a ticket ID that is not in the database. | The application displays an appropriate not-found response or message. | Tested |
| TC-10 | Check Count ticket | Press Count Tickets button to see counting. | The application shows correct counting for tickets depending on its status or for all of them. | Tested |

## 3. Edit a Ticket

| ID | Test scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| TC-11 | Open the edit form | Select Edit for an existing ticket. | The edit form opens with the ticket's current information pre-filled. | Tested |
| TC-12 | Update ticket details | Change one or more editable fields and save the form. | The application confirms the update and displays the updated information. | Tested |
| TC-13 | Check that changes persist | Refresh the page or return to the tickets list and reopen the ticket. | The updated information is still displayed. | Tested |
| TC-14 | Try to edit a non-existent ticket | Navigate to the edit page using an ID that does not exist. | The application displays an appropriate not-found response or message. | Tested |

## 4. Ticket Status

| ID | Test scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| TC-15 | Check the default status | Create a new ticket without changing its status. | The ticket status is set to `Open` by default. | Tested |
| TC-16 | Update the ticket status | Change an existing ticket's status to another status supported by the application and save. | The selected status is displayed for the ticket. | Tested |
| TC-17 | Check that the status persists | Refresh the page or reopen the ticket. | The updated status remains saved. | Tested |

## Test result summary

- Total test cases: 17
- Passed: 17
- Failed: 0
- Tested: 17

## Notes

- Run each test against the application and record the actual result.
- Change the status from `Not tested` to `Pass` or `Fail` only after performing the test.
- If a feature is not implemented or is not required, mark its test cases as `Not applicable`.
