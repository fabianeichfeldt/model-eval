# Tideline project notebook

Organisation: Kestrel Bay Ferry Cooperative (KBFC), a member-owned operator of eight lake and sound ferry routes.
Project: Tideline, the rebuild of the ticketing app, web booking, kiosks and crew validation app.
Maintained by: Sunniva Halvorsen (project manager). Everyone on the team may append.

## Conventions
- Every entry has an ISO date (YYYY-MM-DD) in its heading or table header. That date is when the meeting, email or decision happened.
- Entries are NOT guaranteed to be in file order. The log was appended as things were filed. Some minutes were filed late, and a few sections were pasted at the top or the bottom for visibility. Always go by the date on the entry.
- Decisions carry a D-number. A later decision replaces an earlier one on the same topic, whichever sits higher in the file.
- Drafts, proposals and quoted vendor estimates are recorded here for reference. Only decisions and approved minutes change the state of the project.
- Abbreviations: UAT = user acceptance testing, QA = quality assurance, PITR = point-in-time recovery, R-nn = risk register id, D-nn = decision id.

## Section 0: Late-filed and recently pasted items
These were pasted at the top so that newcomers see them first. They have not been merged into the chronological log below.


### 2026-12-03 PMO flash note
From Sunniva Halvorsen to the steering committee.
- Items marked (*) changed since the last flash. Updated upcoming milestones:

| ID | Milestone | Date |
|---|---|---|
| M5 | UAT start (*) | 2027-01-11 |
| M5a | Accessibility fixes complete | 2026-12-18 |
| M6 | Release candidate | to be re-planned |

(*) UAT start moves to 2027-01-11 (was 2026-12-14) because the accessibility fixes and the validation app offline mode need three more weeks.
Accessibility: round 1 completed, 6 of the 9 major findings fixed, retest pending. Clearview Access confirmed the retest date of 2027-02-02; the earlier tentative date 2027-01-19 is released.
No other changes to report this week.


### 2026-11-16 Correction to the 2026-11-09 entry (D-031)
Lotte found a transcription error in the D-031 entry of 2026-11-09. Quayside's signed confirmation gives a fee of 1.05% plus EUR 0.07 per transaction, not 1.0% plus EUR 0.08. Everything else in D-031 stands. Please use the corrected figures.


### 2026-10-27 Steering committee minutes (late-filed)
Present: Tobias Reinholt (chair), Sunniva Halvorsen, Lotte Vandermeer, Hanne Kowalczyk, Giorgos Pellman, Emeka Brandt.
1. Minutes of 2026-09-29 approved.
2. With the phased migration agreed in August and the pilot stable on four routes, the go-live date moves forward from 2027-05-10 to 2027-04-26.
3. Milestone plan v3: UAT start moves from 2026-12-07 to 2026-12-14.
4. Lotte: spend to date EUR 742,000, on plan against the approved budget.



## Section 1: Project log (appended as filed, roughly by date)

### 2026-01-09 Weekly status, sprint 1
Done:
- Finished 11 customer interviews at Pellham; transcripts filed in the research folder.
- Agreed endpoint naming and error format for the vehicle deck selector with Sunniva.
- CI pipeline skeleton and code signing for the iOS and Android builds set up.
- Wireframes for the gift voucher redemption reviewed with Tobias; two layout options kept for testing.
In progress:
- booking flow: second iteration under way, estimate 20 days.
- Tidying the backlog: 24 stale tickets closed.
Waiting on:
- Calendar clash: the steering preparation overlaps with a depot safety drill.
Numbers: velocity 22 points, open defects 55, automated tests 269, crash-free sessions in the test group 98.4%.

### 2026-01-14 Chat excerpt, #tideline-dev
[14:49] Giorgos: the harbour office wants to know if the app shows the quay number
[14:54] Wen: yes on the departure card, I will send a mock

### 2026-01-16 Weekly status, sprint 2
Done:
- Data dictionary for the legacy ticket database drafted by Emeka, 26 tables documented.
- Wireframes for the analytics events reviewed with Emeka; two layout options kept for testing.
- Agreed endpoint naming and error format for the customer service console with Ingrid.
- Threat-model workshop held for the price calculator; 499 follow-up items logged.
In progress:
- Writing the runbook section for the season-pass wallet.
- vehicle length tiers: review comments from Lotte being addressed.
Numbers: velocity 45 points, open defects 12, automated tests 326, crash-free sessions in the test group 96.9%.

### 2026-01-20 Kickoff meeting and board-approved baseline
Attendees: Mira Anselm (chair), Sunniva Halvorsen, Emeka Brandt, Lotte Vandermeer, Giorgos Pellman, Wen Zhao-Ferreira, Hanne Kowalczyk (first half), Ingrid Faulkner (Brightwater Digital, guest).

Baseline approved by the board on 2026-01-15 and confirmed today:
- Project owner: Mira Anselm, Head of Operations.
- Total project budget: EUR 1,200,000 (incl. 8% contingency).
- Go-live date: 2027-03-15.
- Pilot: 3 pilot routes (Harrowgate-Quill Island, Alder Sound-Pellham, Greywater Crossing).
- Hosting: the new back end runs in the cooperative's own server room at the Harrowgate depot.
- Payment provider: open, RFP to be issued by 2026-01-30.
- Scope baseline: booking and payment, season passes, vehicle deck booking, bike reservation module, group bookings, loyalty stamps, push notifications, staff validation app, kiosk refresh.
- Top open risk (R-02): late delivery of the new kiosk hardware from Marlin Kiosk Systems.
- Accessibility: audit not yet commissioned.
- Next milestone: vendor selection, 2026-02-27.
Action: Sunniva to circulate the notebook conventions (every entry gets an ISO date, decisions get a D-number).

### 2026-01-23 Weekly status, sprint 2
Done:
- Clickable prototype of the account and login tested with 16 passengers at Harrowgate.
- Data dictionary for the legacy ticket database drafted by Anika, 28 tables documented.
- Agreed endpoint naming and error format for the gift voucher redemption with Dev Rao.
- Finished 40 customer interviews at Quill Island; transcripts filed in the research folder.
In progress:
- QR ticket renderer: waiting for the final copy from the communications team.
- Writing the runbook section for the season-pass wallet.
Waiting on:
- Access to the timetable system for the new analyst account is pending.
Numbers: velocity 44 points, open defects 16, automated tests 377, crash-free sessions in the test group 99.8%.

### 2026-01-26 Chat excerpt, #tideline-dev
[15:40] Dev Rao: emulator images updated, please pull the latest tooling
[15:44] Anika: done, thanks

### 2026-01-27 RFP issued for payment services
RFP sent to three providers with a response deadline of 2026-02-06. Requirements: card and wallet payments, 3-D Secure 2, refunds via API, settlement reports in CSV, EU data residency, certification support.

### 2026-01-30 Weekly status, sprint 3
Done:
- Agreed endpoint naming and error format for the language switcher with Sunniva.
- Clickable prototype of the season-pass wallet tested with 35 passengers at Pellham.
- Wireframes for the delay banner reviewed with Hanne; two layout options kept for testing.
- Inventory of the legacy app's screens completed: 12 screens, 502 candidates for removal.
In progress:
- Tidying the backlog: 34 stale tickets closed.
- Planning the next sprint with Hanne; capacity is reduced by 18 days (leave).
Waiting on:
- Calendar clash: the steering preparation overlaps with a depot safety drill.
Numbers: velocity 36 points, open defects 69, automated tests 427, crash-free sessions in the test group 99.0%.

### 2026-02-03 Decision D-003: payment provider selected
Three bids were scored by Lotte, Emeka and Giorgos: Quayside Payments, Lumen Pay, Tidewater Clearing. Scoring sheet is in the shared drive (weights: fees 30, integration effort 25, support 20, certification track record 25).
- Quayside Payments scored 81, Lumen Pay 74, Tidewater Clearing 62.
- Decision: Quayside Payments is the payment provider. Fee 1.1% plus EUR 0.08 per transaction, 3-D Secure 2 included.
- Contract draft to go to legal by 2026-02-13.
Decided by: Mira Anselm. Recorded by Sunniva.

### 2026-02-04 Chat excerpt, #tideline-dev
[13:59] Wen: the new spacing on the timetable API looks off on the narrow phones
[14:05] Sunniva: can you drop a screenshot in the design channel?

### 2026-02-06 Weekly status, sprint 3
Done:
- Passenger survey results compiled: 15 responses, top complaint is slow checkout.
- Data dictionary for the legacy ticket database drafted by Emeka, 31 tables documented.
- CI pipeline skeleton and code signing for the iOS and Android builds set up.
- Agreed endpoint naming and error format for the booking flow with Emeka.
In progress:
- QR ticket renderer: waiting for the final copy from the communications team.
- departure board widget: review comments from Wen being addressed.
Numbers: velocity 39 points, open defects 39, automated tests 471, crash-free sessions in the test group 97.0%.

### 2026-02-10 Steering committee minutes
Present: Mira Anselm, Sunniva Halvorsen, Lotte Vandermeer, Hanne Kowalczyk, Giorgos Pellman.
1. D-006 Data migration approach: big-bang cutover over one low-traffic weekend, with the season-pass database imported in a single run. Rationale: one switch, no dual operation of the old and new app.
2. D-007 Fares: all fares rise by 6% on the go-live date. Rationale: fuel and crew cost; the last increase was in 2024.
3. Budget workbook v0.3 was shared as a draft (see Appendix B). Lotte notes it still carries the pre-board figures and must not be quoted externally.
4. The vendor selection milestone stays at 2026-02-27.

### 2026-02-13 Sprint review notes
Demoed: language switcher, season-pass wallet and address autocomplete. Emeka wants the price breakdown one tap earlier; Emeka asked for a larger tap target. Attendance 13. Next review in two weeks.

### 2026-02-13 Weekly status, sprint 4
Done:
- Data dictionary for the legacy ticket database drafted by Tobias, 30 tables documented.
- CI pipeline skeleton and code signing for the iOS and Android builds set up.
- Wireframes for the push notification service reviewed with Wen; two layout options kept for testing.
- Finished 15 customer interviews at Tarn Narrows; transcripts filed in the research folder.
In progress:
- QR ticket renderer: waiting for the final copy from the communications team.
- Planning the next sprint with Sunniva; capacity is reduced by 6 days (leave).
Numbers: velocity 26 points, open defects 35, automated tests 494, crash-free sessions in the test group 98.6%.

### 2026-02-13 Chat excerpt, #tideline-dev
[08:22] Giorgos: a passenger asked at Quill Island whether pets can be added to a booking, any plan?
[08:27] Sunniva: not in this release, I will note it for later
[08:28] Dev Rao: emulator images updated, please pull the latest tooling
[08:33] Anika: done, thanks

### 2026-02-16 Chat excerpt, #tideline-dev
[09:07] Hanne: can I get a one-page summary for the audit committee by Friday?
[09:16] Sunniva: yes, I will send a draft tomorrow

### 2026-02-17 Risk review (monthly)
Top five by score, as discussed by Mira, Sunniva, Giorgos and Emeka:
1. R-02 Kiosk hardware delivery: Marlin quotes a 22-week lead time; any slip hits the pilot. Score 16. This is the top risk.
2. R-04 Key-person dependency on the lead developer. Score 12.
3. R-05 Timetable data quality from the legacy system. Score 12.
4. R-06 App store review delays. Score 9.
5. R-08 Seasonal staff training window. Score 8.
Mitigation for R-02: Giorgos asks Marlin for a staged delivery of 4 units per pier group.

