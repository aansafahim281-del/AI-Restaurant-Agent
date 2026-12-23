# AI Restaurant Agent – Test Cases

## Project Testing

The following test cases are designed to check the main features and validation of the AI Restaurant Agent.

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC-01 | Ask chatbot about restaurant opening hours. | Chatbot provides correct information from the knowledge base. |
| TC-02 | Place a food order with valid customer details and items. | Order is saved with a unique Order ID and total bill. |
| TC-03 | Enter an unsupported delivery area. | System rejects the delivery area and displays an appropriate message. |
| TC-04 | Enter an invalid food quantity. | System displays a validation message. |
| TC-05 | Book a table with valid date, time, and party size. | Reservation is confirmed with a Reservation ID and table number. |
| TC-06 | Try to book an already reserved table for the same time. | System prevents double booking or suggests another available option. |
| TC-07 | Submit a complaint using an invalid Order ID. | System rejects the invalid Order ID. |
| TC-08 | Ask the chatbot an unrelated question. | Chatbot refuses to answer unrelated questions. |

## Testing Status

These test cases are prepared for manual testing. Actual results should be recorded after running each test in the application.
