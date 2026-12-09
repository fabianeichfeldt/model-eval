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
- UAT start moves to 2027-01-11 (was 2026-12-14) because the accessibility fixes and the validation app offline mode need three more weeks.
- Clearview Access confirmed the accessibility retest for 2027-02-02; the date of 2027-01-19 is released. Status: round 1 completed, 6 of the 9 major findings fixed, retest pending.
- No other changes to report this week.



### 2026-10-27 Steering committee minutes (late-filed)
Present: Tobias Reinholt (chair), Sunniva Halvorsen, Lotte Vandermeer, Hanne Kowalczyk, Giorgos Pellman, Emeka Brandt.
1. With the phased migration agreed in August and the pilot stable on four routes, the go-live date moves forward from 2027-05-10 to 2027-04-26.
2. Milestone plan v3: UAT start moves from 2026-12-07 to 2026-12-14.
3. Lotte: spend to date EUR 742,000, on plan against the approved budget.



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
[16:00] Dev Rao: build 0.11 is on the test track, please install it before the walkthrough
[16:07] Wen: installed, the splash screen flickers once
[16:10] Anika: nightly run: 23 green, 777 red, mostly flaky selectors
[16:19] Emeka: I will quarantine the flaky ones and open tickets
[16:22] Giorgos: ferry cancelled due to wind, so no field test today
[16:27] Sunniva: ok, moving it to Thursday

### 2026-01-27 Chat excerpt, #tideline-dev
[08:10] Giorgos: crew at Tarn Narrows asked when they get the new handhelds
[08:11] Sunniva: not before the training week, I will confirm the date
[08:19] Emeka: pushed a fix for the timezone bug in departure times, summer time was off by one hour
[08:26] Anika: retesting now
[08:27] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[08:32] Sunniva: I will do it after lunch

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
[13:59] Emeka: anyone else seeing the staging login loop on Android 12?
[14:05] Anika: yes, started after yesterday's build, I will bisect
[14:11] Wen: the new spacing on the delay banner looks off on the narrow phones
[14:16] Sunniva: can you drop a screenshot in the design channel?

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
[08:22] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[08:27] Tobias: thanks, I will join late
[08:28] Anika: who owns the refund edge cases for part-paid tickets?
[08:33] Emeka: me, ticket is already assigned
[08:41] Lotte: does anyone know the licence cost for the map component?
[08:47] Dev Rao: it is open source, no cost, but we need to credit it

### 2026-02-16 Chat excerpt, #tideline-dev
[12:29] Giorgos: ferry cancelled due to wind, so no field test today
[12:37] Sunniva: ok, moving it to Thursday
[12:43] Wen: do we want the delay banner in amber or red?
[12:47] Tobias: amber, red is reserved for cancellations

### 2026-02-17 Risk review (monthly)
Top five by score, as discussed by Mira, Sunniva, Giorgos and Emeka:
1. R-02 Kiosk hardware delivery: Marlin quotes a 22-week lead time; any slip hits the pilot. Score 16. This is the top risk.
2. R-04 Key-person dependency on the lead developer. Score 12.
3. R-05 Timetable data quality from the legacy system. Score 12.
4. R-06 App store review delays. Score 9.
5. R-08 Seasonal staff training window. Score 8.
Mitigation for R-02: Giorgos asks Marlin for a staged delivery of 4 units per pier group.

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

### 2026-02-24 Operations liaison meeting
Present: Giorgos Pellman, Sunniva Halvorsen, crew representatives from three piers.
- Crew asked for larger text on the validation screen because of sun glare on deck.
- Winter timetable changes take effect on 2026-03-02; the legacy app will be updated manually.
- Lost-property flow is out of scope for now, noted for a later release.
- Next liaison meeting in six weeks.

### 2026-02-26 Chat excerpt, #tideline-dev
[09:26] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[09:28] Tobias: thanks, I will join late
[09:36] Anika: who owns the refund edge cases for part-paid tickets?
[09:44] Emeka: me, ticket is already assigned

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

### 2026-03-02 Chat excerpt, #tideline-dev
[13:56] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[14:04] Tobias: thanks, I will join late
[14:12] Anika: who owns the refund edge cases for part-paid tickets?
[14:20] Emeka: me, ticket is already assigned
[14:21] Lotte: does anyone know the licence cost for the map component?
[14:26] Dev Rao: it is open source, no cost, but we need to credit it