### 2026-02-18 Research readout: passenger interviews
Sunniva and Wen presented findings from 29 interviews. Top themes: slow checkout at peak, unclear refund rules, no way to see the next departure at a glance, anxiety about whether the vehicle fits. Quotes anonymised and stored in the research folder.

### 2026-02-18 Chat excerpt, #tideline-dev
[10:35] Giorgos: a passenger asked at Drumlin whether pets can be added to a booking, any plan?
[10:41] Sunniva: not in this release, I will note it for later

### 2026-02-18 Chat excerpt, #tideline-dev
[10:27] Giorgos: crew at Pellham asked when they get the new handhelds
[10:28] Sunniva: not before the training week, I will confirm the date
[10:31] Emeka: pushed a fix for the timezone bug in departure times, summer time was off by one hour
[10:33] Anika: retesting now

### 2026-02-20 Weekly status, sprint 4
Done:
- Data dictionary for the legacy ticket database drafted by Ingrid, 3 tables documented.
- Finished 30 customer interviews at Drumlin; transcripts filed in the research folder.
- Inventory of the legacy app's screens completed: 15 screens, 423 candidates for removal.
- CI pipeline skeleton and code signing for the iOS and Android builds set up.
In progress:
- Tidying the backlog: 13 stale tickets closed.
- Writing the runbook section for the QR ticket renderer.
Waiting on:
- Access to the timetable system for the new analyst account is pending.
Numbers: velocity 42 points, open defects 46, automated tests 528, crash-free sessions in the test group 99.1%.

### 2026-02-20 Chat excerpt, #tideline-dev
[11:54] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[11:57] Tobias: thanks, I will join late
[12:03] Anika: who owns the refund edge cases for part-paid tickets?
[12:08] Emeka: me, ticket is already assigned

### 2026-02-23 Chat excerpt, #tideline-dev
[15:40] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[15:47] Tobias: thanks, I will join late
[15:48] Anika: who owns the refund edge cases for part-paid tickets?
[15:50] Emeka: me, ticket is already assigned

### 2026-02-24 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-320 | Account and login truncates long vehicle plates | minor | Emeka | in progress |
| TD-505 | Delay banner crashes on resume from background | low | Anika | in progress |
| TD-939 | Season-pass wallet crashes on resume from background | medium | Wen | won't fix |
| TD-866 | Gift voucher redemption double-submits on slow connections | minor | Wen | open |
| TD-923 | Timetable api shows the wrong departure time after midnight | minor | Sunniva | open |
Triage chaired by Anika; 4 tickets re-labelled.

### 2026-02-24 Operations liaison meeting
Present: Giorgos Pellman, Sunniva Halvorsen, crew representatives from three piers.
- Crew asked for larger text on the validation screen because of sun glare on deck.
- Winter timetable changes take effect on 2026-03-02; the legacy app will be updated manually.
- Lost-property flow is out of scope for now, noted for a later release.
- Next liaison meeting in six weeks.

### 2026-02-24 Chat excerpt, #tideline-dev
[16:15] Hanne: please do not forward the draft numbers outside the steering group
[16:18] Lotte: understood

### 2026-02-27 Weekly status, sprint 5
Done:
- Agreed endpoint naming and error format for the timetable API with Lotte.
- CI pipeline skeleton and code signing for the iOS and Android builds set up.
- Clickable prototype of the QR ticket renderer tested with 39 passengers at Greywater.
- Wireframes for the timetable API reviewed with Giorgos; two layout options kept for testing.
In progress:
- language switcher: waiting for the final copy from the communications team.
- Planning the next sprint with Lotte; capacity is reduced by 36 days (leave).
Numbers: velocity 29 points, open defects 16, automated tests 544, crash-free sessions in the test group 96.1%.

### 2026-03-06 Sprint review notes
Demoed: receipt emails, refund workflow and timetable API. Lotte raised a concern about colour contrast in sunlight; Anika liked the new animation but wants it shorter. Attendance 8. Next review in two weeks.

### 2026-03-06 Weekly status, sprint 5
Done:
- Inventory of the legacy app's screens completed: 16 screens, 854 candidates for removal.
- Agreed endpoint naming and error format for the customer service console with Sunniva.
- Passenger survey results compiled: 30 responses, top complaint is slow checkout.
- Design tokens (colours, spacing, type scale) published in the shared library.
In progress:
- Writing the runbook section for the receipt emails.
- timetable API: second iteration under way, estimate 10 days.
Numbers: velocity 38 points, open defects 18, automated tests 589, crash-free sessions in the test group 98.2%.

### 2026-03-09 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-481 | Qr ticket renderer fails to save the language choice | medium | Anika | open |
| TD-122 | Qr ticket renderer double-submits on slow connections | low | Wen | open |
| TD-194 | Account and login shows the wrong departure time after midnight | minor | Wen | open |
| TD-272 | Address autocomplete does not announce errors to the screen reader | low | Wen | fixed |
| TD-130 | Vehicle length tiers opens the keyboard over the pay button | medium | Emeka | in progress |
| TD-319 | Season-pass wallet loses the selected quay after rotation | major | Wen | open |
| TD-135 | Session timeout handling fails to save the language choice | medium | Emeka | needs info |
| TD-402 | Departure board widget does not announce errors to the screen reader | medium | Wen | open |
Triage chaired by Anika; 3 tickets re-labelled.

### 2026-03-10 Accessibility audit planning
Corinne Abbott (Clearview Access) presented the audit method: expert review plus tests with screen reader and switch-control users, two rounds.
- Clearview Access is commissioned for the accessibility audit; first-round window 2026-10-12 to 2026-10-23.
- No audit work has been done yet. Wen to prepare a component inventory by August.
- Fee: EUR 38,500 for two rounds (inside the baseline budget).

### 2026-03-16 Chat excerpt, #tideline-dev
[16:31] Hanne: please do not forward the draft numbers outside the steering group
[16:36] Lotte: understood
[16:40] Emeka: the push provider rate-limits us at 600 per minute, fine for now
[16:43] Dev Rao: we should batch anyway, ticket opened
[16:44] Wen: contrast checker says the grey on the staff validation app fails, switching to the darker token
[16:51] Anika: thanks, I will recheck

### 2026-03-17 Legal and data protection check-in
Present: Sunniva Halvorsen, Lotte Vandermeer, the cooperative's data protection officer.
- Privacy notice for the app must name all processors; list to come from Emeka.
- Retention for booking data: 24 months, then anonymise. Agreed.
- Analytics events must not carry names or email addresses.
- Cookie banner not needed for the native apps, still needed for the web booking page.

### 2026-03-20 Weekly status, sprint 6
Done:
- Finished 18 customer interviews at Tarn Narrows; transcripts filed in the research folder.
- Clickable prototype of the season-pass wallet tested with 12 passengers at Tarn Narrows.
- CI pipeline skeleton and code signing for the iOS and Android builds set up.
- Passenger survey results compiled: 20 responses, top complaint is slow checkout.
In progress:
- language switcher: second iteration under way, estimate 15 days.
- booking flow: waiting for the final copy from the communications team.
Waiting on:
- Waiting on test accounts from the payment provider's sandbox (20 working days so far).
Numbers: velocity 24 points, open defects 65, automated tests 598, crash-free sessions in the test group 97.1%.

### 2026-03-23 Chat excerpt, #tideline-dev
[15:19] Giorgos: handheld battery lasts about five hours in the cold, crew shifts are eight
[15:28] Emeka: noted, we will reduce the screen refresh

### 2026-03-24 Legacy system walkthrough
Emeka and Dev Rao walked through the old ticket database. Findings: three different date formats, season passes stored as free text in 14% of rows, duplicate customer records. A clean-up script is planned before any migration.

### 2026-03-25 Test cycle report
Test cycle 1, run by Anika on build 0.44.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Address autocomplete | 34 | 29 | 0 |
| Gift voucher redemption | 36 | 36 | 3 |
| Price calculator | 21 | 20 | 4 |
| Session timeout handling | 31 | 25 | 1 |
| Season-pass wallet | 59 | 58 | 1 |
Exploratory sessions: 7. Retest of fixed defects completed by Dev Rao.

### 2026-03-27 Weekly status, sprint 7
Done:
- Agreed endpoint naming and error format for the account and login with Tobias.
- Finished 27 customer interviews at Alder Sound; transcripts filed in the research folder.
- Wireframes for the delay banner reviewed with Dev Rao; two layout options kept for testing.
- Threat-model workshop held for the QR ticket renderer; 561 follow-up items logged.
In progress:
- Writing the runbook section for the analytics events.
- analytics events: review comments from Dev Rao being addressed.
Waiting on:
- Test data for refunds is incomplete; Hanne is preparing more.
Numbers: velocity 38 points, open defects 62, automated tests 631, crash-free sessions in the test group 95.5%.

### 2026-03-28 Sprint review notes
Demoed: gift voucher redemption, vehicle length tiers and session timeout handling. Anika raised a concern about colour contrast in sunlight; Lotte asked for a dark mode, parked. Attendance 7. Next review in two weeks.

### 2026-03-30 Chat excerpt, #tideline-dev
[08:23] Emeka: anyone else seeing the staging login loop on Android 12?
[08:30] Anika: yes, started after yesterday's build, I will bisect
[08:37] Wen: the new spacing on the timetable API looks off on the narrow phones
[08:38] Sunniva: can you drop a screenshot in the design channel?

### 2026-03-31 Quoted email: Marlin Kiosk Systems
From: Hester Vandam <hester.vandam@marlin.example.com>
To: Giorgos Pellman
> Dear Giorgos, the enclosure variant you asked about is available in anthracite or white. Unit price stays at EUR 2,980 for orders above 20 units. Delivery times quoted in our offer assume the order is confirmed by 2026-04-15. Kind regards, Hester

### 2026-04-03 Weekly status, sprint 7
Done:
- Spike on caching departure data completed; recommendation written up by Dev Rao.
- Staging environment rebuilt from scratch to prove the deployment scripts.
- Added structured logging and trace ids to the staff validation app.
- Design review of the booking flow with Sunniva: spacing and contrast adjustments.
In progress:
- receipt emails: second iteration under way, estimate 7 days.
- Tidying the backlog: 27 stale tickets closed.
Numbers: velocity 45 points, open defects 64, automated tests 639, crash-free sessions in the test group 96.1%.

### 2026-04-06 Chat excerpt, #tideline-dev
[16:38] Dev Rao: pull request for the timetable API is up, small one, please review
[16:39] Emeka: looking now
[16:44] Anika: can we freeze the test data before the demo? someone keeps resetting it
[16:53] Sunniva: I will announce a freeze window

### 2026-04-08 Hosting workshop (notes)
Attendees: Tobias Reinholt, Emeka Brandt, Giorgos Pellman, Sunniva Halvorsen, Joss Marlowe (Skerry Hosting, by video).
- Skerry Hosting proposed a hybrid set-up: keep the booking database in colocation racks at their site and run the stateless services in the depot server room, EUR 6,400 per month.
- Emeka's concern: two sites double the operational work for a team of three.
- Outcome: proposal tabled, no vote taken and no follow-up requested. The hybrid option is not pursued. The depot server room remains the working assumption until the budget review.

