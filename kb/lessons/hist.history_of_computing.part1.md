---
id: lesson.hist_history_of_computing.part1
topic: hist.history_of_computing
part: 1
title: "From punched cards to packets: a short history of computing and the internet"
est_minutes: 35
sources:
  - https://computerhistory.org/blog/the-analytical-engine-28-plans-and-counting/
  - https://www.census.gov/about/history/bureau-history/census-innovations/technology/hollerith-machine.html
  - https://www.computerhistory.org/revolution/punched-cards/2/2
  - https://www.seas.upenn.edu/about/history-heritage/eniac/
  - https://almanac.upenn.edu/articles/75th-anniversary-of-the-electronic-numerical-integrator-and-computer-eniac
  - https://www.computerhistory.org/siliconengine/invention-of-the-point-contact-transistor/
  - https://www.internetsociety.org/internet/history-internet/brief-history-internet/
  - https://www.lk.cs.ucla.edu/internet_first_words.html
  - https://home.cern/science/computing/the-birth-of-the-web/short-history-web/
---

## Learn
You already know how a PC works from A+. This lesson is the "how did we get here" story, told in five
scenes, ending with the network you are studying for Network+.

### Scene 1: the engine that was never finished (1830s–1840s)
**Charles Babbage**, an English mathematician, designed mechanical calculating machines: the Difference
Engine, then the far more ambitious **Analytical Engine**, which had the parts of a modern computer on
paper: a "store" (memory), a "mill" (processor) and instructions on punched cards. It was never built in
his lifetime. In **1843** **Ada Lovelace** translated an article about it and added her own "Notes", three
times longer than the article, including a step-by-step method for the engine to compute a series of
numbers. Many historians call it the first published computer program. She also saw that such a machine
could work on symbols, not just numbers.

### Scene 2: the census that needed a machine (1890)
The US Census was drowning in paper. **Herman Hollerith** won a competition to speed up the **1890 census**
with **punched cards** read by an electrical **tabulator**: each hole closed a circuit and advanced a
counter dial. Clerks punched the cards, and machines counted them far faster than people could. Hollerith's
company later became part of **IBM**, and punched cards ran business data processing for decades.

### Scene 3: ENIAC, in Philadelphia (1946)
During World War II the US Army needed artillery tables computed faster. At the **University of
Pennsylvania's Moore School** in Philadelphia, **John Mauchly** and **J. Presper Eckert** built **ENIAC**,
usually called the first general-purpose electronic digital computer. It was unveiled in **February 1946**.
It filled a room, used thousands of vacuum tubes, and was "programmed" by setting switches and plugging
cables. Six women did that programming: **Kathleen Antonelli, Jean Bartik, Betty Holberton, Marlyn
Meltzer, Frances Spence and Ruth Teitelbaum**. Four of ENIAC's panels are still on display at Penn, a
trip you can make from anywhere in Pennsylvania.

### Scene 4: the transistor shrinks everything (1947 onward)
Vacuum tubes were hot, big and burned out. In **December 1947** at **Bell Labs** in New Jersey, John
Bardeen and Walter Brattain, in William Shockley's group, built the first **transistor**, a solid-state
switch and amplifier. The three shared the 1956 Nobel Prize in physics. Transistors, then integrated
circuits holding many transistors on one chip, made computers smaller, cheaper and more reliable decade
after decade. The CPU you replaced in A+ labs holds billions of them.

### Scene 5: the network (1969–1993)
- **The idea:** instead of tying up a whole phone circuit, cut data into small **packets** that travel
  independently and are reassembled at the end (**packet switching**). Leonard Kleinrock, Paul Baran
  (RAND) and Donald Davies (UK National Physical Laboratory, who gave us the word "packet") developed it.
- **ARPANET:** funded by the US Defense Department's research agency, ARPA. In September 1969 the first
  packet switch, called an **IMP**, was installed at **UCLA**. On **29 October 1969** UCLA tried to log in
  to a computer at **SRI** in California. The system crashed after two letters, so the first message ever
  sent was **"lo"**.
- **Email:** in **1972** Ray Tomlinson at BBN wrote the basic programs to send and read email between
  machines.
- **TCP/IP:** ARPANET's first protocol (NCP) assumed one network. Bob Kahn and Vint Cerf designed
  **TCP/IP** to join many different networks into an "internet", published in **1974**. On **1 January
  1983** ARPANET switched every host from NCP to TCP/IP at once, a "flag day" cutover.
- **The web:** in **March 1989** Tim Berners-Lee, at the physics lab **CERN** in Switzerland, proposed a
  hypertext system. By late 1990 the first web server and browser ran at CERN, and on **30 April 1993**
  CERN put the web software in the public domain, so anyone could build on it for free.

**Analogy (IT support):** the internet is the web's "hardware", the web is one application on top. Email,
SSH and DNS all run on the internet without being the web, the same way a help desk ticketing app runs
on the network but is not the network.

## Example: one web request, through history
When you type `http://info.cern.ch` (CERN keeps a copy of the first website there):
1. Your keystrokes are handled by billions of **transistors** (1947) in a stored-program computer, the
   design that came out of the ENIAC team's work.
2. DNS turns the name into an address, and your request is split into **packets** (Kleinrock, Baran, Davies).
3. **TCP/IP** (Cerf and Kahn, 1974; ARPANET's 1983 flag day) gets the packets across many separate networks.
4. **HTTP** and **HTML** (Berners-Lee, 1989–1990) define the page that comes back.

Every layer you'll learn in the OSI model for Network+ has a birthday and a story.

## Practice
1. What did Ada Lovelace publish in 1843, and why does it matter?
2. Which event in 1890 made punched-card tabulating famous, and which company did Hollerith's business become part of?
3. Where was ENIAC built, and who programmed it?
4. What did the transistor replace?
5. What were the first two letters sent over ARPANET, and why only two?
6. What happened on 1 January 1983?

*Answers:* her Notes on Babbage's Analytical Engine, with a method many historians call the first computer program · the 1890 US census; IBM · the Moore School at the University of Pennsylvania, Philadelphia; six women (Antonelli, Bartik, Holberton, Meltzer, Spence, Teitelbaum) · the vacuum tube · "lo", because the system crashed during "login" · ARPANET switched every host from NCP to TCP/IP at once (flag day).

## Apply it
Visit history from your terminal. Run:

```bash
curl -sI http://info.cern.ch | head -n 5     # headers from CERN's copy of the first website
tracepath -n info.cern.ch                    # the packet-switched path from your house to CERN
```

Then open http://info.cern.ch in a browser and click "Browse the first website". Count the hops in the
`tracepath` output (each line is a router passing your packets along) and write one sentence on how
Baran's or Davies's idea of independent packets shows up in what you see. If `tracepath` isn't installed,
run it through `nix-shell -p iputils`.

## Bridges
ARPANET's packet switching and TCP/IP are exactly what the OSI and TCP/IP models describe for Network+,
so this is the backstory of the networking path. The next history topic, the Cold War and technology,
explains why the military paid for all of it.

## Summary
- Babbage designed the Analytical Engine; Lovelace's 1843 Notes are often called the first program.
- Hollerith's punched-card tabulators ran the 1890 census; his business became part of IBM.
- ENIAC (Penn, unveiled February 1946) was the first general-purpose electronic computer, programmed by six women; the transistor (Bell Labs, 1947) shrank everything after it.
- ARPANET sent "lo" on 29 October 1969; TCP/IP (1974) became ARPANET's protocol on 1 January 1983; the web was proposed at CERN in 1989 and made public domain in 1993.