### 2026-03-03 Chat excerpt, #tideline-dev
[16:56] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[17:02] Sunniva: I will do it after lunch
[17:08] Dev Rao: build 0.4 is on the test track, please install it before the walkthrough
[17:10] Wen: installed, the splash screen flickers once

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

### 2026-03-09 Chat excerpt, #tideline-dev
[08:46] Anika: nightly run: 19 green, 791 red, mostly flaky selectors
[08:47] Emeka: I will quarantine the flaky ones and open tickets
[08:50] Giorgos: ferry cancelled due to wind, so no field test today
[08:51] Sunniva: ok, moving it to Thursday
[08:55] Wen: do we want the delay banner in amber or red?
[08:58] Tobias: amber, red is reserved for cancellations

### 2026-03-10 Accessibility audit planning
Corinne Abbott (Clearview Access) presented the audit method: expert review plus tests with screen reader and switch-control users, two rounds.
- Clearview Access is commissioned for the accessibility audit; first-round window 2026-10-12 to 2026-10-23.
- No audit work has been done yet. Wen to prepare a component inventory by August.
- Fee: EUR 38,500 for two rounds (inside the baseline budget).

### 2026-03-12 Chat excerpt, #tideline-dev
[17:33] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[17:42] Emeka: fixed and documented in the runbook
[17:47] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[17:49] Tobias: thanks, I will join late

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

### 2026-04-03 Chat excerpt, #tideline-dev
[09:45] Anika: nightly run: 26 green, 749 red, mostly flaky selectors
[09:53] Emeka: I will quarantine the flaky ones and open tickets
[10:02] Giorgos: ferry cancelled due to wind, so no field test today
[10:04] Sunniva: ok, moving it to Thursday
[10:06] Wen: do we want the delay banner in amber or red?
[10:15] Tobias: amber, red is reserved for cancellations

### 2026-04-08 Hosting workshop (notes)
Attendees: Tobias Reinholt, Emeka Brandt, Giorgos Pellman, Sunniva Halvorsen, Joss Marlowe (Skerry Hosting, by video).
- Skerry Hosting proposed a hybrid set-up: keep the booking database in colocation racks at their site and run the stateless services in the depot server room, EUR 6,400 per month.
- Emeka's concern: two sites double the operational work for a team of three.
- Outcome: proposal tabled, no vote taken and no follow-up requested. The hybrid option is not pursued. The depot server room remains the working assumption until the budget review.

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
[09:00] Anika: nightly run: 34 green, 310 red, mostly flaky selectors
[09:05] Emeka: I will quarantine the flaky ones and open tickets
[09:13] Giorgos: ferry cancelled due to wind, so no field test today
[09:18] Sunniva: ok, moving it to Thursday

### 2026-04-14 Steering committee minutes
Present: Mira Anselm, Tobias Reinholt, Sunniva Halvorsen, Lotte Vandermeer, Hanne Kowalczyk, Giorgos Pellman.
1. Ownership: Mira Anselm moves to the fleet renewal programme with immediate effect. Tobias Reinholt, Head of Digital Services, becomes project owner of Tideline from today. Mira stays on the steering committee as an advisor.
2. Scope: to protect the budget, the bike reservation module is dropped from the release scope.
3. Design sign-off milestone confirmed for 2026-04-30.
4. Lotte reports spend to date: EUR 118,000.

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

### 2026-04-29 Chat excerpt, #tideline-dev
[09:59] Giorgos: ferry cancelled due to wind, so no field test today
[10:02] Sunniva: ok, moving it to Thursday
[10:10] Wen: do we want the delay banner in amber or red?
[10:19] Tobias: amber, red is reserved for cancellations
[10:21] Hanne: can I get a one-page summary for the audit committee by Friday?
[10:28] Sunniva: yes, I will send a draft tomorrow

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

### 2026-05-11 Chat excerpt, #tideline-dev
[10:18] Anika: who owns the refund edge cases for part-paid tickets?
[10:25] Emeka: me, ticket is already assigned
[10:27] Lotte: does anyone know the licence cost for the map component?
[10:33] Dev Rao: it is open source, no cost, but we need to credit it
[10:42] Wen: uploaded the final icons for the vehicle length tiers
[10:44] Sunniva: great, merging them tonight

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