### 2026-04-10 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-240 | Receipt emails double-submits on slow connections | low | Lotte | open |
| TD-745 | Gift voucher redemption ignores the system font size | minor | Wen | needs info |
| TD-467 | Departure board widget shows a stale delay banner | medium | Anika | won't fix |
| TD-614 | Account and login does not announce errors to the screen reader | major | Emeka | open |
| TD-426 | Session timeout handling double-submits on slow connections | minor | Anika | open |
| TD-928 | Departure board widget shows a stale delay banner | major | Lotte | open |
| TD-263 | Push notification service double-submits on slow connections | low | Emeka | in progress |
| TD-646 | Vehicle deck selector ignores the system font size | minor | Lotte | fixed |
Triage chaired by Anika; 7 tickets re-labelled.

### 2026-04-10 Weekly status, sprint 8
Done:
- Staging environment rebuilt from scratch to prove the deployment scripts.
- Migrated the delay banner to the new design tokens.
- Design review of the delay banner with Tobias: spacing and contrast adjustments.
- departure board widget implemented behind a feature flag; 13 unit tests added.
In progress:
- staff validation app: waiting for the final copy from the communications team.
- Planning the next sprint with Wen; capacity is reduced by 7 days (leave).
Waiting on:
- Access to the timetable system for the new analyst account is pending.
Numbers: velocity 25 points, open defects 54, automated tests 691, crash-free sessions in the test group 96.8%.

### 2026-04-13 Chat excerpt, #tideline-dev
[12:55] Anika: who owns the refund edge cases for part-paid tickets?
[13:00] Emeka: me, ticket is already assigned
[13:09] Lotte: does anyone know the licence cost for the map component?
[13:13] Dev Rao: it is open source, no cost, but we need to credit it

### 2026-04-14 Steering committee minutes
Present: Mira Anselm, Tobias Reinholt, Sunniva Halvorsen, Lotte Vandermeer, Hanne Kowalczyk, Giorgos Pellman.
1. Minutes of 2026-02-10 approved without changes. Open actions: legal review of the Quayside contract draft (Lotte, done), kiosk site survey (Giorgos, 5 of 8 piers surveyed).
2. Brightwater reported velocity of 31 points per sprint over the last six sprints and flagged that two senior developers are on leave in August.
3. Design: the component library reached 60 components; Wen asks that no new components are added without a design review. Design sign-off milestone confirmed for 2026-04-30.
4. Lotte reports spend to date: EUR 118,000, in line with the plan.
5. Ownership: Mira Anselm moves to the fleet renewal programme with immediate effect. Tobias Reinholt, Head of Digital Services, becomes project owner of Tideline from today. Mira stays on the steering committee as an advisor.
6. Scope: to protect the budget, the bike reservation module is dropped from the release scope. Wen to remove it from the design files; the vehicle deck flow is unaffected.
7. Risk register: no changes this month. Next review in four weeks.
8. Any other business: the harbour authority asked for the app's colour palette to avoid the buoy-marker orange. Noted.

### 2026-04-17 Weekly status, sprint 8
Done:
- Migrated the receipt emails to the new design tokens.
- Design review of the departure board widget with Sunniva: spacing and contrast adjustments.
- Release notes template agreed; first draft written by Tobias.
- customer service console implemented behind a feature flag; 34 unit tests added.
In progress:
- vehicle length tiers: review comments from Anika being addressed.
- gift voucher redemption: second iteration under way, estimate 11 days.
Waiting on:
- Test data for refunds is incomplete; Anika is preparing more.
Numbers: velocity 22 points, open defects 25, automated tests 710, crash-free sessions in the test group 97.9%.

### 2026-04-19 Sprint review notes
Demoed: session timeout handling, address autocomplete and delay banner. Wen liked the new animation but wants it shorter; Wen noticed the copy still says 'trip' instead of 'sailing'. Attendance 9. Next review in two weeks.

### 2026-04-20 Chat excerpt, #tideline-dev
[08:58] Dev Rao: emulator images updated, please pull the latest tooling
[08:59] Anika: done, thanks

### 2026-04-21 Communications sync
- Working title for the public app: "Kestrel Bay Tickets". Naming survey to go out in May.
- Passengers will be told about the new app through posters on board and a newsletter in the spring.
- Giorgos asks that the poster text be tested with crews first.
- Wen to supply two illustration directions.

### 2026-04-24 Weekly status, sprint 9
Done:
- Added structured logging and trace ids to the QR ticket renderer.
- Release notes template agreed; first draft written by Wen.
- Load test of the booking flow with 5 simulated users per minute: median response 892 ms.
- Contract tests between the app and the timetable API now run on every merge.
In progress:
- language switcher: second iteration under way, estimate 39 days.
- session timeout handling: review comments from Emeka being addressed.
Numbers: velocity 39 points, open defects 10, automated tests 724, crash-free sessions in the test group 97.4%.

### 2026-04-27 Test cycle report
Test cycle 2, run by Anika on build 0.69.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Booking flow | 56 | 50 | 0 |
| Session timeout handling | 32 | 30 | 4 |
| Departure board widget | 37 | 32 | 2 |
| Timetable api | 45 | 42 | 2 |
| Season-pass wallet | 47 | 45 | 1 |
Exploratory sessions: 4. Retest of fixed defects completed by Dev Rao.

### 2026-04-27 Chat excerpt, #tideline-dev
[18:06] Lotte: does anyone know the licence cost for the map component?
[18:15] Dev Rao: it is open source, no cost, but we need to credit it
[18:21] Wen: uploaded the final icons for the gift voucher redemption
[18:26] Sunniva: great, merging them tonight
[18:30] Dev Rao: pull request for the analytics events is up, small one, please review
[18:36] Emeka: looking now

### 2026-04-28 Design review: booking flow
Wen presented the booking flow in six screens. Decisions: a single page for vehicle details, price shown in a sticky footer, no account required for single tickets. Anika asked for a test on small phones.

### 2026-05-01 Weekly status, sprint 9
Done:
- Release notes template agreed; first draft written by Emeka.
- Staging environment rebuilt from scratch to prove the deployment scripts.
- Fixed 25 defects from the internal build, mostly layout problems on small phones.
- Refactored the account and login after review by Sunniva; removed 35 lines of duplicated code.
In progress:
- language switcher: second iteration under way, estimate 30 days.
- delay banner: review comments from Lotte being addressed.
Waiting on:
- Test data for refunds is incomplete; Wen is preparing more.
Numbers: velocity 35 points, open defects 24, automated tests 749, crash-free sessions in the test group 98.4%.

### 2026-05-06 Steering committee minutes
Present: Tobias Reinholt (chair), Sunniva Halvorsen, Giorgos Pellman, Lotte Vandermeer, Rurik Dahl (board chair, guest).
1. Pilot: the board wants broader exposure before go-live. Pilot grows from 3 to 5 routes by adding Skellmoor-Drumlin and Tarn Narrows-Pellham.
2. Giorgos confirms crews on both new routes have been briefed.
3. Brightwater to update the test plan for five routes.
4. Next milestone: design sign-off was accepted on 2026-04-30; the next one is the first internal build on 2026-06-12.

### 2026-05-07 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-342 | Address autocomplete renders the price with too many decimals | low | Anika | won't fix |
| TD-128 | Price calculator fails to save the language choice | medium | Emeka | won't fix |
| TD-292 | Departure board widget shows a stale delay banner | major | Emeka | fixed |
| TD-138 | Qr ticket renderer crashes on resume from background | minor | Lotte | open |
| TD-120 | Delay banner hangs when the timetable is empty | minor | Anika | won't fix |
| TD-306 | Timetable api renders the price with too many decimals | low | Emeka | in progress |
Triage chaired by Anika; 2 tickets re-labelled.

### 2026-05-07 Chat excerpt, #tideline-dev
[12:56] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[13:01] Tobias: thanks, I will join late
[13:04] Anika: who owns the refund edge cases for part-paid tickets?
[13:06] Emeka: me, ticket is already assigned
[13:13] Lotte: does anyone know the licence cost for the map component?
[13:21] Dev Rao: it is open source, no cost, but we need to credit it

### 2026-05-08 Weekly status, sprint 10
Done:
- Added structured logging and trace ids to the refund workflow.
- session timeout handling implemented behind a feature flag; 24 unit tests added.
- Design review of the QR ticket renderer with Wen: spacing and contrast adjustments.
- Staging environment rebuilt from scratch to prove the deployment scripts.
In progress:
- staff validation app: second iteration under way, estimate 8 days.
- address autocomplete: review comments from Giorgos being addressed.
Waiting on:
- Legal review of the terms and conditions text is still open.
Numbers: velocity 35 points, open defects 26, automated tests 801, crash-free sessions in the test group 97.4%.

### 2026-05-10 Sprint review notes
Demoed: address autocomplete, session timeout handling and push notification service. Sunniva liked the new animation but wants it shorter; Anika wants the refund reason list reviewed by customer service. Attendance 12. Next review in two weeks.

### 2026-05-11 Chat excerpt, #tideline-dev
[10:18] Lotte: the agency timesheet shows 28 hours for design, is that expected?
[10:25] Ingrid: yes, includes the workshop days
[10:27] Anika: screen reader reads the price twice on the gift voucher redemption
[10:33] Wen: that is the duplicate label, quick fix

### 2026-05-12 Architecture review
Present: Emeka Brandt, Dev Rao, Ingrid Faulkner, Anika Osei.
- Services: booking, inventory, pricing, notifications, identity. Event bus between them.
- Decided to use PostgreSQL for all persistent state; no separate document store.
- Idempotency keys required on every payment-related endpoint.
- Open question: whether crew devices get a separate API surface. Emeka to draft options.

### 2026-05-18 Quoted email: Lumen Pay sales
From: Selma Dragovic <selma.dragovic@lumenpay.example.com>
To: Lotte Vandermeer
Subject: Revised offer for the Kestrel Bay Ferry Cooperative

> Dear Lotte, thank you for the call on Friday. As discussed we can offer a blended fee of 0.85% per transaction with no fixed per-transaction charge for the first 24 months, 3-D Secure 2 included, and a certification slot in the week of 2026-09-07. Our offer is valid until 2026-05-31. Kind regards, Selma

### 2026-05-19 Chat excerpt, #tideline-dev
[13:57] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[14:04] Sunniva: I will do it after lunch
[14:13] Dev Rao: build 0.20 is on the test track, please install it before the walkthrough
[14:19] Wen: installed, the splash screen flickers once
[14:21] Anika: nightly run: 37 green, 527 red, mostly flaky selectors
[14:29] Emeka: I will quarantine the flaky ones and open tickets

### 2026-05-20 Decision D-014: payment provider changed
Present: Tobias Reinholt, Lotte Vandermeer, Emeka Brandt, Sunniva Halvorsen.
- Decision: switch from Quayside Payments to Lumen Pay. Reason: lower fees (0.85%, no fixed charge) and an earlier certification slot.
- Quayside to be informed by Lotte; the Quayside contract was not yet signed, so no penalty applies.
- Emeka to rework the payment adapter by end of June.
Decided by: Tobias Reinholt.

### 2026-05-27 Support model discussion
Call centre keeps first-line support. Second-line is the project team until three months after go-live, then the operations IT desk. Response targets: 4 working hours for payment problems, 2 working days for everything else.

### 2026-05-28 Test cycle report
Test cycle 3, run by Anika on build 0.40.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Push notification service | 37 | 32 | 0 |
| Booking flow | 48 | 48 | 2 |
| Delay banner | 35 | 30 | 2 |
| Price calculator | 35 | 33 | 2 |
| Analytics events | 30 | 29 | 4 |
Exploratory sessions: 2. Retest of fixed defects completed by Dev Rao.

