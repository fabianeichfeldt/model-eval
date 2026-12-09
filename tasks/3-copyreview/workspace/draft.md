# Moving a club's observing data off the shared drive

*Dunmore Hill Astronomy Club, engineering notes*

In today's fast-paced world of amateur astronomy, data is everything. Our club has fourteen active members and one 250 mm reflector in a roll-off shed. The cooled camera produces about forty gigabytes of raw frames on a clear night. This post describes how we replaced a shared drive and a spreadsheet with a small automated pipeline over the winter of 2025. It is written for other clubs that might want to do the same, so it includes the mistakes.

## Where we started

For the first years the workflow was manual. An observer copied the night's frames from the shed laptop to a USB stick and carried it home. When the home connection allowed, the files were uploaded to a shared drive. Someone then added a row to a spreadsheet with the target name and the exposure time. Nobody had agreed on how to name files, so the drive held folders called "M31 final" and "m31-new-use-this".

The club kept records long before the spreadsheet existed. From 2019-2021 the club logged 212 sessions, and the 2020 total — 97 nights — was the highest. Most of those entries lived in a paper notebook that Ines kept dry through three winters. The spreadsheet only began in 2022, so anything older had to be typed in by hand later, and a few pages are still waiting for someone to do it.

The cost of the old setup showed up in the budget. Storage fees had become the second largest line after the shed rent. Treasurer Marta Veldkamp summed up the March meeting this way: "It's not a hobby budget, it's a rent budget." Nobody argued, and the treasurer was given a mandate to cut the storage bill before the summer.

The bottleneck was never the telescope; it was the spreadsheet. Observers skipped the entry on tired nights, and a missing row meant nobody could find the frames later. We lost most of one October to a single forgotten entry, because the only person who remembered the target name had gone on holiday.

## What we wanted

We held two meetings and wrote down requirements on a whiteboard. Volunteers wanted a process that was simple, reliable, and quick to learn. Ines, who does most of the imaging, added one rule: no step may require a command line on the shed laptop at two in the morning. The treasurer wanted storage costs to drop. Tomasz, our one developer, wanted every file to carry its own metadata so that the spreadsheet could be generated instead of typed.

We settled on a plan with four parts. A watcher on the shed laptop copies new frames to a staging folder. A nightly job uploads the staging folder to object storage. A script stacks the frames and renames them from their FITS headers. A small generator builds a catalogue page that lists every session with a preview image.

For storage we chose to leverage the object storage that the university physics department offers to local clubs. It costs us nothing as long as we stay under a quota, and the department gave us a bucket after a single email. That removed the largest line from the budget before we had written any code.

## Building the upload job

The watcher is a short Python script that checks the capture folder every minute and moves finished files into staging. A file counts as finished when its size has not changed for sixty seconds, which avoids copying a frame while the camera is still writing it. We tried a file-system event library first, but it missed events on the shed laptop's network share, so we went back to polling.

Each night the job writes the raw frames, the dark frames, and the flat frames to the archive. Calibration frames are kept apart from light frames by a prefix in the file name, so the stacking script can find the right darks for each session. The upload resumes where it stopped if the connection drops. That mattered more than we expected: nine of the first thirty nights had at least one dropped connection, because the shed gets its internet from a phone hotspot on a windowsill.

It's worth noting that the scheduler runs at 02:00 local time, after the last observer has left. Starting later meant fewer interrupted uploads, since the hotspot is shared with the clubhouse and gets busy in the evening. If the roof sensor still reports the roof as open at 02:00, the job waits and tries again every ten minutes.

## The timestamp surprise

During testing, stacked files kept landing in the wrong night's folder. Contrary to what the old wiki claimed, the camera does not write FITS headers in UTC; the logs from 14 March show local timestamps, two hours off the expected value. We had assumed UTC because the wiki said so and never checked a header by hand.

The fix was small. We now convert to UTC at ingestion and store the original offset in an extra header field. A session that crosses midnight stays with the night that started it, so a frame taken at 00:40 sits next to the frame taken at 23:50. We added a test with three real headers from the March logs before we trusted the conversion.

## Renaming and stacking

The stacking script — written by Tomasz over a weekend — now renames every file — a job nobody wanted — before upload. File names follow the pattern target, date, filter, exposure, for example `m31_2026-01-14_L_300s.fits`. The names sort correctly in any file browser and can be searched with a plain substring.

The new naming scheme is a game-changer for how clubs organize observations. The stacking itself uses a standard average with sigma clipping to reject satellite trails and hot pixels. We kept the settings conservative and let each observer override them per target through a small configuration file stored next to the raw frames.

The first full night of the new pipeline ran in January. Ines packed up at midnight and went home. By 08:00 the next morning her frames were in the catalogue, labelled and sorted, and she had not touched a keyboard after closing the roof.

And that changed everything.

## Measuring the result

So what do you do when forty gigabytes of raw frames arrive every clear night? We measured. For sixty nights after the switch we recorded the upload duration and the storage used, and we counted the sessions without a catalogue entry.

The median upload took 41 minutes. The old manual route took a day or more, because it waited on someone to drive home and find a free evening. Storage use fell by 38 percent. About a third of the old drive had been duplicate copies of the same frames, uploaded twice by observers who were unsure whether the first upload had worked. Sessions without a catalogue entry dropped from eleven in the last year of the spreadsheet to zero.

Finding a target went from a twenty-minute scroll through folders to a single search box. In a short survey, nine of ten members said they now look up older data at least once a month, and two members started reprocessing sessions from the autumn.

We also wanted to know whether longer exposures drifted more, since that decides how long a guided sub-exposure should be. We fit a linear drift model with robust standard errors, because a few cloudy nights produced extreme outliers. The slope was 0.4 arcseconds per additional minute of exposure, with a 95 percent interval of 0.2 to 0.6. That is small enough that we left the default exposure at 300 seconds.

The result is a robust workflow that volunteers actually enjoy using. The shed laptop has needed one restart since January, and the only support request was from a member who could not find the catalogue link.

## What we would change

We underestimated the work of backfilling. The spreadsheet rows from 2022 onward did not match file names, so each session had to be paired with its frames by date and target. Tomasz wrote a matching script, and it resolved about four out of five sessions without help. Someone still has to check the rest by eye.

We would also write the header conversion tests first. We found the timestamp problem only because stacked files landed in the wrong folder, and a test written on day one would have caught it a week earlier.

The archive is not just a place to keep images but a living record of the club's sky. We now store the original header with every frame and keep the weather notes from each session next to the files, so that a future member can tell why a night went badly.

We want to add plate solving, so that each frame is tagged with the sky region it covers. We also want a second person to learn the deployment, because at the moment only Tomasz can fix the scheduler. The notebook pages from before 2022 will be typed in over the next two winters, a few pages per meeting.

In conclusion, the migration shows that small clubs can achieve great things when everyone works together.
