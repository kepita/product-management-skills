<!-- Fictional. Design spec: Guided intake flow v2 (Customer Portal, mobile first) · Author: Luca Moretti · Last updated: Wed 20 Jan 2027 · For review -->

# Guided intake flow v2: design spec

> Fictional test data. Prototype link not included; screens described below. See the PRD for goals.

## S1: Choose the installation
- A grid of 12 icons (boiler, heat pump, air conditioning, elevator, …) with **no text labels**; the label appears on hover.
- "Other" is not offered.

## S2: Questions
- 4–8 questions per installation type, one per screen.
- **Every question is marked required (red asterisk).**
- Placeholder text inside the field is the only label ("Describe the noise…"); it disappears when typing.
- Helper text in light gray (#A0A0A0 on white).
- "Back" is a small arrow icon at the top left.

## S3: Photos
- The camera opens automatically when the screen loads.
- Up to 5 photos; thumbnails appear after upload.
- **If an upload fails, the thumbnail disappears**; there's no message.
- Files over 10 MB show "Error 413".
- No text about what happens to the photos.

## S4: Review and submit
- Answers listed; each question has a green tick or a red cross (colour only).
- The "Submit" button is greyed out until all questions are answered; no explanation why.

## S5: Confirmation
- "Thank you! Your intake has been received."
- No summary of what was sent, and no way to edit.

## Copy
- The title of S1 is "Select your installation taxonomy".

## Usability test (5 participants, 14–15 Jan 2027, moderated, remote)
- 3 of 5 couldn't tell some icons apart (heat pump versus air conditioning).
- 4 of 5 tried to skip a question they couldn't answer and got stuck.
- 2 of 5 had a photo vanish on a slow connection and thought it had been sent.
- 1 participant using a screen reader couldn't identify the icons at all.
- All 5 completed S5; 2 asked "did it send my photos?"
