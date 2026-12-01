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

## Done
- Quiz #9 title test, final (ended 16 Nov): B "50 questions every dummy should know" 56.2% vs A 43.8% watch-time share; YouTube reported "They all performed well" and kept A. Reported 23 Nov.
- Quiz #10 difficulty and retention: reported 16 Nov (40% left at Q3 vs 65% for #9). Giulia agreed to trial medium (16 Nov).
- Quiz #9 title and thumbnail test: B ("every dummy should know") led 59% to 41% on 16 Nov; the pattern is now title B for new quizzes.
- Quiz #10 thumbnail swap: no "before" click-through rate to compare (swapped before release).
