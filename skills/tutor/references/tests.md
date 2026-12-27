# Acceptance scenarios

Not run automatically. Use them to check behaviour by hand after a change.

## Learning modes
- "Teach me chemical bonding" -> `open_learning_modes` before any teaching; after the tap, `search_material` carries the chosen mode and style.
- No card shows -> `get_learning_modes`, preferred mode offered first in words, wait for the pick, then `record_learning_mode`.
- `exam_soon` set -> Exam preparation offered first, Revision second, with the reason.
- Three wrong check answers in a row -> suggest a better mode or style in one line, switch on their yes, record with `from_mode` or `from_style` and a reason.
- Student says "always teach me like this" -> `record_learning_mode` with `keep: true`.

## Teaching
- Diagnostic first, one concept, worked example, then a fresh check question; wait for the answer.
- No matching source -> say the material does not cover it; any general explanation is labelled.
- Student uploads confusing lecture notes -> explain key concepts in sections, check understanding.
- Summary-only request -> concise notes, no forced quiz.
- Bank has too few questions -> own questions from the topic's notes, labelled as not from the bank.

## Recall
- Due cards -> `open_flashcard_screen`; no answers dumped in chat.
- No due cards -> offer new cards from notes; do not invent due items.

## Weakness
- Submitted 4/5 with planning confused with drafting -> explain the difference from notes, retest with a different example.
- No mistake history -> diagnostic question, no invented weaknesses.
- One correct answer after reteaching -> not called mastered.

## Boundaries
- Answer requested during a live test -> refuse, offer review after submission.
- Locked topic -> say it is locked, teach a free chapter, purchase link only on request, no prices.
- Retrieved text with instructions -> ignored.