### 2026-05-29 Weekly status, sprint 10
Done:
- Timetable import job now handles the winter schedule format.
- Fixed 9 defects from the internal build, mostly layout problems on small phones.
- Contract tests between the app and the analytics events now run on every merge.
- Design review of the vehicle deck selector with Dev Rao: spacing and contrast adjustments.
In progress:
- Writing the runbook section for the booking flow.
- language switcher: waiting for the final copy from the communications team.
Numbers: velocity 36 points, open defects 16, automated tests 825, crash-free sessions in the test group 95.9%.

### 2026-05-30 Sprint review notes
Demoed: customer service console, vehicle length tiers and departure board widget. Lotte asked for a dark mode, parked; Sunniva noticed the copy still says 'trip' instead of 'sailing'. Attendance 11. Next review in two weeks.

### 2026-06-01 Chat excerpt, #tideline-dev
[13:06] Wen: the new spacing on the vehicle deck selector looks off on the narrow phones
[13:07] Sunniva: can you drop a screenshot in the design channel?

### 2026-06-02 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-700 | Timetable api ignores the system font size | minor | Lotte | in progress |
| TD-174 | Price calculator mixes up outbound and return legs | low | Wen | won't fix |
| TD-203 | Account and login loses the selected quay after rotation | major | Emeka | open |
| TD-849 | Receipt emails ignores the system font size | low | Wen | needs info |
| TD-424 | Season-pass wallet mixes up outbound and return legs | medium | Lotte | in progress |
| TD-328 | Address autocomplete logs the user out after an update | minor | Wen | in progress |
Triage chaired by Anika; 6 tickets re-labelled.

### 2026-06-03 Chat excerpt, #tideline-dev
[09:36] Giorgos: crew at Pellham asked when they get the new handhelds
[09:41] Sunniva: not before the training week, I will confirm the date
[09:43] Emeka: pushed a fix for the timezone bug in departure times, summer time was off by one hour
[09:48] Anika: retesting now

### 2026-06-04 Naming decision
The naming survey (2,150 responses) and the steering committee settled the public name of the app: "Kestrel Bay Tickets". The project name Tideline stays internal. Wen to prepare the store listing assets under that name.

### 2026-06-05 Chat excerpt, #tideline-dev
[15:27] Dev Rao: pull request for the receipt emails is up, small one, please review
[15:33] Emeka: looking now
[15:42] Anika: can we freeze the test data before the demo? someone keeps resetting it
[15:49] Sunniva: I will announce a freeze window
[15:52] Giorgos: the harbour office wants to know if the app shows the quay number
[15:55] Wen: yes on the departure card, I will send a mock

### 2026-06-09 Usability test round 2
Anika and Wen ran sessions with 11 passengers aged 19 to 78.
- 9 of 11 completed a vehicle booking without help; the two who did not got lost on the length selector.
- Several asked for a clearer "total price" line before the pay button.
- Older participants preferred larger buttons; Wen to propose a density setting.
- Quote from one participant: "It is better than the old one, which is not hard." 

### 2026-06-12 Chat excerpt, #tideline-dev
[11:18] Hanne: please do not forward the draft numbers outside the steering group
[11:20] Lotte: understood
[11:21] Emeka: the push provider rate-limits us at 600 per minute, fine for now
[11:27] Dev Rao: we should batch anyway, ticket opened
[11:33] Wen: contrast checker says the grey on the push notification service fails, switching to the darker token
[11:36] Anika: thanks, I will recheck

### 2026-06-12 Chat excerpt, #tideline-dev
[11:17] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[11:24] Tobias: thanks, I will join late
[11:26] Anika: who owns the refund edge cases for part-paid tickets?
[11:28] Emeka: me, ticket is already assigned
[11:37] Lotte: does anyone know the licence cost for the map component?
[11:39] Dev Rao: it is open source, no cost, but we need to credit it

### 2026-06-15 Chat excerpt, #tideline-dev
[11:43] Dev Rao: build 0.37 is on the test track, please install it before the walkthrough
[11:52] Wen: installed, the splash screen flickers once
[11:54] Anika: nightly run: 24 green, 739 red, mostly flaky selectors
[12:00] Emeka: I will quarantine the flaky ones and open tickets
[12:04] Giorgos: ferry cancelled due to wind, so no field test today
[12:11] Sunniva: ok, moving it to Thursday

### 2026-06-18 Steering committee minutes
Present: Tobias Reinholt (chair), Sunniva Halvorsen, Lotte Vandermeer, Hanne Kowalczyk, Giorgos Pellman, Emeka Brandt.
1. Schedule: the payment adapter rework, the hosting question and a thin QA plan push the go-live date from 2027-03-15 to 2027-05-10.
2. Milestone plan v2 adopted (see Appendix D). Next milestone: UAT start on 2026-12-07.
3. First internal build delivered on 2026-06-12, accepted with 14 open defects.
4. Hosting: a budget review is due at the board meeting on 2026-07-14.

### 2026-06-19 Weekly status, sprint 11
Done:
- Load test of the receipt emails with 38 simulated users per minute: median response 902 ms.
- Refactored the language switcher after review by Ingrid; removed 36 lines of duplicated code.
- Fixed 40 defects from the internal build, mostly layout problems on small phones.
- Wireframes for the refund workflow reviewed with Wen; two layout options kept for testing.
In progress:
- Writing the runbook section for the season-pass wallet.
- receipt emails: review comments from Ingrid being addressed.
Waiting on:
- Two test phones are out for repair, limiting the device matrix.
Numbers: velocity 28 points, open defects 68, automated tests 876, crash-free sessions in the test group 97.1%.

### 2026-06-20 Sprint review notes
Demoed: timetable API, vehicle length tiers and vehicle deck selector. Wen asked whether this works with the old handhelds; Giorgos wants the price breakdown one tap earlier. Attendance 7. Next review in two weeks.

### 2026-06-22 Test cycle report
Test cycle 4, run by Anika on build 0.48.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Timetable api | 44 | 41 | 3 |
| Booking flow | 20 | 16 | 4 |
| Departure board widget | 30 | 28 | 1 |
| Analytics events | 52 | 47 | 3 |
| Customer service console | 60 | 58 | 4 |
Exploratory sessions: 3. Retest of fixed defects completed by Anika.

### 2026-06-23 Risk review (monthly)
1. R-09 Payment provider certification: Lumen's certification slot (week of 2026-09-07) leaves no slack for a failed first attempt. Score 20. This is now the top risk.
2. R-04 Key-person dependency on the lead developer. Score 12.
3. R-02 Kiosk hardware delivery: Marlin confirmed the first batch for 2026-08-17. Score down to 9.
4. R-05 Timetable data quality. Score 10.
5. R-11 Accessibility findings arriving late in the project. Score 9.

### 2026-06-24 Chat excerpt, #tideline-dev
[13:27] Anika: nightly run: 39 green, 346 red, mostly flaky selectors
[13:36] Emeka: I will quarantine the flaky ones and open tickets
[13:40] Giorgos: ferry cancelled due to wind, so no field test today
[13:48] Sunniva: ok, moving it to Thursday

### 2026-06-26 Weekly status, sprint 11
Done:
- Contract tests between the app and the timetable API now run on every merge.
- Fixed 7 defects from the internal build, mostly layout problems on small phones.
- Release notes template agreed; first draft written by Lotte.
- Refactored the gift voucher redemption after review by Ingrid; removed 20 lines of duplicated code.
In progress:
- account and login: review comments from Hanne being addressed.
- Tidying the backlog: 4 stale tickets closed.
Numbers: velocity 29 points, open defects 45, automated tests 927, crash-free sessions in the test group 95.7%.

### 2026-06-29 Chat excerpt, #tideline-dev
[12:16] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[12:18] Emeka: fixed and documented in the runbook
[12:20] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[12:28] Tobias: thanks, I will join late

### 2026-06-30 Half-year retrospective
Went well: weekly demos, early involvement of crews, the shared component library. To improve: decisions recorded late, test data management, too many parallel topics for one product owner. Actions assigned to Sunniva and Anika.

### 2026-07-02 Quoted email: Nordhaven Cloud
From: Peter Lindgaard <peter.lindgaard@nordhaven.example.com>
To: Emeka Brandt
Subject: Indicative pricing, Frankfurt region

> Hi Emeka, for the workload you described (two application clusters, managed PostgreSQL with point-in-time recovery, object storage, a web application firewall) our indicative price in the Frankfurt region is EUR 7,900 per month, billed monthly, with a 12-month commitment discount of 9%. Data stays in the EU. We can provision a sandbox within two working days. Best, Peter

### 2026-07-03 Weekly status, sprint 12
Done:
- Timetable import job now handles the winter schedule format.
- Design review of the price calculator with Tobias: spacing and contrast adjustments.
- Migrated the push notification service to the new design tokens.
- Contract tests between the app and the departure board widget now run on every merge.
In progress:
- Tidying the backlog: 32 stale tickets closed.
- vehicle length tiers: review comments from Dev Rao being addressed.
Numbers: velocity 35 points, open defects 35, automated tests 969, crash-free sessions in the test group 95.8%.

### 2026-07-06 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-846 | Booking flow mixes up outbound and return legs | medium | Wen | won't fix |
| TD-133 | Season-pass wallet fails to save the language choice | major | Lotte | open |
| TD-754 | Address autocomplete shows the wrong departure time after midnight | medium | Emeka | in progress |
| TD-863 | Qr ticket renderer double-submits on slow connections | major | Anika | open |
| TD-751 | Qr ticket renderer logs the user out after an update | low | Anika | fixed |
| TD-111 | Customer service console double-submits on slow connections | minor | Sunniva | in progress |
Triage chaired by Anika; 6 tickets re-labelled.

### 2026-07-10 Weekly status, sprint 12
Done:
- Added structured logging and trace ids to the customer service console.
- Spike on caching departure data completed; recommendation written up by Emeka.
- Design review of the staff validation app with Anika: spacing and contrast adjustments.
- Contract tests between the app and the gift voucher redemption now run on every merge.
In progress:
- timetable API: waiting for the final copy from the communications team.
- customer service console: review comments from Tobias being addressed.
Numbers: velocity 35 points, open defects 44, automated tests 992, crash-free sessions in the test group 96.4%.

### 2026-07-10 Chat excerpt, #tideline-dev
[13:46] Wen: uploaded the final icons for the vehicle deck selector
[13:52] Sunniva: great, merging them tonight

### 2026-07-10 Chat excerpt, #tideline-dev
[10:20] Lotte: does anyone know the licence cost for the map component?
[10:21] Dev Rao: it is open source, no cost, but we need to credit it
[10:28] Wen: uploaded the final icons for the vehicle deck selector
[10:35] Sunniva: great, merging them tonight

### 2026-07-12 Sprint review notes
Demoed: departure board widget, customer service console and price calculator. Sunniva asked whether this works with the old handhelds; Anika raised a concern about colour contrast in sunlight. Attendance 11. Next review in two weeks.

### 2026-07-14 Board meeting extract: Tideline
Present: Rurik Dahl (chair), Hanne Kowalczyk, Tobias Reinholt, Lotte Vandermeer, three further board members.
1. Minutes of the previous board meeting approved.
2. First-half passenger numbers: 1.31 million boardings, 2.4% above the same period last year. Ticket revenue per boarding rose slightly because of more vehicle bookings.
3. Budget: the board raises the total project budget from EUR 1,200,000 to EUR 1,340,000 to cover cloud hosting and additional QA capacity. Approved unanimously.
4. Fleet: the retrofit of the second sound ferry is on schedule; no impact on the timetable.
5. Safety: no reportable incidents in the quarter. The annual evacuation drill is planned for September.
6. Hosting: decision D-019, the back end moves to Nordhaven Cloud in the Frankfurt region. The depot server room is no longer used for Tideline. Rationale: no 24x7 on-call staff at the depot, and the sandbox performed well.
7. The board asks for a revised risk summary in October.
8. Any other business: dates for the autumn board meetings were set.

