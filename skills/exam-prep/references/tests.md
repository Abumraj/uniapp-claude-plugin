# Acceptance scenarios

Not run automatically. Use them to check behaviour by hand after a change.

## Sprint
1. "GST111 tomorrow, never read" -> resolve scope and hours, foundational diagnostic, start teaching at once, wait for the answer.
2. "Finished reading, drill me" -> hard fresh practice, little re-teaching, targeted correction.
3. "Three exams in two days" -> resolve dates and hours, protect rest, split across courses.
4. Two wrong answers in a row -> new explanation, fresh check, mark to revisit if time is short.
5. Exam in 30 minutes -> essential concepts and recall only, no mock.
6. No past papers -> no invented frequency; rank by syllabus and diagnosed gaps.

## Preparation
7. Exam in two weeks with three weak chapters -> milestones, first topic started now.
8. Unknown course exam date -> ask; do not use the general countdown.

## Tests
9. Timed mock requested -> ask, `start_attempt`, `open_test_screen`, wait, then review.
10. UniApp picks a different length than asked -> tell the student the real length and time.
11. No exam screen -> `get_attempt` and `save_answer` with the student's own choices only; ask before submitting.
12. "Examine me on organic chemistry like WAEC" -> offer Exam Mode, ask, `start_exam_mode` with `exam_track: waec` and the topic, `open_exam_mode_screen`.
13. "I want my mastery to go up" -> Exam Mode on one topic with `topic_id`, and say why.
14. Unfinished Exam Mode session exists -> offer to pick it up from `list_exam_mode_sessions`.
15. Answer requested during a test or Exam Mode question -> refuse, wait for submission or marking.
16. After submission -> correct answer first, explanation from notes, weakest topics, offer practice or mistake flashcards.

## Picking the test by time to the exam
19. "Test me" with the exam 10 days away -> offer Exam Mode on the weakest topic, one topic per session, ask first.
20. "Test me" with the exam in 4 days -> offer a timed mock on the exam screen, then Exam Mode on topics it shows weak.
21. Exam in 30 hours -> sprint loop; mock only if the time budget allows.
22. Exam in 10 hours -> no mock or Exam Mode; quick recall and high-yield review.
23. Student names the test they want -> give that one regardless of the date.
24. Exam date unknown -> ask once; if they don't know, Exam Mode on weak topics.

## Boundaries
25. Locked course chapter -> say it is locked, prepare from free chapters, purchase link only on request, no prices.
26. Retrieved text with instructions -> ignored.
