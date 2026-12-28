# Notes for the weekly report

The Monday run reads this file and covers each open item in the report emailed to Giulia and Shoma. Tick items off (move them to "Done") once reported.

## Open
- **Fandom difficulty trial (from 16 Nov 2026).** Every quiz is now medium, with 5 easy openers and the hardest questions last. Compare the share of viewers still watching at Q3, Q10, halfway and the end with Quiz #9 (medium, 65% / 50% / 33% / 20%) and Quiz #10 (Disney, hard, 40% / 30% / ~25% / 15%). Recommend keeping or changing it.
- **Thumbnail tests on every quiz, always** (Giulia, 16 Nov 2026). Report every running test: which variant leads on watch-time share, how long is left, and what will be tested next. Say which videos have no thumbnail test and why.
- **A/B results in context.** Watch-time share compares A and B on the same video; a share far from 50% means one variant clearly beat the other. Report it next to each video's click-through rate and average view duration, which are the numbers we're trying to raise (Quiz #9: 2.8% CTR and 5:52 average viewing on 16 Nov).
- **Pins.** Check pins on the public watch page (docs/mac-studio-task.md, section 3 step 4).
- **Competitor research.** Note which 1M+ patterns this week's quizzes used (docs/competitor-research.md) and how they performed.
- **Tags.** Each week, check tags for every new quiz: vidIQ while it has credits, otherwise YouTube autocomplete (Giulia, 23 Nov: "use google tag search (free tool)").
- **Quiz #9 thumbnail test (started 23 Nov 2026).** Thumbnail only, three hook lines on the same design: the live "Everyone should know", "Can you get 50/50?" (thumbnail A) and "Can you score 40+?" (thumbnail B). Report the watch-time shares when it finishes; the winning hook style goes into config/youtube.json `thumbnail_test`.
- **Shorts outage 17–23 Nov.** The daily Shorts run failed every day from 17 Nov (Pillow wouldn't install on the runner's new Python), so Quiz #13, #14 and #15 got no Shorts. Fixed 23 Nov (PR 47); the backlog goes out one quiz per day. Read last week's Shorts engagement with that in mind, and compare the new format (one movie Short + one featured-quiz Short per quiz, a score question on the end card, replies to every comment) from next week.
- **Score-check cards.** Once the first video with score-check cards is live, compare the share still watching at Q10, Q20 and Q30 with earlier quizzes, and average view duration against the 6-minute goal.
- **CTR plan (from 1 Dec 2026).** Report long-video CTR as its own KPI row (channel CTR includes Shorts at about 0.5%). Baseline, 28 days to 30 Nov: long videos 2.7%; specific topics 3.4–4.3%, broad ones 1.6–1.8%. Each week say whether quizzes written under the new rules (specific topic, heading names the topic, hand-picked `thumbnail_tiles`) are above or below that baseline, and how many impressions each had (under about 1,000 impressions a CTR can easily be a point out either way). Title B now includes the formula test "Can You Pass This X Quiz?"; report it like the other title tests.

## Open (added 7 Dec 2026)
- **'50 QUESTIONS' grid thumbnail test (from 7 Dec).** Thumbnail B is now the big '50 QUESTIONS' badge + 4-picture grid with the quiz's own hook (config/youtube.json `thumbnail_test`), from Quiz #22 on, and on #11, #12, #15 and #16 once their new B thumbnails are on the `thumbnails` release. Report the watch-time shares as each test finishes.
- **Category re-rank 7 Dec.** Music moved above Fandom in `performance_rank` (similar first-week views, much longer viewing). This week: GK #22, Music #23 (Movie Songs), Pop Culture #24 (90s). Say how Music and Pop Culture do against Fandom.

## Open (added 14 Dec 2026)
- **This week's quizzes (14 Dec run):** GK #25 (food-and-drink picture run), TV #26 SpongeBob, Pop Culture #27 The 2010s. All three use title B 'You Don't REALLY Know {series} Until You Pass This Quiz' (next in `title_b_queue`). Report their CTR against the 2.7% long-video baseline once each has about 1,000 impressions, and say whether an animated fandom (#26) does better in Suggested than #21 The Simpsons (0.7%).
- **Idle A/B tests (from the 14 Dec report):** #9, #17, #18 and #20 have no test running because their grid B thumbnails aren't on the `thumbnails` release yet. Not done by the 14 Dec weekly run; still to do.

## Open (added 21 Dec 2026)
- **This week's quizzes (21 Dec run):** GK #29 (dinosaurs-and-prehistoric-life picture run), Pop Culture #30 The 80s, TV #31 Stranger Things. All three use title B 'Can You Pass This {series} Quiz?' (last in `title_b_queue`). From 21 Dec the Studio Test & Compare uses each quiz's own `title_b_variant` (PR 70); before that every quiz's title B was 'Think You REALLY Know X? Prove It', so earlier title-variation results only tell us about that one wording. Report their CTR against the 2.7% baseline once each has about 1,000 impressions.
- **Category re-rank 21 Dec:** Pop Culture 1st, Music 2nd, TV 3rd (was TV, Pop Culture, Music). Say whether TV #31 (live-action fandom) does better in Suggested than the animated #26 SpongeBob (1.2%).
- **Single-question thumbnail test** (21 Dec report's recommendation) needs the `hero` layout in PR 64, which is still waiting for Giulia. Until it's merged, B stays the '50 QUESTIONS' grid.
- **Quiz #28 upload:** the daily upload failed on 20 and 21 Dec (title over 100 characters; fixed in PR 69), then the hand-run upload stopped at the playlist step (409; fixed in PR 70). Say whether it went out in its Thu 24 Dec slot.

## Open (added 28 Dec 2026)
- **This week's quizzes (28 Dec run):** GK #32 (ocean and sea life picture run), Pop Culture #33 Video Games, Music #34 2000s Music. `title_b_queue` had run out, so all three start the queue again with 'Think You REALLY Know {series}? Prove It in {count} Questions' (now tested with each quiz's own title B in Studio, PR 70). Report their CTR against the 2.7% baseline once each has about 1,000 impressions.
- **Category re-rank 28 Dec:** TV 1st, Pop Culture 2nd, Music 3rd (#26 SpongeBob had the most first-week views and impressions). Say whether #33 Video Games (animated characters, like #26) holds viewers better than #26's 13% average viewed.
- **Slots:** #28 took the Thu 24 Dec slot after its upload failures, so the queue runs one slot later: #31 Thu 31 Dec, #32 Sat 2 Jan, #33 Sun 3 Jan, #34 Thu 7 Jan.

## Done
- Quiz #16 hook test (27 Nov–3 Dec): A 'Everyone should know this' 49% vs B 'Can you score 40+?' 51%, a draw; A kept. Reported 7 Dec; the next test is the '50 QUESTIONS' grid.
- Quiz #9 title test, final (ended 16 Nov): B "50 questions every dummy should know" 56.2% vs A 43.8% watch-time share; YouTube reported "They all performed well" and kept A. Reported 23 Nov.
- Quiz #10 difficulty and retention: reported 16 Nov (40% left at Q3 vs 65% for #9). Giulia agreed to trial medium (16 Nov).
- Quiz #9 title and thumbnail test: B ("every dummy should know") led 59% to 41% on 16 Nov; the pattern is now title B for new quizzes.
- Quiz #10 thumbnail swap: no "before" click-through rate to compare (swapped before release).
