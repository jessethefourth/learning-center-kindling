---
id: lesson.ai_llm_basics.part1
topic: ai.llm_basics
part: 1
title: "How large language models work: tokens, prediction, context and failure modes"
est_minutes: 40
sources:
  - https://arxiv.org/abs/1706.03762
  - https://genai.owasp.org/llmrisk/llm01-prompt-injection/
---

## Learn
You already use AI tools well. This lesson explains what is happening underneath, so you can predict
when an answer will be good and when it will be confidently wrong.

### 1. Text becomes tokens
A model doesn't read letters or words. A **tokenizer** splits text into **tokens**: common words are
one token, rare words split into pieces, and spaces and punctuation count too. Each token is a number
in the model's vocabulary. Consequences:
- Limits and prices are counted in tokens, not words or characters.
- Spelling tasks ("how many r's in strawberry?") are hard, because the model sees chunks, not letters.

### 2. The model predicts the next token
A **large language model** (LLM) is a very large neural network trained on huge amounts of text to do
one thing: given the tokens so far, give a probability for every possible next token. To write a
reply, it picks a token, adds it to the text, and repeats. Everything (answers, code, summaries) is
built one token at a time.

The architecture behind modern LLMs is the **transformer** (introduced in the 2017 paper "Attention
Is All You Need"). Its key trick is **attention**: for each token, the model weighs which earlier
tokens matter most. In "the server lost its lease because it was off", attention helps "it" connect
to "server".

### 3. Training happens in stages
| Stage | What it does |
| --- | --- |
| **Pretraining** | Predict the next token over a vast amount of text. The model learns language, facts and patterns, frozen at a **knowledge cutoff** date. |
| **Fine-tuning** | Further training on examples of good conversations, so it follows instructions instead of just continuing text. |
| **Preference training** (e.g. RLHF, reinforcement learning from human feedback) | People or rules rate answers; the model is nudged toward helpful, honest, harmless ones. |

The model's "knowledge" is stored as billions of numbers (**parameters**, or weights), not as a
database you can look things up in. That's why it can't cite where a fact came from unless a tool
gives it a source.

### 4. The context window is working memory
Everything the model can "see" for one reply (system instructions, your conversation, pasted files,
tool results) must fit in its **context window**, measured in tokens. Outside it, the model knows only
what it learned in training. A new chat starts empty. Long contexts can also dilute attention: an
important line buried in the middle of a huge paste may get less weight.

### 5. Sampling: why answers vary
The model outputs probabilities; a **sampling** step picks the token. **Temperature** controls how
adventurous that pick is: low is focused and repeatable, high is more varied and creative. That's why
asking twice can give two different answers.

### Failure modes to expect
| Failure | Why it happens | Your defence |
| --- | --- | --- |
| **Hallucination** (fluent but false) | It predicts *plausible* text, not verified truth | Ask for sources, check them, use tools that search or run code |
| **Stale facts** | Knowledge stops at the cutoff | Give it current documents, or use search |
| **Arithmetic and counting slips** | Tokens, not digits or letters | Have it run code, or check yourself |
| **Sycophancy** (agreeing with you) | Training rewarded pleasing answers | Ask it to argue the other side; don't lead the question |
| **Prompt injection** | It can't reliably tell your instructions from instructions hidden in data | Treat pasted or fetched content as untrusted (ai.ai_security) |

**Analogy (kitchen):** an LLM is a cook who has tasted a million dishes but has no recipe book in the
kitchen. Ask for a classic and it's excellent. Ask for a specific restaurant's 2026 menu and it will
confidently invent something plausible. The context window is the ticket rail: only the tickets on
the rail get cooked, and a new shift starts with a bare rail.

## Example: the made-up port
You ask a chat model with no tools: "Which port does the management interface of [some niche
appliance] use?" It answers "TCP 8443" with confidence. Why that's risky:
1. 8443 is a *very common* alternative HTTPS port, so it's a high-probability token after
   "management interface ... port". Plausible is not the same as correct.
2. The product may have changed after the knowledge cutoff.
3. Nothing in the context window contained the vendor's documentation.
Better: paste the vendor's manual page into the chat and ask it to quote the line, or use a tool that
searches the web and shows its source. Now the answer is grounded in text in the context window, and
you can check the quote.

## Practice
1. Why does an LLM struggle to count letters in a word?
2. What does the model actually output at each step of writing a reply?
3. You chatted for an hour, then start a new chat. Does the model remember the first one? Why?
4. You want the same, repeatable classification for 200 log lines. Low or high temperature?
5. Which training stage gives the model most of its facts, and what's the limit of those facts?
6. A model gives a confident citation to a paper. What should you do before using it?

*Answers:* it sees tokens (chunks), not individual letters · a probability for each possible next token; one is sampled · no; each chat has its own context window, and the model's weights don't change from your chat (unless a product adds a separate memory feature that puts notes back into the context) · low · pretraining; facts stop at the knowledge cutoff · check that the paper exists and says what's claimed; citations can be hallucinated.

## Apply it
Run a 20-minute experiment with any AI tool you use:
1. Ask the same open question three times in fresh chats ("Suggest a name for my home lab") and note
   how answers vary (sampling).
2. Ask a question about something very recent (a news item from this week) with any web search
   turned off, if your tool lets you, and note whether it admits it doesn't know or guesses.
3. Ask it to count the letter "e" in a long sentence, then check by hand.
4. Paste a short man page (e.g. `man ss | head -60`) and ask a question about it. Compare with the
   answer you got without the paste.
Write one line per test on what it shows about tokens, sampling, cutoff or grounding.

## Bridges
ai.prompting_agents builds directly on this: good prompts manage the context window, and agents fix
the "no tools" weaknesses by letting the model search and run code. ai.ai_security covers prompt
injection and data leakage, and sec.appsec_owasp connects to OWASP's separate Top 10 list of risks
for LLM applications, where prompt injection is entry LLM01.

## Summary
- Text is split into tokens; limits and costs are in tokens.
- An LLM predicts the next token from probabilities, one token at a time, using a transformer with attention.
- Pretraining gives knowledge up to a cutoff; fine-tuning and preference training make it follow instructions.
- The context window is all it can see for a reply; a new chat starts empty.
- Expect hallucination, stale facts, counting slips, sycophancy and prompt injection, and ground answers in sources or tools.