### 2026-05-20 Decision D-014: payment provider changed
Present: Tobias Reinholt, Lotte Vandermeer, Emeka Brandt, Sunniva Halvorsen.
- Decision: switch from Quayside Payments to Lumen Pay. Reason: lower fees (0.85%, no fixed charge) and an earlier certification slot.
- Quayside to be informed by Lotte; the Quayside contract was not yet signed, so no penalty applies.
- Emeka to rework the payment adapter by end of June.
Decided by: Tobias Reinholt.

### 2026-05-25 Chat excerpt, #tideline-dev
[11:21] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[11:25] Tobias: thanks, I will join late
[11:26] Anika: who owns the refund edge cases for part-paid tickets?
[11:29] Emeka: me, ticket is already assigned
[11:37] Lotte: does anyone know the licence cost for the map component?
[11:38] Dev Rao: it is open source, no cost, but we need to credit it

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

### 2026-06-09 Usability test round 2
Anika and Wen ran sessions with 11 passengers aged 19 to 78.
- 9 of 11 completed a vehicle booking without help; the two who did not got lost on the length selector.
- Several asked for a clearer "total price" line before the pay button.
- Older participants preferred larger buttons; Wen to propose a density setting.
- Quote from one participant: "It is better than the old one, which is not hard." 

### 2026-06-15 Chat excerpt, #tideline-dev
[10:22] Hanne: can I get a one-page summary for the audit committee by Friday?
[10:25] Sunniva: yes, I will send a draft tomorrow
[10:32] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[10:41] Emeka: fixed and documented in the runbook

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

### 2026-06-22 Chat excerpt, #tideline-dev
[13:08] Giorgos: ferry cancelled due to wind, so no field test today
[13:15] Sunniva: ok, moving it to Thursday
[13:17] Wen: do we want the delay banner in amber or red?
[13:22] Tobias: amber, red is reserved for cancellations

### 2026-06-23 Risk review (monthly)
1. R-09 Payment provider certification: Lumen's certification slot (week of 2026-09-07) leaves no slack for a failed first attempt. Score 20. This is now the top risk.
2. R-04 Key-person dependency on the lead developer. Score 12.
3. R-02 Kiosk hardware delivery: Marlin confirmed the first batch for 2026-08-17. Score down to 9.
4. R-05 Timetable data quality. Score 10.
5. R-11 Accessibility findings arriving late in the project. Score 9.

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

### 2026-07-06 Chat excerpt, #tideline-dev
[16:36] Giorgos: ferry cancelled due to wind, so no field test today
[16:38] Sunniva: ok, moving it to Thursday
[16:40] Wen: do we want the delay banner in amber or red?
[16:49] Tobias: amber, red is reserved for cancellations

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

### 2026-07-14 Board meeting extract: Tideline
Present: Rurik Dahl (chair), Hanne Kowalczyk, Tobias Reinholt, Lotte Vandermeer, three further board members.
1. Budget: the board raises the total project budget from EUR 1,200,000 to EUR 1,340,000 to cover cloud hosting and additional QA capacity. Approved unanimously.
2. Hosting: decision D-019, the back end moves to Nordhaven Cloud in the Frankfurt region. The depot server room is no longer used for Tideline. Rationale: no 24x7 on-call staff at the depot, and the sandbox performed well.
3. The board asks for a revised risk summary in October.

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

### 2026-07-21 Brightwater proposal on data migration (presentation notes)
Ingrid Faulkner presented a dual-write approach: old and new back end both receive every booking for 8 weeks while data is reconciled nightly.
- Emeka and Anika raised concerns about reconciliation effort and duplicate-booking edge cases.
- Tobias: not adopted. The team is asked to come back with a route-based alternative by the next steering meeting.

### 2026-07-21 Chat excerpt, #tideline-dev
[08:30] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[08:34] Emeka: fixed and documented in the runbook
[08:43] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[08:50] Tobias: thanks, I will join late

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

