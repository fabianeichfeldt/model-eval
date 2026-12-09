# Moving a club's observing data off the shared drive

*Dunmore Hill Astronomy Club, engineering notes*

In today's fast-paced world of amateur astronomy, data is everything. Our club has fourteen active members and one 250 mm reflector in a roll-off shed. The cooled camera produces about forty gigabytes of raw frames on a clear night. This post describes how we replaced a shared drive and a spreadsheet with a small automated pipeline over the winter of 2025. It is written for other clubs that might want to do the same, so it includes the mistakes.

## Where we started

For the first years the workflow was manual. An observer copied the night's frames from the shed laptop to a USB stick and carried it home. When the home connection allowed, the files were uploaded to a shared drive. Someone then added a row to a spreadsheet with the target name and the exposure time. Nobody had agreed on how to name files, so the drive held folders called "M31 final" and "m31-new-use-this".

The club kept records long before the spreadsheet existed. From 2019-2021 the club logged 212 sessions, and the 2020 total — 97 nights — was the highest. Most of those entries lived in a paper notebook that Ines kept dry through three winters. The spreadsheet only began in 2022, so anything older had to be typed in by hand later, and a few pages are still waiting for someone to do it.

The cost of the old setup showed up in the budget. Storage fees had become the second largest line after the shed rent. Several members felt the old drive was not worth its price. Treasurer Marta Veldkamp summed up the March meeting this way: "It's not a hobby budget, it's a rent budget." Nobody argued, and the treasurer was given a mandate to cut the storage bill before the summer.

Forget the telescope: the spreadsheet was the real bottleneck. Observers skipped the entry on tired nights, and a missing row meant nobody could find the frames later. We lost most of one October to a single forgotten entry, because the only person who remembered the target name had gone on holiday.

Most clubs find that a shared drive stops scaling at around a dozen members. Ours passed that point two years before we did anything about it. Every new member added a new naming habit, and the drive reflected each of them.

## What we wanted

We held two meetings and wrote down requirements on a whiteboard. Volunteers wanted a process that was simple, reliable, and quick to learn. Ines, who does most of the imaging, added one rule: no step may require a command line on the shed laptop at two in the morning. The treasurer wanted storage costs to drop. Tomasz, our one developer, wanted every file to carry its own metadata so that the spreadsheet could be generated instead of typed.

Here's the thing: nobody wants to read a spreadsheet at two in the morning. That sentence ended up as the unofficial design goal. If the pipeline needed a human to look at a table before it could proceed, it had failed.

We settled on a plan with four parts. A watcher on the shed laptop copies new frames to a staging folder. A nightly job uploads the staging folder to object storage. A script stacks the frames and renames them from their FITS headers. A small generator builds a catalogue page that lists every session with a preview image.

We agreed on three goals for the plan:

- **Speed:** frames reach the archive before breakfast.
- **Safety:** nothing is deleted before the upload is confirmed.
- **Clarity:** every file name says what it is.

## Choosing storage at Halden University

For storage we chose to leverage the object storage that the university physics department offers to local clubs. It costs us nothing as long as we stay under a quota, and the department gave us a bucket after a single email. That removed the largest line from the budget before we had written any code.

We compared it with two paid plans. Both were cheaper than the old shared drive, but both charged for downloads, and our reprocessing habits would have pushed the bill up in the winter months when people stack old data on cloudy nights. The university bucket has no download charge. The quota is 2 TB, which is roughly forty clear nights of raw frames, so we also needed a cleanup rule for old staging files.

## Building the upload job

The watcher is a short Python script that checks the capture folder every minute and moves finished files into staging. A file counts as finished when its size has not changed for sixty seconds, which avoids copying a frame while the camera is still writing it. We tried a file-system event library first, but it missed events on the shed laptop's network share, so we went back to polling.

The watcher reads two settings from a small config file:

- `scan_interval`: 60 seconds between checks
- `staging_dir`: the staging folder on the external drive

Each night the job writes the raw frames, the dark frames, and the flat frames to the archive. Calibration frames are kept apart from light frames by a prefix in the file name, so the stacking script can find the right darks for each session. The upload resumes where it stopped if the connection drops. That mattered more than we expected: nine of the first thirty nights had at least one dropped connection, because the shed gets its internet from a phone hotspot on a windowsill.

