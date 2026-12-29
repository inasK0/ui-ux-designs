# Raff (رفّ)

UX/UI design for an Arabic mobile app where neighbours lend each other books.

![Cover](screens/Cover.png)

## The six screens

From right to left: explore, book details, borrow request, handover chat, my shelf, add a book.

![All six screens](screens/Overview.png)

## User flow

![Five steps from opening the app to returning the book](screens/Flow.png)

## Wireframes

![Four structure decisions](screens/Wireframes.png)

## Design system

![Colours, type, buttons and book covers](screens/System.png)

## Main decisions

- The home screen is a real shelf, so books are visible before any search or sign-up.
- The owner appears before the request button, because people lend to people they trust.
- A request takes one screen: length, meeting place and a ready message.
- The handover time stays above the chat.
- Loan status always has text and a bar, never colour alone.

## Status

This is a concept. The names, books and covers are invented, and it has not been tested with users yet. The next step is to try the borrowing flow with five readers.

## Files

`build.py` writes every screen as an HTML page in `source/`, and `shoot.py` saves the pictures in `screens/`. GitHub Actions runs both when the design changes.

Designed with help from Claude (AI).
