<!-- Fictional Confluence export. Space: PROD · Page: PRD: Guided fault intake · Owner: Mira Jansen · Last updated: 17 Dec 2026 · Status: Approved (v1.0) -->

# PRD: Guided fault intake

## Summary
End customers and helpdesks report faults as free text today, so technicians often arrive without the right information, skills or parts. Guided intake asks a few questions per installation type, and lets the customer add photos, so dispatchers and technicians know what they're dealing with before the first visit.

## Problem and evidence
- Poor fault information is a main cause of second visits for two of six interviewed customers (P03, P05), and a contributing cause for P01 (Discovery interviews, Nov 2026).
- Where photos are provided, return visits "drop a lot" (P03); only about a third of tenants send one today.
- The portal collects free text only (`src/booking/intake.ts`); no installation type, model, error code or photos.

## Goals
1. Fewer second visits caused by missing fault information.
2. Dispatchers and technicians see structured fault information before the first visit.

## Non-goals
- Predicting which parts a job needs (separate discovery: parts-aware scheduling).
- AI diagnosis of faults from photos.
- Changing how dispatchers assign technicians.

## Success metrics
| Metric | Baseline | Target | By |
|---|---|---|---|
| Second visits with reason "missing information" | [TBD: needs reason list in Field app, see R7] | −30% | 6 months after launch |
| Bookings with a completed guided intake | 0% | 60% | 3 months after launch |
| Bookings with at least one photo | about 33% at P03 (stated) | 50% | 3 months after launch |

## Users
- **End customer** (tenant, facility manager) reporting a fault in the portal.
- **Helpdesk or dispatcher** entering a fault on the customer's behalf in Dispatch.
- **Technician** reading the intake in the Field app before driving out.
- **Service manager (admin)** configuring questions per installation type.

## Requirements
| ID | Requirement | Priority |
|---|---|---|
| R1 | The booking form asks the installation type first (e.g. heat pump, boiler, elevator, door), then 2–5 questions for that type (model, serial number if known, error code if shown, symptoms from a list, free text). | Must |
| R2 | Customers can add up to 5 photos (JPEG, PNG or HEIC, max 10 MB each), from camera or files. | Must |
| R3 | Intake answers and photos appear on the job in Dispatch and in the Field app before the visit. | Must |
| R4 | Admins configure installation types and their questions per customer company; a default set is provided for HVAC and elevators. | Must |
| R5 | Every question can be skipped; the form never blocks a booking. | Must |
| R6 | The whole flow meets WCAG 2.2 AA (European Accessibility Act). | Must |
| R7 | Technicians pick a structured reason when a job can't be completed (list replaces free text). | Should |
| R8 | Dispatchers can complete or edit the intake for phone bookings. | Should |

## Non-functional requirements
- **Privacy:** photos may show people, homes or documents. Store in the EU; delete 24 months after job close (same as Field photos); show a short notice before upload. DPIA screening needed (legal).
- **Performance:** the form loads in under 2 seconds on a 4G phone; photo upload shows progress and resumes on poor connections.
- **Availability:** same SLA as the portal (99.9%).

## Rollout
Behind the flag `guided_intake`. Beta with 3 customers (one HVAC, one elevator, one property maintenance) in February 2027, then all Pro and Enterprise customers.

## Dependencies and risks
- Reuses the Field app's photo storage (EU object store).
- Legal: DPIA screening for photos before beta.
- Risk: long forms lower completion; mitigation: max 5 questions per type, all skippable.

## Open questions
| Question | Owner | Due |
|---|---|---|
| Which installation types and questions for the default set? | Luca Moretti with 3 beta customers | 15 Jan 2027 |
| Do we need a per-photo consent text, or is the notice enough? | Legal (via Pieter de Wit) | 15 Jan 2027 |
| Should R7 ship in the same release? | Tom Berger | 8 Jan 2027 |