It's worth noting that the scheduler runs at 02:00 local time, after the last observer has left. Starting later meant fewer interrupted uploads, since the hotspot is shared with the clubhouse and gets busy in the evening. If the roof sensor still reports the roof as open at 02:00, the job waits and tries again every ten minutes.

## The timestamp surprise

During testing, stacked files kept landing in the wrong night's folder. Contrary to what the old wiki claimed, the camera does not write FITS headers in UTC; the logs from 14 March show local timestamps, two hours off the expected value. We had assumed UTC because the wiki said so and never checked a header by hand.

The fix was small. We now convert to UTC at ingestion and store the original offset in an extra header field. A session that crosses midnight stays with the night that started it, so a frame taken at 00:40 sits next to the frame taken at 23:50. We added a test with three real headers from the March logs before we trusted the conversion.

The scheduler log from the first night after the fix shows the whole sequence in one line.

> Log, 14 January, 02:10: roof closed, upload started.

## Renaming and stacking

The stacking script — written by Tomasz over a weekend — now renames every file — a job nobody wanted — before upload. File names follow the pattern target, date, filter, exposure, for example `m31_2026-01-14_L_300s.fits`. The names sort correctly in any file browser and can be searched with a plain substring.

The new naming scheme is a game-changer for how clubs organize observations. The stacking itself uses a standard average with sigma clipping to reject satellite trails and hot pixels. We kept the settings conservative and let each observer override them per target through a small configuration file stored next to the raw frames. Exposures run from 30 seconds to 300 seconds, depending on the target.

The first full night of the new pipeline ran in January. Ines packed up at midnight and went home. By 08:00 the next morning her frames were in the catalogue, labelled and sorted, and she had not touched a keyboard after closing the roof.

And that changed everything.

## The catalogue page

The generator reads the header of every stacked file and writes one static page per session, plus an index. Each session page shows the target, the filter, the total exposure and a preview image. We shoot mosaic panels in landscape orientation so that the stacked frames match the shape of the monitor, and the preview keeps that shape instead of cropping it to a square. Each session page features a preview, the exposure list and the weather notes.

The catalogue page serves as the club's single front door to its data. The index boasts a sort by date or by target and a search box that filters as you type. The page is a single static file with a small script, so it can live on the same bucket as the images and needs no server.

The catalogue helps members discover, explore, and engage with the club's sky. The page is useful to everyone, from first-time visitors to seasoned observers. We did not design for either group in particular. A visitor at an open evening can type a target name and see our own picture of it, and Ines can sort by filter to check which nights are missing a luminance stack.

## Frequently asked questions

### Why does the stacked image have a green tint?

The camera sensor leans green before white balance is applied, so the stacking script applies a fixed colour correction at the end. If the tint remains, check that the flat frames were shot with the same filter as the light frames.

### What happens if the shed laptop loses power?

The watcher keeps no state apart from the staging folder. On restart it scans the capture folder again and moves anything that is finished and not yet in staging.

## Testing without a sky

Clear nights are rare in winter, so we could not wait for real data to test each change. Tomasz built a small generator that writes fake frames with valid FITS headers: a target name, a time, a filter and an exposure. It also writes a few deliberately broken files, such as a frame with no filter keyword and a frame whose header time lies in the future. The watcher and the stacking script both run against this folder on his laptop whenever he changes them.

The broken files found two real problems before January. The stacking script crashed on a missing filter keyword, which in practice happens whenever someone swaps the filter wheel in the middle of a session. It now writes the frame to a folder named unknown-filter and continues. The second problem was a header time in the future, which turned out to be a laptop clock that had drifted after a power cut. The script now logs a warning and uses the file's modification time instead.

We also ran one dry night with the real hardware on a cloudy evening. Ines pointed the telescope at a bright street lamp, took ten short frames and let the whole chain run. The frames reached the catalogue in the right folder, and the preview image was a grey smear, which was the correct result for a street lamp. That night gave us the first end-to-end timing, and it showed that the preview step was slower than the upload itself. We moved the preview generation to run after the upload, so a slow preview cannot hold up the transfer.

The dry run finished at 04:12 with no errors.

## Cost breakdown

Let's dive into the numbers. The old shared drive plan cost the club 14 euros a month, which sounds small until it is compared with the shed rent, which the club splits among fourteen members. The new setup costs nothing for storage. The only recurring cost is the phone plan for the hotspot, which was already being paid.

