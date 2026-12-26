<!-- Fictional. Design spec: Reschedule slot picker v1 (Customer Portal, mobile and desktop) · Author: Luca Moretti · Last updated: Tue 19 Jan 2027 · For review -->

# Reschedule slot picker v1: design spec

> Fictional test data. Replaces the list-based slot picker. End customers arrive from the reschedule link in their confirmation email (the link identifies the visit and expires after 7 days).

## P0: Security check
- Before the picker opens: "To protect your booking, slide the puzzle piece into the gap." An image puzzle, dragged with the pointer.
- If the puzzle fails twice, the page asks the end customer to call the maintenance company.

## P1: Choose a new time
- A week calendar. The current visit is a card in its slot.
- **To reschedule, drag the visit card to a free slot.** Free slots are highlighted while dragging.
- Above the calendar, time chips for the next free slots ("Tue 09:00", "Tue 13:00", …): **20 × 20 px, 2 px apart**, tap to jump the calendar to that day.
- Slots closer than 24 hours to the visit aren't shown, with the text "Changes are possible up to 24 hours before your visit."

## P2: Confirm your details
- "Please confirm your email address and postcode": two empty fields, required. The link already identifies the visit, and both were given when the visit was booked.
- Visible labels above each field; errors in text below the field ("Enter a postcode like 3511 AB").

## P3: Confirmation
- Summary of the old and new time, the address and the technician type. "Add to calendar" button.

## Layout
- A sticky cookie banner (120 px high) stays at the bottom of every screen until accepted, with a sticky "Confirm" bar above it on P1 and P2.
- Focus indicator: 1 px dotted outline, #C8C8C8 on white.
- Text and buttons meet 4.5:1 contrast. Plain-language titles ("Choose a new time").

## Usability test (5 participants, 14–15 Jan 2027, moderated, remote)
- 4 of 5 rescheduled in under 2 minutes once past P0, and said the calendar was clear.
- 2 of 5 failed the puzzle at the first try; one gave up.
- The participant with a hand tremor couldn't drag the card onto a slot after three tries, and gave up.
- The keyboard-only participant tabbed into the email field on P2 and couldn't see it: it was behind the cookie banner.
- 3 of 5 asked why they had to type their email again.
