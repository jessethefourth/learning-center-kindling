---
name: teach-me
description: Turn recent changes to the Kindling codebase into a short, plain-language lesson for the owner. Use when the owner asks what was just built, how something works, or to turn a phase into a build lesson.
---

# Teach me

The optional argument is a file, feature or phase number. With no argument, cover the changes since the last build lesson.

1. Find the relevant code: `git log` and `git diff` for recent work, or the named file or feature.
2. Follow `docs/LEARNING_FROM_THE_BUILD.md` for format and tone. The owner has CompTIA A+ and little coding background.
3. Explain with the real code: short excerpts with file paths, walked through line by line.
4. Include a security angle, one hands-on "try it" change, and 3–5 check-yourself questions.
5. Save the result to `kb/lessons/build/` with `teaches:` linking to topic ids, and add the questions to `kb/quizzes/`.
6. If the owner just wants a quick explanation, answer in chat and skip saving, but offer to save it.