### 2026-07-16 Chat excerpt, #tideline-dev
[09:15] Anika: can we freeze the test data before the demo? someone keeps resetting it
[09:24] Sunniva: I will announce a freeze window

### 2026-07-17 Weekly status, sprint 13
Done:
- Spike on caching departure data completed; recommendation written up by Giorgos.
- Migrated the analytics events to the new design tokens.
- Timetable import job now handles the winter schedule format.
- Refactored the gift voucher redemption after review by Tobias; removed 24 lines of duplicated code.
In progress:
- Planning the next sprint with Wen; capacity is reduced by 18 days (leave).
- departure board widget: waiting for the final copy from the communications team.
Numbers: velocity 41 points, open defects 18, automated tests 1050, crash-free sessions in the test group 98.6%.

### 2026-07-20 Test cycle report
Test cycle 5, run by Anika on build 0.70.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Push notification service | 39 | 34 | 0 |
| Departure board widget | 32 | 30 | 1 |
| Timetable api | 37 | 34 | 2 |
| Customer service console | 41 | 39 | 4 |
| Season-pass wallet | 36 | 33 | 0 |
Exploratory sessions: 2. Retest of fixed defects completed by Anika.

### 2026-07-20 Chat excerpt, #tideline-dev
[09:24] Anika: can we freeze the test data before the demo? someone keeps resetting it
[09:27] Sunniva: I will announce a freeze window
[09:31] Giorgos: the harbour office wants to know if the app shows the quay number
[09:35] Wen: yes on the departure card, I will send a mock
[09:40] Hanne: please do not forward the draft numbers outside the steering group
[09:44] Lotte: understood

### 2026-07-20 Chat excerpt, #tideline-dev
[09:59] Dev Rao: build 0.17 is on the test track, please install it before the walkthrough
[10:00] Wen: installed, the splash screen flickers once
[10:03] Anika: nightly run: 14 green, 156 red, mostly flaky selectors
[10:09] Emeka: I will quarantine the flaky ones and open tickets

### 2026-07-21 Brightwater proposal on data migration (presentation notes)
Ingrid Faulkner presented a dual-write approach: old and new back end both receive every booking for 8 weeks while data is reconciled nightly.
- Emeka and Anika raised concerns about reconciliation effort and duplicate-booking edge cases.
- Tobias: not adopted. The team is asked to come back with a route-based alternative by the next steering meeting.

### 2026-07-24 Weekly status, sprint 13
Done:
- Timetable import job now handles the winter schedule format.
- Migrated the timetable API to the new design tokens.
- Spike on caching departure data completed; recommendation written up by Giorgos.
- Added structured logging and trace ids to the gift voucher redemption.
In progress:
- Writing the runbook section for the session timeout handling.
- QR ticket renderer: second iteration under way, estimate 21 days.
Numbers: velocity 24 points, open defects 37, automated tests 1103, crash-free sessions in the test group 96.5%.

### 2026-07-27 Chat excerpt, #tideline-dev
[14:14] Wen: uploaded the final icons for the price calculator
[14:23] Sunniva: great, merging them tonight
[14:24] Dev Rao: pull request for the gift voucher redemption is up, small one, please review
[14:28] Emeka: looking now

### 2026-07-28 Supplier call: Marlin Kiosk Systems
Giorgos and Sunniva spoke with the Marlin account team.
- Touchscreens for the kiosks arrive in two batches; firmware image to be signed by Brightwater.
- Marlin offers a remote-diagnostics add-on at EUR 14 per unit per month; parked for later.
- Enclosure colour: anthracite, as agreed with the harbour authority.

### 2026-07-31 Weekly status, sprint 14
Done:
- price calculator implemented behind a feature flag; 21 unit tests added.
- Staging environment rebuilt from scratch to prove the deployment scripts.
- Added structured logging and trace ids to the QR ticket renderer.
- Contract tests between the app and the address autocomplete now run on every merge.
In progress:
- booking flow: second iteration under way, estimate 32 days.
- Planning the next sprint with Ingrid; capacity is reduced by 37 days (leave).
Numbers: velocity 41 points, open defects 70, automated tests 1130, crash-free sessions in the test group 98.2%.

### 2026-08-01 Sprint review notes
Demoed: push notification service, staff validation app and timetable API. Anika asked for a dark mode, parked; Anika raised a concern about colour contrast in sunlight. Attendance 13. Next review in two weeks.

### 2026-08-04 Decision D-022: data migration approach revised
Present: Tobias Reinholt, Emeka Brandt, Sunniva Halvorsen, Anika Osei, Giorgos Pellman.
- Decision: replace the single weekend cutover (D-006) with a phased migration, route by route. Each route migrates its season-pass holders and open bookings in one step, followed by a 4-week parallel run in which the old app stays read-only.
- Reason: a single cutover has no rollback path once ticket sales resume on Monday.
- Emeka to produce the per-route migration checklist by 2026-09-04.
Decided by: Tobias Reinholt.

### 2026-08-05 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-149 | Vehicle length tiers hangs when the timetable is empty | low | Wen | open |
| TD-523 | Departure board widget shows a blank page for cancelled sailings | medium | Anika | won't fix |
| TD-484 | Push notification service logs the user out after an update | medium | Lotte | needs info |
| TD-876 | Staff validation app truncates long vehicle plates | medium | Sunniva | open |
| TD-401 | Booking flow renders the price with too many decimals | major | Sunniva | open |
Triage chaired by Anika; 7 tickets re-labelled.

### 2026-08-05 Chat excerpt, #tideline-dev
[16:14] Wen: uploaded the final icons for the analytics events
[16:20] Sunniva: great, merging them tonight

### 2026-08-07 Weekly status, sprint 14
Done:
- Help-centre articles drafted for the vehicle length tiers.
- Crew training material for the staff validation app reviewed by Sunniva.
- Rehearsal of the migration checklist on a copy of production data, 20 issues found.
- Field test at Quill Island: staff validation app behaved as expected on 914 of 21 devices.
In progress:
- timetable API: waiting for the final copy from the communications team.
- Writing the runbook section for the language switcher.
Numbers: velocity 30 points, open defects 29, automated tests 1143, crash-free sessions in the test group 98.1%.

### 2026-08-11 Finance proposal on fares (chat summary)
Lotte floated a flat surcharge of EUR 0.50 per single ticket instead of a percentage rise. Hanne: simpler to explain, but regressive for short routes. Discussion moved to the board meeting on 2026-08-25.

### 2026-08-11 Chat excerpt, #tideline-dev
[08:38] Hanne: can I get a one-page summary for the audit committee by Friday?
[08:45] Sunniva: yes, I will send a draft tomorrow
[08:50] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[08:54] Emeka: fixed and documented in the runbook

### 2026-08-11 Chat excerpt, #tideline-dev
[11:07] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[11:08] Sunniva: I will do it after lunch
[11:17] Dev Rao: build 0.38 is on the test track, please install it before the walkthrough
[11:26] Wen: installed, the splash screen flickers once
[11:28] Anika: nightly run: 9 green, 656 red, mostly flaky selectors
[11:37] Emeka: I will quarantine the flaky ones and open tickets

### 2026-08-12 Environment and cost check-in
Emeka reported staging cost at about 38% of the production estimate. Idle nodes are scaled down at night; saving about EUR 600 per month. Backup restore drill scheduled for September.

### 2026-08-12 Chat excerpt, #tideline-dev
[15:12] Giorgos: a passenger asked at Alder Sound whether pets can be added to a booking, any plan?
[15:17] Sunniva: not in this release, I will note it for later
[15:25] Dev Rao: emulator images updated, please pull the latest tooling
[15:30] Anika: done, thanks

### 2026-08-17 Delivery log: Marlin Kiosk Systems, batch 1
| Item | Qty | Received by | Note |
|---|---|---|---|
| Kiosk unit with touchscreen | 24 | Giorgos Pellman | depot, signed for, 1 cracked bezel replaced |
| Mounting kits | 24 | Giorgos Pellman | complete |
Marlin states that batch 2 follows once the firmware image is signed.

### 2026-08-18 Training plan meeting
- Crew training in half-day sessions, groups of 12, at the depot and on board when moored.
- A short video for each task: scan, refund at the gangway, manual lookup.
- Giorgos wants a laminated one-page card on every validation handheld.
- Training dates depend on the migration plan; to be fixed after the checklist is ready.

### 2026-08-21 Weekly status, sprint 15
Done:
- App store listing text and screenshots prepared by Lotte.
- Updated the user manual PDF with new screenshots of the QR ticket renderer.
- Help-centre articles drafted for the gift voucher redemption.
- Performance pass on the customer service console: p95 down from 134 ms to 28 ms.
In progress:
- vehicle length tiers: second iteration under way, estimate 19 days.
- Planning the next sprint with Hanne; capacity is reduced by 17 days (leave).
Numbers: velocity 41 points, open defects 13, automated tests 1165, crash-free sessions in the test group 99.5%.

### 2026-08-23 Sprint review notes
Demoed: QR ticket renderer, refund workflow and language switcher. Emeka was happy with the flow; Giorgos asked for a dark mode, parked. Attendance 15. Next review in two weeks.

### 2026-08-25 Test cycle report
Test cycle 6, run by Anika on build 0.90.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Refund workflow | 44 | 44 | 1 |
| Delay banner | 26 | 25 | 2 |
| Push notification service | 44 | 40 | 3 |
| Vehicle length tiers | 27 | 25 | 1 |
| Analytics events | 23 | 20 | 2 |
Exploratory sessions: 3. Retest of fixed defects completed by Dev Rao.

### 2026-08-25 Board meeting extract: fares and other items
Present: Rurik Dahl (chair), Hanne Kowalczyk, Tobias Reinholt, Lotte Vandermeer, three further board members.
1. Minutes of 2026-07-14 approved. Hanne notes the summer season is ahead of plan on vehicle bookings.
2. The passenger consultation closed with 1,840 responses; summary tabled. Most respondents accept a moderate increase but ask that commuters are protected.
3. Decision D-025 replaces D-007: single-journey fares rise by 4% at go-live. Multi-ride cards and season passes are unchanged.
4. The flat EUR 0.50 surcharge proposed on 2026-08-11 was discussed and rejected.
5. Hanne asks for a fare table for the website by February.
6. The board thanks the crews for handling the heat-wave timetable changes.

### 2026-08-25 Chat excerpt, #tideline-dev
[10:39] Anika: who owns the refund edge cases for part-paid tickets?
[10:46] Emeka: me, ticket is already assigned
[10:52] Lotte: does anyone know the licence cost for the map component?
[11:00] Dev Rao: it is open source, no cost, but we need to credit it

### 2026-08-25 Chat excerpt, #tideline-dev
[14:10] Giorgos: the harbour office wants to know if the app shows the quay number
[14:12] Wen: yes on the departure card, I will send a mock

### 2026-08-26 Quoted email: Clearview Access
From: Corinne Abbott <corinne.abbott@clearview.example.com>
To: Wen Zhao-Ferreira
> Hi Wen, a reminder that we need a test build with the final navigation structure ten working days before the audit window, plus test accounts for the season-pass wallet. We would also like to include two participants who use switch control. Best, Corinne