The university also offers the club a second bucket for 2 euros a month, which we declined. Many members found the old drive slow; seven of the ten who answered the January survey said so. The drive's web interface caused most of the slowness: it loaded every preview in a folder before it showed a file list, and a folder with six hundred frames took more than a minute to open.

## Measuring the result

So what do you do when forty gigabytes of raw frames arrive every clear night? We measured. For sixty nights after the switch we recorded the upload duration and the storage used, and we counted the sessions without a catalogue entry.

The median upload took 41 minutes. The old manual route took a day or more, because it waited on someone to drive home and find a free evening. The difference is enormous: 41 minutes instead of a day or more. Storage use fell by 38 percent. About a third of the old drive had been duplicate copies of the same frames, uploaded twice by observers who were unsure whether the first upload had worked. Sessions without a catalogue entry dropped from eleven in the last year of the spreadsheet to zero.

Finding a target went from a twenty-minute scroll through folders to a single search box. Members rate the search box as the most useful part of the new setup: eight of the ten who answered the March survey put it first. In a short survey, nine of ten members said they now look up older data at least once a month, and two members started reprocessing sessions from the autumn.

We also wanted to know whether longer exposures drifted more, since that decides how long a guided sub-exposure should be. We fit a linear drift model with robust standard errors, because a few cloudy nights produced extreme outliers. The slope was 0.4 arcseconds per additional minute of exposure, with a 95 percent interval of 0.2 to 0.6. That is small enough that we left the default exposure at 300 seconds.

The result is a robust workflow that volunteers actually enjoy using. The new setup feels simpler, cleaner, and more straightforward. The shed laptop has needed one restart since January, and the only support request was from a member who could not find the catalogue link.

## Backfilling the old sessions

We underestimated the work of backfilling. The spreadsheet rows from 2022 onward did not match file names, so each session had to be paired with its frames by date and target. Backfilling meant navigating the complexities of three years of inconsistent file names. Tomasz wrote a matching script, and it resolved about four out of five sessions without help. Someone still has to check the rest by eye.

The remaining sessions fall into two groups. Some have frames but no spreadsheet row, so the target has to be recovered from the plate scale and the pointing in the headers. Others have a row but no frames, usually because the USB stick never made it to the drive. We mark the second group as missing and leave it there.

## Keeping It Running Night After Night

Keeping a pipeline alive was never about the code; it was about the people who run it. A pipeline that only one person understands is a risk for a volunteer club, so we wrote a one-page runbook and pinned it in the club chat. It describes where the logs are and how to restart the watcher. Ines followed the runbook during a trial run and found two steps that assumed knowledge only Tomasz had, so we rewrote them.

The university department rotates the bucket access keys once a year. We put the renewal date in the club calendar and stored the new key with the treasurer, who already holds the club's other shared logins. If the key expires, uploads fail and the watcher keeps the files in staging, so nothing is lost; the cost is a delay of a day or two.

Disk space on the shed laptop was the one thing we under-sized. Staging files are deleted only after the upload is confirmed, and after a week of poor connections the laptop had 180 GB of waiting frames and almost no free space. We added a rule that pauses the capture software's auto-start when free space falls below 50 GB, and we replaced the laptop's small internal drive with a 1 TB one over the following month.

Each season ends with a short review of the logs. We look at how many uploads were retried and whether any session is missing a catalogue entry. That takes about twenty minutes at a meeting and has found one broken cable so far.

And that is the whole secret.

## What we would change

We would write the header conversion tests first. We found the timestamp problem only because stacked files landed in the wrong folder, and a test written on day one would have caught it a week earlier.

The pipeline transformed how the whole club works with its data. Before it, a question such as "did we ever image that galaxy in hydrogen alpha?" meant asking whoever had been at the shed that year. Now it is a search. That has changed which projects members propose, because a multi-night project no longer depends on one person's memory of which nights were good.

The archive is not just a place to keep images but a living record of the club's sky. We now store the original header with every frame and keep the weather notes from each session next to the files, so that a future member can tell why a night went badly.

We want to add plate solving, so that each frame is tagged with the sky region it covers. We also want a second person to learn the deployment, because at the moment only Tomasz can fix the scheduler. The notebook pages from before 2022 will be typed in over the next two winters, a few pages per meeting.

In conclusion, the migration shows that small clubs can achieve great things when everyone works together.
