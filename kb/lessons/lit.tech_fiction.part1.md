---
id: lesson.lit_tech_fiction.part1
topic: lit.tech_fiction
part: 1
title: "Machines that outgrow their makers: from Frankenstein to 1984"
est_minutes: 35
sources:
  - https://www.gutenberg.org/ebooks/84
  - https://www.gutenberg.org/ebooks/72890
  - https://en.wikipedia.org/wiki/Frankenstein
  - https://en.wikipedia.org/wiki/The_Machine_Stops
  - https://en.wikipedia.org/wiki/R.U.R.
  - https://en.wikipedia.org/wiki/We_(novel)
  - https://en.wikipedia.org/wiki/Nineteen_Eighty-Four
---

## Learn
Long before computers, writers asked the questions security and AI people ask today: *Who controls
the system? What happens when it fails? Who is watching, and who answers for what was built?*
This part follows that thread through five works. Part 2 picks it up with cyberspace and AI minds.

### The timeline
| Year | Work | The question it asks |
| --- | --- | --- |
| 1818 | Mary Shelley, *Frankenstein; or, The Modern Prometheus* | What does a creator owe what it creates? |
| 1909 | E. M. Forster, "The Machine Stops" | What happens when everyone depends on one system nobody understands? |
| 1920 | Karel Čapek, *R.U.R.* (a play) | What happens when we build workers and treat them as things? |
| 1920–21 | Yevgeny Zamyatin, *We* (English 1924) | What does a society of total transparency and schedules cost? |
| 1949 | George Orwell, *Nineteen Eighty-Four* | What can a state do with constant surveillance and control of records? |

### Frankenstein (1818): the creator who walks away
Mary Shelley started the story during a ghost-story contest with Lord Byron and others in the cold
summer of 1816. Victor Frankenstein builds a living being and, horrified, **abandons it** the moment it
wakes. The creature (never given a name) learns language and longs for company, but is rejected
everywhere. In the public-domain 1818 text it says:

> "I was benevolent and good; misery made me a fiend."

The book isn't really about a monster. It's about **responsibility after launch**: Victor shipped
something powerful, then refused to maintain it or answer for it.

### "The Machine Stops" (1909): the single point of failure
Forster imagined people living alone in underground cells, each one's needs met by a worldwide
Machine. People talk by video, rarely travel, and treat the *Book of the Machine* like scripture.
When the system starts to glitch (the music develops odd sighs), complaints go to the "Committee of
the Mending Apparatus", which promises a fix soon. Nobody can fix it, because nobody understands the
whole Machine any more. Then it stops. One lecturer in the story even urges:

> "Beware of first-hand ideas!"

He means: prefer summaries of summaries over looking at things yourself. Written in 1909, it reads
like a warning about video calls, cloud dependency and second-hand information.

### R.U.R. (1920): the word "robot"
Čapek's play is about a factory that mass-produces artificial workers. It gave English the word
**robot** (Čapek credited his brother Josef with it), from the Czech *robota*, forced labor. The
robots eventually revolt. The question is less "can machines think?" than "what happens when a
society builds a class of beings purely to be used?"

### We (1920–21): life in a glass house
Zamyatin, a Russian engineer, wrote about the One State: people have numbers instead of names, live in
**glass apartments** so everyone can be watched, and follow a timetable down to the minute. The
narrator, a spaceship engineer, keeps a diary that slowly shows his doubts. The book was banned in the
Soviet Union and first appeared in English, in 1924. Orwell read it, and it influenced his own novel.

### Nineteen Eighty-Four (1949): surveillance plus rewriting the record
Orwell's novel is still under copyright in the United States, so here it is in our own words.
Winston Smith works at the Ministry of Truth, where his job is to **rewrite old newspaper articles** so
the record always matches the Party's current line; originals go down a "memory hole" to be burned.
Every home has a **telescreen**, a TV that also watches you. The Party's figurehead, Big Brother, may
not even exist. The Party is building **Newspeak**, a shrinking language meant to make rebellious
thoughts impossible to express. Words from the book, such as *Big Brother* and *doublethink*, entered
everyday English.