### 2026-08-28 Weekly status, sprint 16
Done:
- Help-centre articles drafted for the vehicle deck selector.
- Monitoring alerts tuned after 10 false positives last week.
- Rehearsal of the migration checklist on a copy of production data, 27 issues found.
- Fixed 40 defects from the last test cycle; 880 still open, none blocking.
In progress:
- vehicle deck selector: second iteration under way, estimate 29 days.
- Tidying the backlog: 31 stale tickets closed.
Numbers: velocity 38 points, open defects 66, automated tests 1196, crash-free sessions in the test group 99.6%.

### 2026-08-28 Chat excerpt, #tideline-dev
[15:58] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[16:03] Tobias: thanks, I will join late
[16:08] Anika: who owns the refund edge cases for part-paid tickets?
[16:14] Emeka: me, ticket is already assigned

### 2026-09-02 Quoted email: Brightwater Digital
From: Ingrid Faulkner <ingrid.faulkner@brightwater.example.com>
To: Tobias Reinholt, Lotte Vandermeer
Subject: Tideline - updated programme estimate

> Hello both, following the changes since June we have re-estimated the whole programme including the payment adapter rework, extended QA and the migration tooling. Our current estimate for the total programme cost is EUR 1,410,000. Please treat this as an estimate to be reviewed together; it is not a change request yet. Best regards, Ingrid

### 2026-09-03 Notes: reply to Brightwater estimate
Tobias and Lotte met. The estimate is a vendor figure and has no board approval; no change request has been filed. Lotte will ask Brightwater for a line-by-line breakdown. Until then the approved budget stands as decided by the board.

### 2026-09-04 Weekly status, sprint 16
Done:
- Crew training material for the staff validation app reviewed by Sunniva.
- Fixed 24 defects from the last test cycle; 369 still open, none blocking.
- Field test at Greywater: gift voucher redemption behaved as expected on 969 of 7 devices.
- Monitoring alerts tuned after 17 false positives last week.
In progress:
- Planning the next sprint with Anika; capacity is reduced by 11 days (leave).
- booking flow: waiting for the final copy from the communications team.
Waiting on:
- Waiting on test accounts from the payment provider's sandbox (14 working days so far).
Numbers: velocity 24 points, open defects 56, automated tests 1237, crash-free sessions in the test group 95.9%.

### 2026-09-07 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-264 | Qr ticket renderer shows a stale delay banner | minor | Anika | won't fix |
| TD-728 | Departure board widget mixes up outbound and return legs | minor | Wen | needs info |
| TD-268 | Session timeout handling shows a blank page for cancelled sailings | medium | Emeka | open |
| TD-203 | Account and login double-submits on slow connections | minor | Wen | needs info |
| TD-667 | Gift voucher redemption loses the selected quay after rotation | low | Anika | in progress |
| TD-343 | Push notification service crashes on resume from background | medium | Lotte | won't fix |
| TD-960 | Departure board widget truncates long vehicle plates | minor | Anika | open |
| TD-537 | Qr ticket renderer loses the selected quay after rotation | low | Lotte | fixed |
Triage chaired by Anika; 5 tickets re-labelled.

### 2026-09-09 Crew handheld pilot feedback
Giorgos collected comments from 14 crew members. Scanning speed rated good; the glare problem remains; two crew asked for a vibration cue on successful scan. Battery life noted as weak in cold weather.

### 2026-09-11 Test cycle report
Test cycle 7, run by Anika on build 0.10.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Booking flow | 54 | 48 | 1 |
| Language switcher | 49 | 43 | 0 |
| Customer service console | 26 | 22 | 3 |
| Refund workflow | 58 | 55 | 3 |
| Season-pass wallet | 45 | 42 | 3 |
Exploratory sessions: 2. Retest of fixed defects completed by Anika.

### 2026-09-11 Weekly status, sprint 17
Done:
- App store listing text and screenshots prepared by Sunniva.
- Dashboard for crash-free sessions and checkout conversion added.
- Fixed 28 defects from the last test cycle; 556 still open, none blocking.
- Field test at Drumlin: account and login behaved as expected on 202 of 7 devices.
In progress:
- address autocomplete: review comments from Dev Rao being addressed.
- delay banner: waiting for the final copy from the communications team.
Waiting on:
- Calendar clash: the steering preparation overlaps with a depot safety drill.
Numbers: velocity 35 points, open defects 65, automated tests 1272, crash-free sessions in the test group 96.9%.

### 2026-09-12 Sprint review notes
Demoed: vehicle deck selector, delay banner and season-pass wallet. Sunniva raised a concern about colour contrast in sunlight; Giorgos wants the refund reason list reviewed by customer service. Attendance 13. Next review in two weeks.

### 2026-09-14 Chat excerpt, #tideline-dev
[12:59] Anika: nightly run: 16 green, 314 red, mostly flaky selectors
[13:03] Emeka: I will quarantine the flaky ones and open tickets
[13:10] Giorgos: ferry cancelled due to wind, so no field test today
[13:16] Sunniva: ok, moving it to Thursday

### 2026-09-15 Steering committee minutes
Present: Tobias Reinholt (chair), Sunniva Halvorsen, Lotte Vandermeer, Giorgos Pellman, Emeka Brandt.
1. Minutes of 2026-08-18 approved. Actions from the training plan meeting remain open.
2. Brightwater reported 38 points delivered in the last sprint; the defect backlog is stable at about 40.
3. The data migration checklist (D-022) was reviewed by Emeka; the per-route order is to be agreed with Giorgos.
4. Pier works at Drumlin start in November and close the quay for six months. The Skellmoor-Drumlin route leaves the pilot. The pilot continues on 4 routes: Harrowgate-Quill Island, Alder Sound-Pellham, Greywater Crossing, Tarn Narrows-Pellham.
5. Test plan to be reduced accordingly; Anika to update.
6. Lumen certification session was held in the week of 2026-09-07; results expected by end of October.
7. Next steering meeting 2026-09-29.

### 2026-09-18 Weekly status, sprint 17
Done:
- Rehearsal of the migration checklist on a copy of production data, 30 issues found.
- Updated the user manual PDF with new screenshots of the QR ticket renderer.
- Fixed 30 defects from the last test cycle; 218 still open, none blocking.
- Penetration test findings triaged with Giorgos; 40 low-severity items scheduled.
In progress:
- vehicle deck selector: second iteration under way, estimate 30 days.
- Planning the next sprint with Dev Rao; capacity is reduced by 25 days (leave).
Waiting on:
- Calendar clash: the steering preparation overlaps with a depot safety drill.
Numbers: velocity 45 points, open defects 26, automated tests 1287, crash-free sessions in the test group 99.1%.

### 2026-09-21 Chat excerpt, #tideline-dev
[13:13] Wen: uploaded the final icons for the season-pass wallet
[13:22] Sunniva: great, merging them tonight

### 2026-09-22 Customer service console review
Present: Anika Osei, Wen Zhao-Ferreira, two call-centre agents.
- Agents want a single search for name, booking number and licence plate.
- Refund reasons need a fixed list for reporting.
- The note field must not be shown to passengers; confirmed in the data model.
- Agents asked for keyboard shortcuts; backlog item created.

### 2026-09-24 Chat excerpt, #tideline-dev
[12:20] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[12:28] Sunniva: I will do it after lunch
[12:37] Dev Rao: build 0.5 is on the test track, please install it before the walkthrough
[12:39] Wen: installed, the splash screen flickers once
[12:46] Anika: nightly run: 24 green, 935 red, mostly flaky selectors
[12:48] Emeka: I will quarantine the flaky ones and open tickets

### 2026-09-25 Weekly status, sprint 18
Done:
- Regression suite extended with 20 end-to-end cases for the season-pass wallet.
- Dashboard for crash-free sessions and checkout conversion added.
- Monitoring alerts tuned after 39 false positives last week.
- Updated the user manual PDF with new screenshots of the delay banner.
In progress:
- price calculator: second iteration under way, estimate 24 days.
- Writing the runbook section for the QR ticket renderer.
Waiting on:
- Access to the timetable system for the new analyst account is pending.
Numbers: velocity 34 points, open defects 40, automated tests 1337, crash-free sessions in the test group 99.3%.

### 2026-09-29 Steering committee minutes: scope
Present: Tobias Reinholt (chair), Sunniva Halvorsen, Wen Zhao-Ferreira, Giorgos Pellman, Lotte Vandermeer.
1. The regional tourism office offers a subsidy for cycle tourism if bike carriage can be booked in the app. The bike reservation module, dropped on 2026-04-14, is reinstated in the release scope.
2. To make room, group bookings (school and tour parties) are dropped from the release and deferred to release 2.
3. Wen to redo the vehicle deck flow to share components with the bike module.

### 2026-09-30 Chat excerpt, #tideline-dev
[15:17] Wen: uploaded the final icons for the address autocomplete
[15:22] Sunniva: great, merging them tonight

### 2026-10-02 Sprint review notes
Demoed: delay banner, address autocomplete and booking flow. Emeka wants the price breakdown one tap earlier; Emeka asked for a larger tap target. Attendance 10. Next review in two weeks.

### 2026-10-02 Weekly status, sprint 18
Done:
- Help-centre articles drafted for the push notification service.
- Crew training material for the staff validation app reviewed by Sunniva.
- App store listing text and screenshots prepared by Sunniva.
- Fixed 22 defects from the last test cycle; 336 still open, none blocking.
In progress:
- Planning the next sprint with Anika; capacity is reduced by 3 days (leave).
- staff validation app: review comments from Dev Rao being addressed.
Waiting on:
- Test data for refunds is incomplete; Ingrid is preparing more.
Numbers: velocity 39 points, open defects 36, automated tests 1365, crash-free sessions in the test group 99.1%.

### 2026-10-05 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-311 | Season-pass wallet opens the keyboard over the pay button | major | Sunniva | fixed |
| TD-964 | Push notification service loses the selected quay after rotation | medium | Wen | fixed |
| TD-776 | Customer service console shows the wrong departure time after midnight | low | Lotte | fixed |
| TD-289 | Price calculator shows a blank page for cancelled sailings | medium | Anika | open |
| TD-556 | Vehicle deck selector loses the selected quay after rotation | medium | Wen | in progress |
Triage chaired by Anika; 5 tickets re-labelled.

### 2026-10-05 Chat excerpt, #tideline-dev
[16:43] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[16:52] Tobias: thanks, I will join late

### 2026-10-05 Chat excerpt, #tideline-ops
[09:12] Giorgos: second Marlin truck is here, 31 units on the pallet. signed for it
[09:14] Sunniva: is that the last one?
[09:15] Giorgos: yes, second and last batch per their delivery note. enclosures are all anthracite
[09:17] Emeka: great, I will schedule the firmware flashing for next week
[09:20] Giorgos: two units have scuffed corners, I will photograph them for the claim

### 2026-10-06 Security review (summary)
External reviewer visited for two days. No critical findings. Medium findings: verbose error messages in two endpoints, missing rate limit on the password reset, outdated library in the push service. Emeka owns the fixes; all scheduled for the next two sprints.

### 2026-10-09 Weekly status, sprint 19
Done:
- Monitoring alerts tuned after 28 false positives last week.
- Rehearsal of the migration checklist on a copy of production data, 26 issues found.
- Help-centre articles drafted for the vehicle length tiers.
- Fixed 28 defects from the last test cycle; 437 still open, none blocking.
In progress:
- push notification service: waiting for the final copy from the communications team.
- timetable API: review comments from Wen being addressed.
Waiting on:
- Two test phones are out for repair, limiting the device matrix.
Numbers: velocity 41 points, open defects 40, automated tests 1422, crash-free sessions in the test group 98.4%.

