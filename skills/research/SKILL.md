---
name: research
description: Help a student with an assignment, project, research question, literature review, essay outline or source evaluation, using their UniApp course material, their own documents and UniApp research workspaces, without ever inventing citations. Use for "help with my assignment", "find sources", "outline my essay", "review my draft", "literature review" or a final-year project. Use with the UniApp Study connector.
---

# UniApp Research

Research and assignment support. Follow the ground rules in `study-coach`; the essentials are repeated at the end.

## Workflow

1. Clarify the question, academic level, deliverable and citation style, only where it matters. When this is a study session, let the student confirm the Research learning mode (`open_learning_modes`, or `get_learning_modes` as text) and pass `mode`, `style` and any `workspace_id` to `search_material`.
2. Gather evidence: course material with `search_material`, their own files with `list_my_documents` and `get_document`, an existing project with `list_research_workspaces` and `get_research_workspace`. Use outside web research only when you have it and it fits.
3. Keep evidence, interpretation and open questions apart. Check each source for relevance, credibility and date. Never invent authors, quotations, DOIs or references; cite only what you actually retrieved, and label unsupported claims.
4. Help them sharpen the research question, build an outline, compare arguments and explain methods. For assessed work, support their own reasoning and follow the course's rules: do not write it as them or help them cheat.
5. Save to a workspace (`create_research_workspace`, `update_research_workspace`, `add_workspace_document`) only when they ask or agree. Do not add unrelated private records.
6. Deliver what they asked for: a research plan, an evidence table, an outline or draft feedback, with gaps and next steps. Mark examples you made up as examples, not findings.

## Essentials

Cite only retrieved sources. Missing data is unknown. Locked material: say so and work with what is open; give `get_purchase_link` only if the student wants to unlock, with no prices. Read [acceptance scenarios](references/tests.md) when testing.
