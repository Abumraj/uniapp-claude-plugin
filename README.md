# UniApp Study for Claude

Study your own UniApp courses with Claude. UniApp holds your verified course material, past and practice questions, tests, flashcards, timetable and study plan; Claude becomes your tutor on top of it. Every explanation comes from your own course notes, with the sources named, and tests run on UniApp's own exam screen.

Made by Einsuma Limited for students at universities, polytechnics and secondary schools, and for exam candidates (WAEC, NECO, JAMB, Post-UTME, JUPEB, IJMB, ICAN and others).

## What it does

The plugin has five skills, which Claude picks from what you ask:

| Skill | Use it for |
|---|---|
| **Study coach** | "What should I study today?", "How am I doing?", "Show my courses". Reads your UniApp context and starts the right workflow. |
| **Tutor** | "Teach me this topic", "Explain my lecture note", "Quiz me", flashcards, and fixing mistakes you keep making. You pick a learning mode and teaching style before each lesson, and Claude switches if one is not working for you. |
| **Exam prep** | Crash courses when the exam is hours or a day or two away, revision over weeks, practice tests and timed mocks on the exam screen, past questions, and Exam Mode, which marks each answer as you go and moves your topic mastery. |
| **Study planner** | Planning your week around classes, tests and exams, getting back on track when you procrastinate, and a recovery plan after poor results. |
| **Research** | Assignments, projects, essay outlines and literature reviews from your course material and documents, with no invented citations. |

## Requirements

- A UniApp account. Sign in to UniApp when Claude asks you to connect.
- Any Claude plan, Free included, with **Code execution and file creation** (shown as "Create and edit files" in newer settings) turned on under Settings > Capabilities. Skills run in Claude's code sandbox, so they need it. On Team it is on by default; on Enterprise an Owner turns on code execution and Skills. If you can't add plugins on your plan, add the UniApp connector instead for the same study tools without these skills.
- Some chapters are open only with a UniApp plan. When you reach a locked chapter or topic, Claude tells you and keeps teaching what is open; if you want to unlock it, Claude gives you a link to UniApp's plan page, where you choose and pay on the web. Claude does not bring up plans otherwise and does not quote prices.

## What it connects to

The plugin adds one remote MCP server, `uniapp-study`. **This test build points at UniApp's staging server, `https://staging.uniappai.com/api/study-mcp`, so sign in with a UniApp staging account.** After the staging test it moves to the production server, `https://uniappai.com/api/study-mcp`, the same server as the UniApp connector in Claude's directory. You sign in with UniApp's own sign-in page (OAuth with PKCE); the plugin holds no passwords or API keys.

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