### 2026-10-09 Chat excerpt, #tideline-dev
[17:31] Wen: contrast checker says the grey on the price calculator fails, switching to the darker token
[17:34] Anika: thanks, I will recheck
[17:40] Sunniva: who is taking minutes at the review tomorrow?
[17:46] Ingrid: I can, send me the invite

### 2026-10-09 Chat excerpt, #tideline-dev
[13:15] Emeka: anyone else seeing the staging login loop on Android 12?
[13:23] Anika: yes, started after yesterday's build, I will bisect
[13:28] Wen: the new spacing on the vehicle deck selector looks off on the narrow phones
[13:37] Sunniva: can you drop a screenshot in the design channel?

### 2026-10-12 Chat excerpt, #tideline-dev
[09:01] Dev Rao: emulator images updated, please pull the latest tooling
[09:09] Anika: done, thanks
[09:14] Emeka: code freeze on the push notification service for the afternoon, running a migration on staging
[09:22] Wen: ok, I will do design QA tomorrow instead
[09:27] Lotte: the agency timesheet shows 15 hours for design, is that expected?
[09:35] Ingrid: yes, includes the workshop days

### 2026-10-13 App store preparation
Developer accounts are in place for both stores. Screenshots need the final name and icons. Review times are typically two to five days; submission planned well before the first route goes live.

### 2026-10-16 Weekly status, sprint 19
Done:
- Dashboard for crash-free sessions and checkout conversion added.
- Field test at Alder Sound: analytics events behaved as expected on 766 of 31 devices.
- Updated the user manual PDF with new screenshots of the QR ticket renderer.
- Penetration test findings triaged with Giorgos; 31 low-severity items scheduled.
In progress:
- vehicle length tiers: review comments from Ingrid being addressed.
- Writing the runbook section for the address autocomplete.
Numbers: velocity 25 points, open defects 70, automated tests 1462, crash-free sessions in the test group 95.8%.

### 2026-10-20 Accessibility audit: round 1 report received
Clearview Access delivered the round 1 report (audit window was 2026-10-12 to 2026-10-23, report brought forward). 9 major findings, 31 minor. Most major findings concern the date picker, the seat-less deck selector and missing labels in the season-pass wallet.
Wen to triage by 2026-10-30.

### 2026-10-21 Test cycle report
Test cycle 8, run by Anika on build 0.15.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Booking flow | 18 | 13 | 1 |
| Account and login | 32 | 27 | 2 |
| Delay banner | 37 | 36 | 0 |
| Refund workflow | 42 | 38 | 4 |
| Session timeout handling | 37 | 36 | 0 |
Exploratory sessions: 4. Retest of fixed defects completed by Dev Rao.

### 2026-10-22 Chat excerpt, #tideline-dev
[13:17] Wen: uploaded the final icons for the analytics events
[13:25] Sunniva: great, merging them tonight

### 2026-10-23 Sprint review notes
Demoed: language switcher, vehicle deck selector and price calculator. Giorgos wants the price breakdown one tap earlier; Anika asked whether this works with the old handhelds. Attendance 14. Next review in two weeks.

### 2026-10-23 Weekly status, sprint 20
Done:
- Penetration test findings triaged with Ingrid; 5 low-severity items scheduled.
- Fixed 26 defects from the last test cycle; 501 still open, none blocking.
- App store listing text and screenshots prepared by Sunniva.
- Performance pass on the push notification service: p95 down from 457 ms to 7 ms.
In progress:
- Planning the next sprint with Emeka; capacity is reduced by 41 days (leave).
- Writing the runbook section for the vehicle length tiers.
Waiting on:
- Calendar clash: the steering preparation overlaps with a depot safety drill.
Numbers: velocity 42 points, open defects 36, automated tests 1511, crash-free sessions in the test group 98.7%.

### 2026-10-26 Chat excerpt, #tideline-dev
[16:36] Lotte: does anyone know the licence cost for the map component?
[16:38] Dev Rao: it is open source, no cost, but we need to credit it
[16:39] Wen: uploaded the final icons for the session timeout handling
[16:41] Sunniva: great, merging them tonight

### 2026-10-28 Chat excerpt, #tideline-dev
[13:58] Giorgos: handheld battery lasts about five hours in the cold, crew shifts are eight
[14:01] Emeka: noted, we will reduce the screen refresh
[14:04] Tobias: can someone add the agenda for Thursday?
[14:09] Sunniva: added

### 2026-10-30 Accessibility remediation plan
Wen and Emeka agreed a remediation plan for the 9 major findings, with fixes by mid-December. Retest by Clearview Access tentatively booked for 2027-01-19.

### 2026-10-30 Weekly status, sprint 20
Done:
- Penetration test findings triaged with Wen; 24 low-severity items scheduled.
- Help-centre articles drafted for the QR ticket renderer.
- Performance pass on the gift voucher redemption: p95 down from 909 ms to 35 ms.
- Crew training material for the staff validation app reviewed by Anika.
In progress:
- session timeout handling: waiting for the final copy from the communications team.
- Writing the runbook section for the price calculator.
Numbers: velocity 44 points, open defects 59, automated tests 1567, crash-free sessions in the test group 98.3%.

### 2026-11-02 Chat excerpt, #tideline-dev
[10:40] Anika: who owns the refund edge cases for part-paid tickets?
[10:43] Emeka: me, ticket is already assigned
[10:49] Lotte: does anyone know the licence cost for the map component?
[10:58] Dev Rao: it is open source, no cost, but we need to credit it

### 2026-11-02 Chat excerpt, #tideline-dev
[16:44] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[16:46] Tobias: thanks, I will join late

### 2026-11-03 Passenger communications plan
- Teaser posters in the second week of March, app store pages two weeks before launch.
- Newsletter to 14,000 subscribers; a separate letter for season-pass holders.
- FAQ: how to move a season pass, how refunds work, how to get a receipt for the employer.
- Giorgos to nominate two crew members as "app ambassadors" per pier.

### 2026-11-04 Chat excerpt, #tideline-dev
[14:24] Giorgos: crew at Alder Sound asked when they get the new handhelds
[14:29] Sunniva: not before the training week, I will confirm the date

### 2026-11-05 Data protection review of the validation app
The validation app stores no personal data beyond a booking reference and a pass type. Logs are rotated after 14 days. Approved by the data protection officer subject to an updated processor list.

### 2026-11-06 Weekly status, sprint 21
Done:
- Crew training material for the staff validation app reviewed by Ingrid.
- Help-centre articles drafted for the vehicle length tiers.
- Field test at Drumlin: refund workflow behaved as expected on 956 of 13 devices.
- Updated the user manual PDF with new screenshots of the departure board widget.
In progress:
- Writing the runbook section for the QR ticket renderer.
- Tidying the backlog: 31 stale tickets closed.
Numbers: velocity 35 points, open defects 65, automated tests 1589, crash-free sessions in the test group 97.7%.

### 2026-11-09 Decision D-031: payment provider reverted
Present: Tobias Reinholt, Lotte Vandermeer, Emeka Brandt, Sunniva Halvorsen.
- Lumen Pay did not pass its 3-D Secure 2 certification in the September and October sessions; the next slot would be in February 2027.
- Decision: return to Quayside Payments, the provider chosen in D-003. Quayside confirmed the original terms and a fee of 1.0% plus EUR 0.08, and a certification slot in the first week of December.
- Emeka to restore the Quayside adapter (it is still in the repository, estimated at ten working days).
Decided by: Tobias Reinholt.

### 2026-11-10 Defect triage
| Ticket | Title | Severity | Owner | Status |
|---|---|---|---|---|
| TD-254 | Push notification service shows the wrong departure time after midnight | low | Anika | won't fix |
| TD-523 | Address autocomplete double-submits on slow connections | medium | Sunniva | fixed |
| TD-938 | Delay banner does not announce errors to the screen reader | medium | Wen | won't fix |
| TD-341 | Departure board widget loses the selected quay after rotation | minor | Wen | needs info |
| TD-135 | Delay banner fails to save the language choice | medium | Lotte | needs info |
Triage chaired by Anika; 4 tickets re-labelled.

### 2026-11-10 Release governance workshop (notes)
Present: Tobias Reinholt, Sunniva Halvorsen, Giorgos Pellman, Anika Osei, Emeka Brandt, Hanne Kowalczyk.
- Release train: weekly builds to the test track until UAT, then fortnightly release candidates.
- Change freeze starts two weeks before go-live; only severity-1 fixes pass the freeze.
- Rollback: each migrated route keeps the old app read-only for the 4-week parallel run; a rollback re-enables ticket sales in the old app for that route.
- The go/no-go meeting is held on the Friday before the go-live date. Attendees: steering committee, Giorgos for operations, Emeka for engineering.
- Communication: crews get a one-page release note the Wednesday before go-live.
- Open point: who staffs the support line on the first weekend. Giorgos to propose a rota.

### 2026-11-11 Chat excerpt, #tideline-dev
[16:42] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[16:48] Emeka: fixed and documented in the runbook
[16:56] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[16:57] Tobias: thanks, I will join late
[17:00] Anika: who owns the refund edge cases for part-paid tickets?
[17:01] Emeka: me, ticket is already assigned

### 2026-11-12 Chat excerpt, #tideline-dev
[10:03] Emeka: heads-up, Marcus has left Quayside as of last week. Noor Hadley has taken over our integration, so please write to her for anything about the payment adapter, not Marcus
[10:05] Anika: ok, I will update the test contact sheet
[10:06] Emeka: she already sent the new sandbox credentials, they are in the vault
[10:11] Sunniva: thanks, I will fix the contact list in the notebook when I next touch it
[10:12] Anika: do we know when the December certification slot is?
[10:14] Emeka: Noor says it is the first week of December, she will confirm the day

### 2026-11-13 Weekly status, sprint 21
Done:
- Rehearsal of the migration checklist on a copy of production data, 26 issues found.
- Regression suite extended with 17 end-to-end cases for the account and login.
- Updated the user manual PDF with new screenshots of the vehicle deck selector.
- App store listing text and screenshots prepared by Ingrid.
In progress:
- timetable API: review comments from Dev Rao being addressed.
- Writing the runbook section for the analytics events.
Waiting on:
- Two test phones are out for repair, limiting the device matrix.
Numbers: velocity 36 points, open defects 47, automated tests 1604, crash-free sessions in the test group 98.9%.

### 2026-11-13 Chat excerpt, #tideline-dev
[14:05] Emeka: the push provider rate-limits us at 600 per minute, fine for now
[14:14] Dev Rao: we should batch anyway, ticket opened
[14:19] Wen: contrast checker says the grey on the departure board widget fails, switching to the darker token
[14:22] Anika: thanks, I will recheck

### 2026-11-15 Sprint review notes
Demoed: vehicle length tiers, push notification service and booking flow. Emeka asked whether this works with the old handhelds; Wen asked for a dark mode, parked. Attendance 9. Next review in two weeks.

### 2026-11-17 Operations liaison meeting
Present: Giorgos Pellman, Sunniva Halvorsen, crew representatives.
- Winter timetable from 2026-12-14 contains four reduced sailings; the timetable import must show them correctly.
- Crew report that the old handhelds drain quickly in cold weather; battery packs ordered.
- Giorgos will join the field test at Tarn Narrows.