### 2026-07-28 Supplier call: Marlin Kiosk Systems
Giorgos and Sunniva spoke with the Marlin account team.
- Touchscreens for the kiosks arrive in two batches; firmware image to be signed by Brightwater.
- Marlin offers a remote-diagnostics add-on at EUR 14 per unit per month; parked for later.
- Enclosure colour: anthracite, as agreed with the harbour authority.

### 2026-07-30 Chat excerpt, #tideline-dev
[09:06] Dev Rao: build 0.22 is on the test track, please install it before the walkthrough
[09:09] Wen: installed, the splash screen flickers once
[09:11] Anika: nightly run: 4 green, 211 red, mostly flaky selectors
[09:17] Emeka: I will quarantine the flaky ones and open tickets
[09:19] Giorgos: ferry cancelled due to wind, so no field test today
[09:26] Sunniva: ok, moving it to Thursday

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

### 2026-08-03 Chat excerpt, #tideline-dev
[12:32] Emeka: pushed a fix for the timezone bug in departure times, summer time was off by one hour
[12:38] Anika: retesting now
[12:44] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[12:48] Sunniva: I will do it after lunch
[12:53] Dev Rao: build 0.12 is on the test track, please install it before the walkthrough
[12:57] Wen: installed, the splash screen flickers once

### 2026-08-04 Decision D-022: data migration approach revised
Present: Tobias Reinholt, Emeka Brandt, Sunniva Halvorsen, Anika Osei, Giorgos Pellman.
- Decision: replace the single weekend cutover (D-006) with a phased migration, route by route. Each route migrates its season-pass holders and open bookings in one step, followed by a 4-week parallel run in which the old app stays read-only.
- Reason: a single cutover has no rollback path once ticket sales resume on Monday.
- Emeka to produce the per-route migration checklist by 2026-09-04.
Decided by: Tobias Reinholt.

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

### 2026-08-07 Chat excerpt, #tideline-dev
[16:31] Anika: nightly run: 3 green, 839 red, mostly flaky selectors
[16:38] Emeka: I will quarantine the flaky ones and open tickets
[16:42] Giorgos: ferry cancelled due to wind, so no field test today
[16:43] Sunniva: ok, moving it to Thursday
[16:46] Wen: do we want the delay banner in amber or red?
[16:53] Tobias: amber, red is reserved for cancellations

### 2026-08-11 Finance proposal on fares (chat summary)
Lotte floated a flat surcharge of EUR 0.50 per single ticket instead of a percentage rise. Hanne: simpler to explain, but regressive for short routes. Discussion moved to the board meeting on 2026-08-25.

### 2026-08-11 Chat excerpt, #tideline-dev
[08:38] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[08:45] Sunniva: I will do it after lunch
[08:50] Dev Rao: build 0.27 is on the test track, please install it before the walkthrough
[08:54] Wen: installed, the splash screen flickers once
[09:03] Anika: nightly run: 29 green, 546 red, mostly flaky selectors
[09:10] Emeka: I will quarantine the flaky ones and open tickets

### 2026-08-18 Training plan meeting
- Crew training in half-day sessions, groups of 12, at the depot and on board when moored.
- A short video for each task: scan, refund at the gangway, manual lookup.
- Giorgos wants a laminated one-page card on every validation handheld.
- Training dates depend on the migration plan; to be fixed after the checklist is ready.

### 2026-08-20 Chat excerpt, #tideline-dev
[16:24] Hanne: can I get a one-page summary for the audit committee by Friday?
[16:32] Sunniva: yes, I will send a draft tomorrow
[16:38] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[16:43] Emeka: fixed and documented in the runbook

### 2026-08-20 Chat excerpt, #tideline-dev
[12:24] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[12:29] Emeka: fixed and documented in the runbook
[12:34] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[12:43] Tobias: thanks, I will join late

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

### 2026-08-25 Board meeting extract: fares
Present: Rurik Dahl (chair), Hanne Kowalczyk, Tobias Reinholt, Lotte Vandermeer, three further board members.
1. After the passenger consultation (1,840 responses), decision D-025 replaces D-007: single-journey fares rise by 4% at go-live. Multi-ride cards and season passes are unchanged.
2. The flat EUR 0.50 surcharge proposed on 2026-08-11 was discussed and rejected.
3. Hanne asks for a fare table for the website by February.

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

