# UniApp Study for Claude

Study your own UniApp courses with Claude. UniApp holds your verified course material, past and practice questions, tests, flashcards, timetable and study plan; Claude becomes your tutor on top of it. Every explanation comes from your own course notes, with the sources named, and tests run on UniApp's own exam screen.

Made by Einsuma Limited for students at universities, polytechnics and secondary schools, and for exam candidates (WAEC, NECO, JAMB, Post-UTME, JUPEB, IJMB, ICAN and others).

## What it does

The plugin has twelve skills, which Claude picks from what you ask:

| Skill | Use it for |
|---|---|
| **Study coach** | "What should I study today?", "How am I doing?", "Show my courses". Reads your UniApp context and starts the right workflow. |
| **Tutor** | "Teach me this topic", "Explain my lecture note", "Quiz me", flashcards, and fixing mistakes you keep making. You pick a learning mode and teaching style before each lesson, and Claude switches if one is not working for you. |
| **Exam prep** | Crash courses when the exam is hours or a day or two away, revision over weeks, practice tests and timed mocks on the exam screen, past questions, and Exam Mode, which marks each answer as you go and moves your topic mastery. |
| **Study planner** | Planning your week around classes, tests and exams, getting back on track when you procrastinate, and a recovery plan after poor results. |
| **Research** | Assignments, projects, essay outlines and literature reviews from your course material and documents, with no invented citations. |
| **Lecture Companion** | Compare lecture notes with course material. |
| **Weakness Recovery** | Diagnose and retest a recurring error. |
| **Active Recall** | Review cards one at a time. |
| **Past Question Analyst** | Compare released papers with citations. |
| **Exam Simulator** | Resume or start a practice exam. |
| **Accountability Coach** | Check study commitments. |
| **Academic Performance Analyst** | Compare graded trends. |

## Requirements

- A UniApp account. Sign in to UniApp when Claude asks you to connect.
- Any Claude plan, Free included, with **Code execution and file creation** (shown as "Create and edit files" in newer settings) turned on under Settings > Capabilities. Skills run in Claude's code sandbox, so they need it. On Team it is on by default; on Enterprise an Owner turns on code execution and Skills. If you can't add plugins on your plan, add the UniApp connector instead for the same study tools without these skills.
- Locked chapters stay locked. The coach offers an accessible alternative.

## What it connects to

Production uses `uniapp-study@einsuma` and https://uniappai.com/api/study-mcp. Sign in through UniApp OAuth.

When a skill runs, Claude calls UniApp's study tools on that server to read and update your own study records: your courses and notes, questions and tests, flashcards, weak topics, study plan, learning-mode choices, and notes Claude keeps about how you like to learn (which you can see and delete in the app). The plugin sends nothing to any other service, runs no code on your computer and has no hooks or scripts. The server cannot reach your wallet or payments.

How UniApp handles this data: [privacy policy](https://einsuma.com/privacy#ai-assistants). How to connect and disconnect: [UniApp in Claude](https://uniappai.com/connect/claude).

## Install

In Claude, add UniApp Study from the plugin directory once it is listed.

In Claude Code, from the plugin's GitHub repository:

```
/plugin marketplace add Abumraj/uniapp-claude-plugin
/plugin install uniapp-study@einsuma
```

Then run `/mcp` and sign in to `uniapp-study`.

## Try it

- "I have GST 111 tomorrow and I haven't read anything."
- "Teach me chemical bonding."
- "Give me a timed CHM 101 mock."
- "Examine me on organic chemistry like WAEC, and update my mastery."
- "Plan my study for this week around my timetable."

## Support

Questions and problems: [einsuma.com/contact](https://einsuma.com/contact).

## License

MIT. See [LICENSE](LICENSE).

## Local previews and migration

Version 1.1.0 of the Claude plugin used staging under the production name. Before updating, disconnect that old connection, remove the old install and reconnect against the intended host. Never transfer staging records or tokens. Use a separate Claude profile for testers to avoid ambiguous skill selection.

Run `python -m unittest -v test_plugins` then `python build_plugins.py` from this checkout. These commands only produce local previews in `dist/`. Extract the Claude dev ZIP into a separate folder. Add that folder as a local marketplace and install `uniapp-study-dev@einsuma-dev`. Check the server name `uniapp-study-dev` and https://staging.uniappai.com/api/study-mcp before signing in with a test account. Never add the production checkout as the dev marketplace.

This repository supplies the shared skills for both assistants. Keep each skill ending identical to `workflows/continuity.md`. ChatGPT metadata lives in `packaging/chatgpt`. Session retry keys require the updated UniApp backend. Earlier servers support history checks only.

`scenarios.json` contains synthetic traces. To evaluate real runs, pass a scenario, observed skill name and redacted ordered events to `test_plugins.evaluate`. Record student confirmations as {"confirm":"tool_name"}, cancellations as {"cancel":true} and calls as {"tool":"tool_name"}. Manually review answer quality, account isolation and citations before any release. Automated checks do not run either model.
