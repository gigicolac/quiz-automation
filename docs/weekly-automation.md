# Weekly automation: three quizzes a week, no manual steps

Giulia (10 Nov 2026): "From next week all three quiz creation, upload, and scheduling should all be automatic. Please notify me each time a quiz and the subsequent shorts have been uploaded." She also asked for no approval stops (6 Nov), and gave a standing merge authorisation for quiz-only pull requests (see AGENTS.md).

This is the runbook the scheduled tasks follow. They start with no memory of earlier chats, so everything they need is here or linked from here.

## The week at a glance (Sydney time)

| When | What | Where |
|---|---|---|
| Mon 10:13 | Studio steps, then the **weekly report** email to Giulia and Shoma (Studio-only numbers: A/B results, retention) | Mac scheduled task (Giulia's MacBook) |
| Mon 1:37pm | **Plan and write** the week's 3 quizzes, start their GIF searches | Cloud scheduled task "weekly quizzes" |
| Every 3 h, Mon 4:41pm to Thu | **Move the quizzes along**: start the next build, check finished builds, approve, merge | Cloud scheduled task "weekly quizzes: progress" |
| Daily 8:00am | Upload the next approved quiz on main to the next free slot (Thu 3pm / Sat 1pm / Sun 1pm US Eastern) | GitHub `upload.yml` |
| Daily 9:30am | Make and upload Shorts (5 per quiz, 8am and 6pm US Eastern) | GitHub `shorts.yml` |
| Daily 11:47am | Email Giulia and Shoma about anything uploaded in the last day | Cloud scheduled task |
| Tue/Fri/Sun/Mon 10:13am | Studio-only settings (end screen, location, level, A/B test, pinning) | Mac scheduled task |

The Mac task's instructions live in docs/mac-studio-task.md; the cloud tasks follow this file. To change what a task does, change the file through a pull request. Device-bound tasks need Giulia's approval for every prompt edit, so the prompts only point here.

**Keep approvals to a minimum** (Giulia, 11 Nov 2026: "try to minimise the number of new tasks or updates"):
- Don't create new scheduled tasks, and don't edit the existing tasks' prompts. Change these docs instead; the four tasks read them on every run.
- Above all, never create or edit a task that runs on Giulia's Mac: each one needs her approval on that computer.
- If a new task really is unavoidable, prefer a cloud task, and say why in the PR.

Release slots for the week the quizzes are written in: Thursday 3pm, Saturday 1pm and Sunday 1pm US Eastern (Fri 6–7am, Sun 4–5am and Mon 4–5am Melbourne).

## 1. Plan (Monday)

1. Read `config/categories.json` and every `quizzes/*/quiz.json` (`category`, `topic`) on main and on open `claude/quiz-NN` branches. The next quiz number is one more than the highest `quizzes/quiz-NN`, counting any open `claude/quiz-NN` branches too.
2. **Pick the week's 3 quizzes by performance** (Giulia, 23 Nov 2026: "aim to create 1x general knowledge quiz each week - and then rotate the other categories for the other two depending on performance. Let's go best performed topic, second best, third best and see how that performs").
   - **Quiz 1 is always General Knowledge** (our best performer: #9 has the most views and 6:38 average viewing in its second week).
   - **Quizzes 2 and 3** come from the top 3 other categories in `config/categories.json` `performance_rank`. Take them in turn: week 1 = 1st + 2nd, week 2 = 3rd + 1st, week 3 = 2nd + 3rd, then repeat. The last two weeks' categories show where you are.
   - Re-rank each Monday from the weekly report: first-week views, then average view duration, then click-through rate. Update `performance_rank` through a small PR (not the quiz PRs) and say what moved.
   - A topic is still never repeated within 365 days. Follow every line of `rules`.
   - **Fandom:** research what people love and search for right now: vidIQ keyword research and outliers, YouTube trending. Pick a franchise not quizzed in the last 365 days (`history` plus quiz.json `topic`s).
   - **Education:** a Victorian Curriculum unit for one year level from 7 to 12.
   - **Family-friendly only.** If a topic could be sexual, violent, hateful or otherwise unsuitable, pick another.
3. Read the latest weekly report email in Giulia's Gmail ("One More Quiz weekly report", sent by the Mac task that morning). Apply what it recommends: difficulty, thumbnail test (`config/youtube.json` `thumbnail_test`), hook wording, tags. Note what you changed for the next report.
4. **Competitor research (every week; Giulia, 16 Nov 2026).** Follow docs/competitor-research.md: use vidIQ to find quiz videos with **1M+ views** for this week's categories, and copy what works from those in our format: topic, title formula, thumbnail layout, question types and format. Write every question, title and thumbnail in our own words (never copy a competitor's questions or images). Prefer a topic with proven 1M+ demand when the rotation allows it. Add a line to that file's log with the searches and what you applied.

## 2. Write each quiz (Monday)

One branch per quiz: `claude/quiz-NN` from current `origin/main`. Copy the shape of the latest quiz folder (for example `quizzes/quiz-12`).

- **`quiz.json`**
  - `id`, `number`, `series`, `difficulty`, `title`, `description_hook`, `thumbnail_tagline`, `tags`, `tags_research`, `status: "questions_written"`.
  - `review.questions`: decision `auto-approved`, with a note saying who wrote and fact-checked them and when.
  - `questions`: 50 of them, each with `n`, `question`, `answer` (short, with one emoji) and `reveal` (one fun sentence).
- **Questions**
  - 50 per quiz, **medium overall, fandom included** (trial from 16 Nov 2026; Quiz #10 Disney, written hard, lost 60% of viewers by Q3). Q6–35 medium, Q36–50 the hardest. Fandom quizzes ask what a real fan knows, not obscure trivia.
  - **The first 3 questions decide whether people stay** (Giulia, 23 Nov: Movies and Pop Culture lost half their viewers by Q3). They must be:
    - **instantly answerable but satisfying**: the topic's most famous characters, scenes or facts, so a casual viewer thinks "I know this!" (not so easy it feels like a kids' quiz);
    - **picture-led**: an iconic, recognisable GIF for both question and answer;
    - **varied**: Q1 a near-certain "yes!", Q2 a famous one with a fun reveal, Q3 a "did you know?" twist that makes people want the next answer;
    - **short**: under 12 words each, so the countdown starts fast.
    - What held best so far: #9's opener (general knowledge, 60% still watching at Q3) vs #13's (2000s pop culture, 50%) and #10's (hard Disney, 33%). Note in `quiz.json` `review.questions` how Q1–3 follow these rules.
  - **Keep people watching past 6 minutes** (Giulia's goal: average viewing of at least 6 minutes). Around Q8–12 put the most recognisable picture question of the quiz, and spread "wow" reveals evenly so no stretch of 5 questions is all hard. A score-checkpoint card every 10 questions is being added to the build (Giulia approved it on 23 Nov); her approval of the first video with it comes before that quiz is uploaded.
  - **Movie questions in every quiz** (Giulia, 23 Nov: movie Shorts perform best). General Knowledge and Pop Culture quizzes include 7–8 movie questions spread through the 50, each marked `"movie": true` in quiz.json. With 7 or more, the first Short of that quiz is all movie questions; the other Short is the block of 7 with the most of them (scripts/make_shorts.py).
  - **Fandom and TV quizzes test what a true fan knows, not names** (Giulia, 14 Dec 2026, on Marvel #20: "The questions mainly were asking what each character was named, but a true fan would know the little details"). Rules:
    - At most 8 of the 50 may be naming questions ("Which hero is…?", "What is X's real name?", "What is X called?"). Count them before committing; rewrite any over 8.
    - Q1–5 stay easy openers (rules above). From Q6, ask the details that separate a fan from someone who has seen the films once: a specific scene or line and who says it, an alias or cover story a character uses in one film, a prop or object and where it appears, the order of events, numbers (years, counts, ages), who owned or built something first, relationships, where a running joke started, Easter eggs and well-documented behind-the-scenes facts.
    - Style reference: the V&A's "hardest ever Avengers quiz" (vam.ac.uk/mused/films-shows/marvel-hardest-ever-avengers-quiz): a villain's henchmen group, an alias used in a particular film, the first ship a character owned. Write our own questions; don't copy theirs.
    - Each deep-cut fact needs a reliable source (the film itself, an official wiki/fandom page backed by the source, the studio) noted in `review.questions`.
  - **General Knowledge: pub-quiz questions in the Good Weekend style** (Giulia, 14 Dec 2026: "These questions will get people going"). Every GK quiz has at least 15 questions in the style of Good Weekend's The Quiz (Instagram @goodweekendquiz; the weekly quiz in Good Weekend magazine): a clear, clever question on history, science, language and word origins, geography, art and books, Australia, and things in the news this year, worded so a smart guess is possible. Study their past quizzes for topics, mix and difficulty. You may build a question on a fact one of their questions used, but **write every question in our own words** and take no more than three facts from any one of their quizzes; never reuse their wording or a whole set (their quiz is their copyright, and YouTube copyright claims would hit the channel). Mark these questions `"style": "pub"` in quiz.json and note the sources in `review.questions`.
  - Question types from the 1M+ research: famous facts "everyone should know", with a picture people recognise on sight.
  - Each fact is checked against a reliable source; leave a question out if in doubt.
  - No trick wording, and no answers that are now out of date.
  - Movies: include well-known classics (for example Marvel, Pixar, Star Wars, Harry Potter) alongside others (Giulia, 10 Nov).
- **Thumbnail** (14 Dec 2026): from Quiz #25, A is 4 big pictures with a "50 QUESTIONS" badge and B is one big picture with a real question from the quiz on a white card (`config/youtube.json` `thumbnail_test`). Choose that question in `quiz.json` `thumbnail_question` (a question number): one that is instantly understood, under 10 words, makes people want to answer, and whose picture works as the big image; put that question's number first in `thumbnail_tiles`. Twelve small tiles were unreadable on a phone.
- **Title A** in the house style that is winning its tests: "How Well Do You REALLY Know <Topic>? <emoji> 50 <Topic> Trivia Questions | <Series> Quiz #NN" (Cartoons #14 A beat the "every dummy" B 57% to 43%; Giulia, 23 Nov: "refine the best performing titles … try different variations playing on this problem statement"). Score the final 2–3 with vidIQ `score_title` when credits allow.
- **Title B** is a *variation of that problem statement*, from `config/youtube.json` `title_variants` (the next unused one in `title_b_queue`), so each test teaches us which wording of "do you really know X?" works best. Record which variation each quiz used in `quiz.json` `title_b_variant`.
- **Click-through rules (1 Dec 2026; Giulia asked for changes to lift CTR towards 4%).** Measured in Studio over the 28 days to 30 Nov: long videos averaged 2.7% CTR; 70–85% of their impressions came from Suggested videos, so the thumbnail is judged next to whatever video it is suggested beside. Specific topics did best (Christmas #18 4.3%, Movies #12 4.1%, Disney #10 3.4%, 2000s #13 3.4%); broad ones did worst (Cartoons #14 1.6%, Music #15 1.7%, Pokémon #17 1.8%).
  - **Name a specific topic.** Give a broad category a specific angle people already search for: an era, franchise or season ("90s Cartoons", "2000s Pop Hits", "Christmas Movies"), not just "Cartoons" or "Music". In December, prefer seasonal topics.
  - **The heading says the topic.** `series` (the thumbnail heading) is the topic the title names, never a wider label: "Cartoon Quiz #14", not "TV Quiz #14".
  - **Pick the thumbnail tiles** in `quiz.json` `thumbnail_tiles`: 12 question numbers whose pictures are the most recognisable, on-topic ones (main characters, famous landmarks, the franchise's best-known objects), in order of how well they say the topic. No tiles with burned-in subtitles or captions, watermarks, or generic objects (calendars, mushrooms, arrows). Both A and B use the same tiles, so this doesn't affect a running test.
  - **Keyword first in Title A.** The topic word in the first 40 characters, title 50–70 characters where possible.
  - **No unsupported claims** in titles, hooks or descriptions: never "most people can't…" or "only 1% get…" without a source. A challenge is fine ("Try to score 40/50", "Can you pass?").
- **Thumbnail hook** (`thumbnail_tagline`) reads on from the heading as one sentence ("Disney Quiz #10 … Only REAL fans would know"). The defaults are in `config/youtube.json` `thumbnail_taglines`. See `docs/hooks-playbook.md`.
- **Tags** come from vidIQ keyword research for the topic (search volume and competition), not guesses. **If vidIQ has no credits** (Giulia, 23 Nov: "make sure you are adding relevant tags for now or use google tag search"), use free autocomplete instead: `https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=<topic> quiz` (YouTube suggestions) and the same without `ds=yt` (Google). Take the suggestions people actually type for the topic and quiz/trivia, 10–15 tags under 500 characters. Record the source and date in `tags_research`.
- **`gif_queries.json`**: a question and an answer search per question, plus `match` words.
  - Never use real people's faces: actors, celebrities, sports stars, politicians. Prefer animated characters, objects and scenes.
  - Hand-pick (`question_pick` / `answer_pick`) where the default search would show a real person.
  - Set `allow_branded: true` only for film or TV topics.
- **Category and topic** go in `quiz.json` as `"category"` (a rotation name) and `"topic"` (e.g. "Pokemon"). Quiz-only PRs may only touch the quiz's own folder, so the rotation history is `config/categories.json` `history` (quizzes up to #12) **plus** the `category`/`topic`/release of every `quizzes/*/quiz.json` and `upload.json` on main. Don't edit `config/categories.json` from the weekly task.

Commit `quiz.json` and `gif_queries.json` and push: **Find GIFs** runs automatically. Then check `gifs_selected.json`:
- Every question and answer has a picture.
- Nothing shows a real person or anything unsuitable (check titles and slugs, and the candidates' `match`).
- Clips under 2 seconds have become stills; that's expected.

Fix picks and push again if needed.

## 3. Build (one at a time)

`build-video.yml` allows **one running and one waiting** build per repository, and a newer waiting build cancels the older waiting one. Canva's sign-in is also single-use: a run that waited while another build renewed it would hold a stale copy. The build now spots that and queues itself again rather than using it, but don't rely on it.

So start a build only when **no** Build video run is in progress or queued:

```
gh api "repos/gigicolac/quiz-automation/actions/workflows/build-video.yml/runs?per_page=5" --jq '.workflow_runs[] | select(.status != "completed") | .id'
```

That must print nothing. Then start the build by committing `quizzes/quiz-NN/build.json`, a copy of the previous quiz's with the number changed (4K Canva slides, Chatterbox voice), and pushing. After a failure, start it again with `gh workflow run build-video.yml --ref claude/quiz-NN -f quiz=quiz-NN`.

A build takes about 3 hours. If one fails with "Canva token refresh failed … Run the Sign in workflow", the Canva sign-in is gone. Stop starting builds and start the Mac scheduled task "Quiz Studio steps on Giulia's Mac" now (fire it with the scheduled-task tools). It renews the sign-in in the browser on Giulia's Mac (docs/sign-in.md, "Renewing the Canva sign-in without Giulia") and restarts the failed build. Email Giulia (CC Shoma) only if that fails, for example because the Mac is off or Canva asks for a login.

## 4. Check, approve, merge (progress task)

When a build succeeds:
1. **Report:** download `build_report.json` from the build's draft release (`gh api .../releases`, tag `quiz-NN-preview-<run number>`). Check:
   - 50 `qNN` and 50 `aNN` segments plus the intro and outro
   - voice about -20 dB RMS, music about -36 dB, peak no higher than -0.3 dB
   - warnings are only minor timing notes (under 1 s) or "reused qNN's" buzzer notes. A bare "no buzzer found" means questions are missing their buzzer: rebuild.
2. **Frames:** extract frames straight from the release asset with ffmpeg. Get the asset URL with `curl -sS -o /dev/null -w '%{redirect_url}' -H "Authorization: Bearer $(gh auth token)" -H "Accept: application/octet-stream" https://api.github.com/repos/gigicolac/quiz-automation/releases/assets/<id>`, then run `ffmpeg -ss <s> -i "$url" -frames:v 1`. Use the segment start times in the report.
   - **What to look at:** the intro, a question and its answer, one more question near the middle, and the outro.
   - **What to check:** text fits its box, the GIF matches the question, there are no real people's faces and nothing unsuitable, and the video is 3840×2160.
   - **Every GIF, not just a sample.** On 10 Nov a sample looked fine, but a full check found 16 of Quiz #11's 100 GIFs and 12 of Quiz #12's showing real faces: memes, actors, a K-pop group, Stan Lee. One was also album-cover art. So also take three frames per `qNN`/`aNN` segment (start + 1 s, the middle, end − 1 s, at 640 px wide; a clip can start on a distant figure and end on a close-up face, as Quiz #11 Q42 did), crop the GIF box (about x 46–290, y 82–258 at that size), tile them into labelled sheets of 25 and look at all 100. If a frame looks out of place (for example the next question's slide during an answer), check that stretch with continuous decoding before acting: `ffmpeg -ss <a few seconds earlier> -t 20 -i "$url" -vf "fps=1,scale=320:-1,tile=10x2" -frames:v 1 seq.jpg`. Single-frame grabs over the network can land a couple of seconds off. Twice on 10 Nov they suggested a missing answer slide, but the video played correctly.
   - Faces seen from behind, tiny distant figures, crowds, masked or costumed characters and cartoons are fine. A clear human face is not.
   - **Fixing a pick:**
     - Giphy is blocked from the cloud shell. Choose from `gif_candidates.json`: prefer titles that say animation, cartoon or illustration, or name an object.
     - On Giulia's Mac, the built-in browser can show the candidates. Open giphy.com, then replace the page with a grid of the candidates' `still` images.
     - If every candidate is a person, change that row's query to an object (for example "speedometer", "megaphone", "oil can"). For film quizzes, add a word from the new query to the row's `match` list.
     - Push; Find GIFs runs again. Check the new picks, then rebuild.
3. **Thumbnails:** download `thumbnail-a.jpg` and `-b.jpg` from the same release and look at them.
   - The heading and hook are both full width and readable.
   - The fonts are Nunito Sans Bold and Tinos Italic.
   - The pictures are suitable.
4. **Approve:** record `review.video` in `quiz.json`, in the same format as quiz-10:
   - decision `approved`, by, date
   - **evidence:** run ID, the numbers above, and which frames you looked at
   - `source_commit`, `duration_s`, `release_tag`
5. **PR:** open a pull request for the branch. It must change files in `quizzes/quiz-NN/` only. Then:
   - run `python -m unittest discover -s tests`
   - **merge** under Giulia's standing authorisation (AGENTS.md), saying so in the PR description with the run and checks
   - **Merge one quiz at a time, in number order**, so the daily upload takes them in order: lowest number to the earliest slot.

If a build fails: read the failing step's log, fix what's within the quiz folder (a bad GIF pick, a too-long answer), and start it again once. Anything that needs a code or workflow change: fix it on its own branch and PR, merge main in, run the tests, and merge it under Giulia's standing authorisation for pipeline changes (AGENTS.md). Email her what changed. Then update the quiz branch from main and restart the build.

## 5. Upload, Shorts and emails (automatic)

- **Upload:** the daily upload at 8am Sydney takes the lowest-numbered approved quiz on main without an upload and schedules it in the next free slot. It does one quiz per day, so merge by Tuesday evening for all three to make that week's Thu/Sat/Sun slots. If a quiz will miss its slot, run `upload.yml` by hand on main with `mode=upload` and `publish_at=next` (or an exact US Eastern time).
- **Shorts:** made and uploaded by `shorts.yml` after the long video is scheduled.
- **Emails:** the daily email task tells Giulia and Shoma what was uploaded.

## 6. Weekly report (Monday)

Giulia wants a report every Monday covering:
- **Diagnose, then act** (Giulia, 14 Dec 2026: "Reporting on the data is one thing, but then analysing the data and suggesting areas for improvement is a piece missing … moving forward you must suggest areas for improvement and implement those changes"). For every KPI behind target:
  - **Find the cause with numbers.** For CTR, split the change into impressions (reach: is YouTube showing us less?) and clicks per impression (package: are fewer people choosing us?), for long videos and Shorts separately, by traffic source (Suggested, Browse, Search) and by video, against the week before. Name the cause the numbers support, and say what they don't show.
  - **Make the changes the same day** within the standing authorisations (config, titles, thumbnails, questions, topics, A/B tests), and list them in the report under "Changes made this week" with the PR or Studio change, what we expect to move, and when we'll know.
  - **Check last week's changes**: did each one move its number? Keep, change or drop it.
- **KPI table first** (23 Nov 2026): total subscribers, watch hours and click-through rate, each with the change against the previous week and the forecast target (config/targets.json, interpolated per week in `reports/channel-stats.json`), then a short summary of how we're tracking. If behind, what we'll change to hit target. Format in docs/mac-studio-task.md section 5.
- **Analytics** for the past week's videos and Shorts: views, impressions, click-through rate, average view duration and audience retention, and subscribers gained.
- **Every A/B result:** title and thumbnail. Say which won, by how much, and the next single change to test (colour, format, style, fonts or hook).
- **Difficulty and retention:** where viewers drop off, and whether the difficulty should change.
- **Tags:** re-checked against vidIQ when it has credits; otherwise YouTube autocomplete suggestions (section 1).
- **Open items** in `docs/weekly-report-notes.md`.

Test & Compare results and retention exist only in YouTube Studio, so the **Mac Studio task writes and sends the report** on its Monday run, after its Studio steps:
- **Subject:** "One More Quiz weekly report – <date>"
- **To and CC:** Giulia, with Shoma in CC

The Monday cloud task reads that email to decide the week's changes. If there's no report email by 1:30pm Monday (the Mac was off), the cloud task sends a shorter report itself using public numbers (YouTube Data API views, likes and comments, and vidIQ). It says that the Studio-only numbers follow when the Mac is on.

## Safety rails

- **Never** publish immediately, change visibility, or delete videos, releases or upload records.
- **Never** commit generated media, credentials or private audio.
- Don't mark anything approved without having actually checked it (AGENTS.md).
- If something is uncertain, and above all after an upload error, check YouTube before retrying. Don't upload twice.
- **Emails** go only to giuliacolaci97@gmail.com, with shoma.ike97@gmail.com in CC.