### 2026-08-31 Chat excerpt, #tideline-dev
[16:50] Dev Rao: build 0.6 is on the test track, please install it before the walkthrough
[16:52] Wen: installed, the splash screen flickers once
[17:00] Anika: nightly run: 16 green, 460 red, mostly flaky selectors
[17:04] Emeka: I will quarantine the flaky ones and open tickets

### 2026-09-02 Quoted email: Brightwater Digital
From: Ingrid Faulkner <ingrid.faulkner@brightwater.example.com>
To: Tobias Reinholt, Lotte Vandermeer
Subject: Tideline - updated programme estimate

> Hello both, following the changes since June we have re-estimated the whole programme including the payment adapter rework, extended QA and the migration tooling. Our current estimate for the total programme cost is EUR 1,410,000. Please treat this as an estimate to be reviewed together; it is not a change request yet. Best regards, Ingrid

### 2026-09-03 Notes: reply to Brightwater estimate
Tobias and Lotte met. The estimate is a vendor figure and has no board approval; no change request has been filed. Lotte will ask Brightwater for a line-by-line breakdown. Until then the approved budget stands as decided by the board.

### 2026-09-03 Chat excerpt, #tideline-dev
[10:06] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[10:13] Emeka: fixed and documented in the runbook
[10:16] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[10:21] Tobias: thanks, I will join late
[10:26] Anika: who owns the refund edge cases for part-paid tickets?
[10:32] Emeka: me, ticket is already assigned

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

### 2026-09-15 Steering committee minutes
Present: Tobias Reinholt (chair), Sunniva Halvorsen, Lotte Vandermeer, Giorgos Pellman, Emeka Brandt.
1. Pier works at Drumlin start in November and close the quay for six months. The Skellmoor-Drumlin route leaves the pilot. The pilot continues on 4 routes: Harrowgate-Quill Island, Alder Sound-Pellham, Greywater Crossing, Tarn Narrows-Pellham.
2. Test plan to be reduced accordingly; Anika to update.
3. Lumen certification session was held in the week of 2026-09-07; results expected by end of October.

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
[10:56] Emeka: pushed a fix for the timezone bug in departure times, summer time was off by one hour
[11:02] Anika: retesting now
[11:05] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[11:07] Sunniva: I will do it after lunch

### 2026-09-21 Chat excerpt, #tideline-dev
[13:13] Giorgos: ferry cancelled due to wind, so no field test today
[13:22] Sunniva: ok, moving it to Thursday
[13:29] Wen: do we want the delay banner in amber or red?
[13:30] Tobias: amber, red is reserved for cancellations

### 2026-09-21 Chat excerpt, #tideline-dev
[10:32] Giorgos: crew at Quill Island asked when they get the new handhelds
[10:37] Sunniva: not before the training week, I will confirm the date
[10:45] Emeka: pushed a fix for the timezone bug in departure times, summer time was off by one hour
[10:51] Anika: retesting now

### 2026-09-22 Customer service console review
Present: Anika Osei, Wen Zhao-Ferreira, two call-centre agents.
- Agents want a single search for name, booking number and licence plate.
- Refund reasons need a fixed list for reporting.
- The note field must not be shown to passengers; confirmed in the data model.
- Agents asked for keyboard shortcuts; backlog item created.

### 2026-09-22 Chat excerpt, #tideline-dev
[12:35] Hanne: can I get a one-page summary for the audit committee by Friday?
[12:42] Sunniva: yes, I will send a draft tomorrow
[12:48] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[12:57] Emeka: fixed and documented in the runbook
[13:00] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[13:03] Tobias: thanks, I will join late

### 2026-09-23 Chat excerpt, #tideline-dev
[12:34] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[12:37] Emeka: fixed and documented in the runbook
[12:43] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[12:50] Tobias: thanks, I will join late
[12:56] Anika: who owns the refund edge cases for part-paid tickets?
[13:00] Emeka: me, ticket is already assigned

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

### 2026-10-05 Chat excerpt, #tideline-dev
[12:21] Lotte: invoice from the agency is in, can someone check hours against the timesheet?
[12:30] Sunniva: I will do it after lunch
[12:36] Dev Rao: build 0.39 is on the test track, please install it before the walkthrough
[12:41] Wen: installed, the splash screen flickers once