### The security lens
Read these books as threat models. The CIA triad you know from security maps onto them neatly:

| Triad | Where it shows up |
| --- | --- |
| **Confidentiality** lost | Telescreens and glass apartments: no private space at all |
| **Integrity** lost | The Ministry of Truth edits the record, and no one can check against an original |
| **Availability** lost | The Machine stops, and a whole civilization can't function |

**Analogy (IT support):** "The Machine Stops" is the help desk ticket that keeps getting closed as
"known issue, fix scheduled" until the whole environment goes down. Frankenstein is the developer who
pushes to production on Friday, then turns off their phone.

## Example: claim, evidence, analysis on "The Machine Stops"
Using the close-reading method from *Close reading*:
- **Claim:** Forster shows that dependence on a system you don't understand turns users into
  believers instead of operators.
- **Evidence:** people consult the Book of the Machine like a holy text; complaints are routed to a
  Committee of the Mending Apparatus that only promises a fix; a lecturer warns his audience to
  "Beware of first-hand ideas!"
- **Analysis:** Each detail moves knowledge further away from the user. Nobody inspects the Machine,
  they only report symptoms and wait. When the people who could have understood the system are gone,
  failure becomes total. In security terms: no documentation, no redundancy, no one with root access
  who knows what it does.

## Practice
1. Which work gave English the word "robot", and what does the Czech root mean?
2. In *Nineteen Eighty-Four*, which part of the CIA triad does the Ministry of Truth attack?
3. What happens to Victor Frankenstein's creation right after it comes to life, and why does that
   matter for the theme?
4. Put in order of first publication: *Nineteen Eighty-Four*, "The Machine Stops", *Frankenstein*,
   *R.U.R.*
5. In *We*, why are the apartments made of glass?
6. Which work's complaint system ("the Committee of the Mending Apparatus") is a good metaphor for
   alert fatigue and tickets closed without a fix?

*Answers:* *R.U.R.* (Karel Čapek); *robota* means forced labor · integrity (the historical record is altered and originals destroyed) · Victor abandons it; the book becomes about a maker's responsibility for what it builds · *Frankenstein* (1818), "The Machine Stops" (1909), *R.U.R.* (1920), *Nineteen Eighty-Four* (1949) · so every citizen can be watched at all times (total transparency as control) · "The Machine Stops".

## Apply it
"The Machine Stops" is public domain and free on Project Gutenberg (in *The Eternal Moment and Other
Stories*) and on Wikisource. Read its first section, "The Air-Ship" (about 20 minutes). Then write a
five-line **threat model of the Machine**, the way you would for a client network:
1. Asset (what everyone depends on),
2. Single points of failure,
3. Who can actually repair it,
4. Early warning signs the story shows,
5. One control that would have helped (for example, people trained to work without it).

## Bridges
This is the start of the bridge *The fiction that named cyberspace*: dystopian novels still frame
debates in AI ethics and policy (Kindling topic *AI ethics and policy*), and the CIA-triad reading
connects straight to *Threats and attacks* in security. Zamyatin also links forward to *Russian novels*:
he wrote in the same tradition as Dostoevsky, whose characters also argue about whether reason alone
should rule human life.

## Summary
- *Frankenstein* (1818): the creator abandons the creation; a story about responsibility after launch.
- "The Machine Stops" (1909): total dependence on one system nobody understands; availability fails.
- *R.U.R.* (1920) coined "robot", from *robota*, forced labor.
- *We* (1920–21) and *Nineteen Eighty-Four* (1949): surveillance (confidentiality) and rewriting the record (integrity).
- Read dystopias as threat models: ask what's protected, what fails and who answers for it.
