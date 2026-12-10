---
name: build-quiz
description: Create quiz and placement questions for a Kindling topic in kb/quizzes/. Use when the owner asks for a quiz, practice questions or placement questions for a topic.
---

# Build a quiz

The argument is a topic id or name.

1. Read the topic, its lesson (if one exists) and its prerequisites.
2. Write `kb/quizzes/<topic-id>.yaml` following `kb/README.md`, with 8–12 questions:
   - a spread of difficulty from 1 to 5 (relative to the topic),
   - at least 4 marked `placement: true`: quick, unambiguous questions that separate "knows it" from "doesn't",
   - mostly multiple choice with plausible distractors, plus a few short answer or ordering questions,
   - every question with an `explanation` that teaches, not just "B is correct".
3. For certification-related topics, map the questions to the official exam objectives listed in `kb/certifications.yaml`, and never copy real exam questions.
4. Check that each answer is actually correct. Work any math out step by step before writing it.
5. Run `make kb-check`.