### 2026-10-06 Security review (summary)
External reviewer visited for two days. No critical findings. Medium findings: verbose error messages in two endpoints, missing rate limit on the password reset, outdated library in the push service. Emeka owns the fixes; all scheduled for the next two sprints.

### 2026-10-08 Chat excerpt, #tideline-dev
[10:38] Anika: nightly run: 24 green, 679 red, mostly flaky selectors
[10:42] Emeka: I will quarantine the flaky ones and open tickets
[10:47] Giorgos: ferry cancelled due to wind, so no field test today
[10:55] Sunniva: ok, moving it to Thursday
[11:04] Wen: do we want the delay banner in amber or red?
[11:05] Tobias: amber, red is reserved for cancellations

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

### 2026-10-19 Chat excerpt, #tideline-dev
[11:23] Anika: nightly run: 25 green, 278 red, mostly flaky selectors
[11:24] Emeka: I will quarantine the flaky ones and open tickets
[11:26] Giorgos: ferry cancelled due to wind, so no field test today
[11:30] Sunniva: ok, moving it to Thursday
[11:31] Wen: do we want the delay banner in amber or red?
[11:37] Tobias: amber, red is reserved for cancellations

### 2026-10-20 Accessibility audit: round 1 report received
Clearview Access delivered the round 1 report (audit window was 2026-10-12 to 2026-10-23, report brought forward). 9 major findings, 31 minor. Most major findings concern the date picker, the seat-less deck selector and missing labels in the season-pass wallet.
Wen to triage by 2026-10-30.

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

### 2026-10-28 Chat excerpt, #tideline-dev
[16:34] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[16:43] Tobias: thanks, I will join late
[16:50] Anika: who owns the refund edge cases for part-paid tickets?
[16:58] Emeka: me, ticket is already assigned
[17:02] Lotte: does anyone know the licence cost for the map component?
[17:05] Dev Rao: it is open source, no cost, but we need to credit it

### 2026-10-29 Chat excerpt, #tideline-dev
[14:51] Anika: nightly run: 8 green, 632 red, mostly flaky selectors
[14:58] Emeka: I will quarantine the flaky ones and open tickets
[15:04] Giorgos: ferry cancelled due to wind, so no field test today
[15:08] Sunniva: ok, moving it to Thursday
[15:15] Wen: do we want the delay banner in amber or red?
[15:17] Tobias: amber, red is reserved for cancellations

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

### 2026-10-30 Chat excerpt, #tideline-dev
[17:37] Dev Rao: build 0.23 is on the test track, please install it before the walkthrough
[17:46] Wen: installed, the splash screen flickers once
[17:49] Anika: nightly run: 11 green, 375 red, mostly flaky selectors
[17:56] Emeka: I will quarantine the flaky ones and open tickets
[18:03] Giorgos: ferry cancelled due to wind, so no field test today
[18:09] Sunniva: ok, moving it to Thursday

### 2026-10-30 Chat excerpt, #tideline-dev
[16:46] Anika: nightly run: 33 green, 908 red, mostly flaky selectors
[16:47] Emeka: I will quarantine the flaky ones and open tickets
[16:56] Giorgos: ferry cancelled due to wind, so no field test today
[17:03] Sunniva: ok, moving it to Thursday
[17:08] Wen: do we want the delay banner in amber or red?
[17:11] Tobias: amber, red is reserved for cancellations

### 2026-11-03 Passenger communications plan
- Teaser posters in the second week of March, app store pages two weeks before launch.
- Newsletter to 14,000 subscribers; a separate letter for season-pass holders.
- FAQ: how to move a season pass, how refunds work, how to get a receipt for the employer.
- Giorgos to nominate two crew members as "app ambassadors" per pier.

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

### 2026-11-09 Chat excerpt, #tideline-dev
[13:33] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[13:42] Tobias: thanks, I will join late
[13:47] Anika: who owns the refund edge cases for part-paid tickets?
[13:54] Emeka: me, ticket is already assigned
[14:01] Lotte: does anyone know the licence cost for the map component?
[14:10] Dev Rao: it is open source, no cost, but we need to credit it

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