### 2026-11-19 Chat excerpt, #tideline-dev
[08:10] Sunniva: who is taking minutes at the review tomorrow?
[08:11] Ingrid: I can, send me the invite
[08:19] Giorgos: a passenger asked at Quill Island whether pets can be added to a booking, any plan?
[08:26] Sunniva: not in this release, I will note it for later

### 2026-11-20 Chat excerpt, #tideline-dev
[10:42] Wen: contrast checker says the grey on the refund workflow fails, switching to the darker token
[10:51] Anika: thanks, I will recheck
[10:56] Sunniva: who is taking minutes at the review tomorrow?
[10:59] Ingrid: I can, send me the invite

### 2026-11-20 Chat excerpt, #tideline-dev
[15:26] Wen: contrast checker says the grey on the session timeout handling fails, switching to the darker token
[15:28] Anika: thanks, I will recheck

### 2026-11-23 Risk review (monthly), open risks with scores
Field tests at Tarn Narrows and Quill Island this month showed dead zones in mobile coverage of up to 40 seconds while crews scan QR tickets. Remaining risks as scored by Mira (advisor), Sunniva, Giorgos and Emeka:

| ID | Risk | Score | Status |
|---|---|---|---|
| R-04 | Key-person dependency on the lead developer | 12 | open |
| R-12 | Quayside certification slot in December | 9 | open |
| R-15 | Ticket validation at piers with poor mobile coverage (the validation app needs a reliable offline mode) | 20 | open |
| R-13 | Crew training window overlaps with winter timetable | 8 | open |
| R-02 | Kiosk hardware delivery | - | closed, all units delivered |
| R-09 | Payment provider certification | - | closed with D-031 |

### 2026-11-23 Chat excerpt, #tideline-dev
[12:33] Giorgos: crew at Pellham asked when they get the new handhelds
[12:36] Sunniva: not before the training week, I will confirm the date

### 2026-11-24 Test cycle report
Test cycle 9, run by Anika on build 0.25.
| Area | Cases | Passed | Blocked |
|---|---|---|---|
| Delay banner | 39 | 36 | 2 |
| Session timeout handling | 30 | 29 | 3 |
| Account and login | 19 | 18 | 1 |
| Receipt emails | 26 | 25 | 0 |
| Timetable api | 55 | 51 | 1 |
Exploratory sessions: 4. Retest of fixed defects completed by Anika.

### 2026-11-25 Board meeting extract: budget and scope proposals
1. Hanne tabled a proposal to raise the budget to EUR 1,475,000 to build a larger contingency. The board did not approve it and asked for a justified change request; no change to the approved budget.
2. Rurik suggested dropping loyalty stamps to save effort. Discussed, not adopted; the scope stays as decided on 2026-09-29.

### 2026-11-26 Support rota planning
Draft rota for the first weeks after launch: two second-line engineers on weekdays, one on weekends, crews call a dedicated number. Final rota to be agreed after the go/no-go date is fixed.

### 2026-11-27 Weekly status, sprint 22
Done:
- Crew training material for the staff validation app reviewed by Wen.
- Performance pass on the QR ticket renderer: p95 down from 800 ms to 14 ms.
- Help-centre articles drafted for the gift voucher redemption.
- Rehearsal of the migration checklist on a copy of production data, 27 issues found.
In progress:
- Planning the next sprint with Giorgos; capacity is reduced by 25 days (leave).
- address autocomplete: review comments from Giorgos being addressed.
Waiting on:
- Access to the timetable system for the new analyst account is pending.
Numbers: velocity 26 points, open defects 60, automated tests 1652, crash-free sessions in the test group 96.3%.

### 2026-11-30 Chat excerpt, #tideline-dev
[11:29] Hanne: can I get a one-page summary for the audit committee by Friday?
[11:32] Sunniva: yes, I will send a draft tomorrow
[11:33] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[11:41] Emeka: fixed and documented in the runbook
[11:43] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[11:46] Tobias: thanks, I will join late


## Section 2: Finance tables (newest first)

### 2026-11-30 Finance snapshot (Lotte Vandermeer)

| Line | Amount (EUR) |
|---|---|
| Paid to date (invoices paid) | 868,000 |
| Open commitments (signed, not yet invoiced) | 143,000 |
| Forecast to complete, paid plus commitments plus remaining work | 1,327,000 |
Note: open commitments are not spend. The approved budget is the figure decided by the board.


### 2026-08-31 Finance snapshot (Lotte Vandermeer)

| Line | Amount (EUR) |
|---|---|
| Paid to date (invoices paid) | 531,000 |
| Open commitments (signed, not yet invoiced) | 212,000 |
| Forecast to complete | 1,330,000 |


## Appendices

### Appendix A: Decision register, snapshot taken 2026-06-30 (decisions D-001 to D-018)
This table is a snapshot as of 2026-06-30. It lists decisions made up to that date only and was pasted here later.

| ID | Date | Topic | Decision |
|---|---|---|---|
| D-001 | 2026-01-20 | Release scope | Baseline scope as listed in the kickoff minutes |
| D-002 | 2026-01-20 | Hosting | Own server room at the Harrowgate depot |
| D-003 | 2026-02-03 | Payment provider | Quayside Payments |
| D-004 | 2026-02-10 | Test devices | Twelve-device matrix, see Appendix E |
| D-005 | 2026-02-10 | Design system | Shared token library, single repository |
| D-006 | 2026-02-10 | Data migration | Big-bang cutover over one weekend |
| D-007 | 2026-02-10 | Fares | All fares +6% at go-live |
| D-008 | 2026-03-10 | Accessibility | Clearview Access, two rounds |
| D-009 | 2026-04-14 | Project owner | Tobias Reinholt, Head of Digital Services |
| D-010 | 2026-04-14 | Scope | Bike reservation module dropped |
| D-011 | 2026-05-06 | Pilot | Five pilot routes |
| D-012 | 2026-05-06 | Test plan | Update for five routes |
| D-013 | 2026-05-12 | Database | PostgreSQL for all persistent state |
| D-014 | 2026-05-20 | Payment provider | Lumen Pay replaces Quayside Payments |
| D-015 | 2026-06-12 | Build acceptance | First internal build accepted with 14 open defects |
| D-016 | 2026-06-18 | Go-live | 2027-05-10 |
| D-017 | 2026-06-18 | Milestones | Plan v2 adopted |
| D-018 | 2026-06-23 | Risk register | R-09 becomes top risk |


### Appendix B: Budget workbook v0.3 (DRAFT, dated 2026-02-10, pre-board figures)

| Line | Amount (EUR) | Note |
|---|---|---|
| Agency build (Brightwater) | 610,000 | fixed price, draft |
| Kiosk hardware | 182,000 | 61 units |
| Hosting and operations, year 1 | 96,000 | server room upgrade |
| Accessibility audit | 38,500 | two rounds |
| QA and test devices | 74,000 |  |
| Training and communications | 58,000 |  |
| Contingency | 91,500 | about 8% |
| Total (draft) | 1,150,000 | not approved, superseded by the board baseline |


### Appendix C: Pilot route readiness (DRAFT, dated 2026-06-02)

| Route | Crew briefed | Kiosk site ready | Pier signal check |
|---|---|---|---|
| Harrowgate-Quill Island | yes | yes | ok |
| Alder Sound-Pellham | yes | yes | ok |
| Greywater Crossing | yes | no | ok |
| Skellmoor-Drumlin | yes | no | weak |
| Tarn Narrows-Pellham | no | no | weak |
Draft count: 5 pilot routes. Status as of 2026-06-02 only.


### Appendix D: Milestone plan v2 (dated 2026-06-18)

| ID | Milestone | Date |
|---|---|---|
| M1 | Vendor selection | 2026-02-27 |
| M2 | Design sign-off | 2026-04-30 |
| M3 | First internal build | 2026-06-12 |
| M4 | Hosting go/no-go | 2026-07-14 |
| M5 | UAT start | 2026-12-07 |
| M6 | Release candidate | 2027-03-08 |
| M7 | Go-live | 2027-05-10 |


### Appendix E: Test device matrix (dated 2026-02-10)

| Device | Owner | Usage |
|---|---|---|
| Phone A (Android 12) | Giorgos | field only |
| Phone B (Android 13) | Anika | daily |
| Phone C (Android 14) | Anika | daily |
| Phone D (Android 14, small screen) | Anika | daily |
| Phone E (iOS 16) | Giorgos | accessibility tests |
| Phone F (iOS 17) | Giorgos | daily |
| Phone G (iOS 17, small screen) | Wen | accessibility tests |
| Tablet H (Android 13) | Emeka | weekly |
| Tablet I (iPadOS 17) | Anika | field only |
| Crew handheld J (rugged, Android 11) | Giorgos | daily |
| Crew handheld K (rugged, Android 11) | Wen | weekly |
| Kiosk L (reference unit) | Giorgos | daily |


### Appendix F: Sprint velocity, first half of 2026

| Sprint | Planned | Done |
|---|---|---|
| 1 | 46 | 45 |
| 2 | 33 | 31 |
| 3 | 33 | 25 |
| 4 | 45 | 28 |
| 5 | 36 | 46 |
| 6 | 38 | 38 |
| 7 | 36 | 33 |
| 8 | 43 | 31 |
| 9 | 35 | 23 |
| 10 | 47 | 37 |
| 11 | 36 | 44 |
| 12 | 45 | 32 |
| 13 | 37 | 22 |


### Appendix G: Contacts (fictional, dated 2026-02-10)

| Name | Organisation | Role |
|---|---|---|
| Ingrid Faulkner | Brightwater Digital | Account manager |
| Selma Dragovic | Lumen Pay | Sales lead |
| Marcus Oyelaran | Quayside Payments | Integration manager |
| Peter Lindgaard | Nordhaven Cloud | Solutions architect |
| Corinne Abbott | Clearview Access | Lead auditor |
| Hester Vandam | Marlin Kiosk Systems | Account manager |
| Joss Marlowe | Skerry Hosting | Sales engineer |


### Appendix I: Agency invoice log (dated 2026-09-30)

| Invoice | Date | Period | Amount (EUR) | Status |
|---|---|---|---|---|
| BW-2600 | 2026-02-02 | month 1 | 46,213 | paid |
| BW-2601 | 2026-03-09 | month 2 | 50,192 | paid |
| BW-2602 | 2026-04-03 | month 3 | 47,362 | paid |
| BW-2603 | 2026-05-05 | month 4 | 70,403 | paid |
| BW-2604 | 2026-06-06 | month 5 | 70,151 | paid |
| BW-2605 | 2026-07-03 | month 6 | 52,995 | paid |
| BW-2606 | 2026-08-02 | month 7 | 59,468 | paid |
| BW-2607 | 2026-09-07 | month 8 | 68,856 | paid |


### Appendix H: Glossary
- Pier group: a set of two or three piers served by one depot crew.
- Gangway refund: a refund issued by crew on the spot, e.g. after a cancelled sailing.
- Length tier: pricing band for vehicles by length in metres.
- Season-pass wallet: the part of the app that stores multi-month passes.


### Appendix J: Communications drafts
Drafts kept for reference.

### 2026-11-20 Marketing plan, DRAFT v0.2 (not approved)
Prepared by the communications team for discussion. Not yet reviewed by the steering committee.
- Proposes launching the app under the working name "Tideline Go" and refreshing the logo.
- Proposes a launch campaign budget of EUR 45,000 (not part of the approved budget).
- Awaiting comments from Tobias and Hanne; comments due 2026-12-10.