### 2026-11-17 Operations liaison meeting
Present: Giorgos Pellman, Sunniva Halvorsen, crew representatives.
- Winter timetable from 2026-12-14 contains four reduced sailings; the timetable import must show them correctly.
- Crew report that the old handhelds drain quickly in cold weather; battery packs ordered.
- Giorgos will join the field test at Tarn Narrows.

### 2026-11-23 Risk review (monthly)
1. R-15 Ticket validation at piers with poor mobile coverage: crews scan QR tickets and field tests at Tarn Narrows and Quill Island showed dead zones of up to 40 seconds. The validation app needs an offline mode that is reliable. Score 20. This is the top risk.
2. R-04 Key-person dependency on the lead developer. Score 12.
3. R-12 Quayside certification slot in December. Score 9.
4. R-02 Kiosk hardware: all units delivered, risk closed.
5. R-09 Payment provider certification: closed with D-031.

### 2026-11-23 Chat excerpt, #tideline-dev
[10:58] Anika: nightly run: 39 green, 858 red, mostly flaky selectors
[11:06] Emeka: I will quarantine the flaky ones and open tickets
[11:07] Giorgos: ferry cancelled due to wind, so no field test today
[11:11] Sunniva: ok, moving it to Thursday

### 2026-11-24 Chat excerpt, #tideline-dev
[15:02] Dev Rao: the CDN cache rule was wrong, the timetable was stale for ten minutes
[15:11] Emeka: fixed and documented in the runbook
[15:14] Ingrid: reminder: the sprint review is at 14:00, slides in the shared folder
[15:18] Tobias: thanks, I will join late
[15:20] Anika: who owns the refund edge cases for part-paid tickets?
[15:24] Emeka: me, ticket is already assigned

### 2026-11-25 Board meeting extract: budget and scope proposals
1. Hanne tabled a proposal to raise the budget to EUR 1,475,000 to build a larger contingency. The board did not approve it and asked for a justified change request; no change to the approved budget.
2. Rurik suggested dropping loyalty stamps to save effort. Discussed, not adopted; the scope stays as decided on 2026-09-29.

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
| Phone A (Android 12) | Wen | accessibility tests |
| Phone B (Android 13) | Emeka | daily |
| Phone C (Android 14) | Emeka | daily |
| Phone D (Android 14, small screen) | Giorgos | daily |
| Phone E (iOS 16) | Giorgos | daily |
| Phone F (iOS 17) | Wen | weekly |
| Phone G (iOS 17, small screen) | Anika | daily |
| Tablet H (Android 13) | Emeka | daily |
| Tablet I (iPadOS 17) | Emeka | accessibility tests |
| Crew handheld J (rugged, Android 11) | Wen | field only |
| Crew handheld K (rugged, Android 11) | Emeka | field only |
| Kiosk L (reference unit) | Emeka | field only |


### Appendix F: Sprint velocity, first half of 2026

| Sprint | Planned | Done |
|---|---|---|
| 1 | 33 | 46 |
| 2 | 30 | 32 |
| 3 | 43 | 30 |
| 4 | 46 | 24 |
| 5 | 38 | 44 |
| 6 | 48 | 42 |
| 7 | 32 | 37 |
| 8 | 44 | 38 |
| 9 | 41 | 23 |
| 10 | 45 | 40 |
| 11 | 35 | 33 |
| 12 | 35 | 30 |
| 13 | 33 | 40 |


### Appendix G: Contacts (fictional)

| Name | Organisation | Role |
|---|---|---|
| Ingrid Faulkner | Brightwater Digital | Account manager |
| Selma Dragovic | Lumen Pay | Sales lead |
| Marcus Oyelaran | Quayside Payments | Integration manager |
| Peter Lindgaard | Nordhaven Cloud | Solutions architect |
| Corinne Abbott | Clearview Access | Lead auditor |
| Hester Vandam | Marlin Kiosk Systems | Account manager |
| Joss Marlowe | Skerry Hosting | Sales engineer |


### Appendix H: Glossary
- Pier group: a set of two or three piers served by one depot crew.
- Gangway refund: a refund issued by crew on the spot, e.g. after a cancelled sailing.
- Length tier: pricing band for vehicles by length in metres.
- Season-pass wallet: the part of the app that stores multi-month passes.

