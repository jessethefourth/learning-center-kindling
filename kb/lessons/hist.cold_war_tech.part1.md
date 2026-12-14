---
id: lesson.hist_cold_war_tech.part1
topic: hist.cold_war_tech
part: 1
title: "The Cold War and technology: satellites, packets, hotlines and secrets"
est_minutes: 35
sources:
  - https://www.nasa.gov/history/sputnik/sputorig.html
  - https://www.darpa.mil/about/innovation-timeline/sputnik-surprise
  - https://www.nasa.gov/history/65-years-ago-the-national-aeronautics-and-space-act-of-1958-creates-nasa
  - https://www.rand.org/about/history/baran.html
  - https://www.rand.org/pubs/research_memoranda/RM3420.html
  - https://www.internetsociety.org/internet/history-internet/brief-history-internet/
  - https://avalon.law.yale.edu/20th_century/sov003.asp
  - https://www.smithsonianmag.com/history/there-never-was-such-a-thing-as-a-red-phone-in-the-white-house-1129598/
  - https://www.osti.gov/opennet/manhattan-project-history/Events/1945-present/venona.htm
  - https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub46.pdf
  - https://www.acm.org/media-center/2016/march/turing-award-2015
  - https://www.lrb.co.uk/v12/n08/sam-sifton/hunt-the-hacker
---

## Learn
From the late 1940s to 1991, the United States and the Soviet Union competed without fighting each
other directly. That rivalry paid for much of the technology you work with: satellites, the network that
became the internet, and modern cryptography. It also produced the first "cyber" spy cases. You know the
security side well; this lesson gives it a history.

### Story 1: the beep that started a race (1957–1958)
On **4 October 1957** the Soviet Union launched **Sputnik 1**, a 23-inch, 184-pound metal ball that circled
the Earth beeping a radio signal anyone with a receiver could hear. Americans were shocked: a rocket that
could put a satellite in orbit could also carry a warhead.

The US response built institutions that still exist:
- **7 February 1958:** the Defense Department created **ARPA**, the Advanced Research Projects Agency
  (later DARPA), to make sure the US was never surprised by technology again.
- **29 July 1958:** President Eisenhower signed the act creating **NASA**, which opened on **1 October 1958**.

### Story 2: a network that survives, and a myth (1964–1969)
At the RAND Corporation, **Paul Baran** studied a frightening question: how could the military keep
communicating after a nuclear attack destroyed parts of the phone system? His answer, published as *On
Distributed Communications* (1964), was a **distributed mesh** of many nodes, with messages cut into
blocks that each find their own way around damage. That is the core of **packet switching**.

Popular history often says "ARPANET was built to survive a nuclear war". The Internet Society's history,
written by people who built it, says that was **never true of ARPANET**: ARPA funded it so expensive
research computers could be **shared** across universities. Baran's survivability work was a separate
study, though its ideas did shape the internet's robustness later.

**Lesson for your security career:** that's a good example of checking primary sources. A widely
repeated story can be wrong, just like a widely shared indicator of compromise.

### Story 3: the hotline was a teletype (1963)
During the **Cuban Missile Crisis** of October 1962, messages between Washington and Moscow had to travel
through slow diplomatic channels. Afterwards, on **20 June 1963**, the two sides signed an agreement to
set up a direct link, which went live on **30 August 1963**. It was not a red telephone but **teletype
machines** sending text. Text avoids
mis-hearing and gives time to translate carefully: a design choice you'll recognise in incident response,
where written communications beat hurried phone calls.

### Story 4: secrets and broken keys
- **Venona:** from 1943, US Army codebreakers worked on Soviet intelligence messages encrypted with
  **one-time pads**, in theory unbreakable. But the Soviets had **reused some pad pages**. That one
  operational mistake let analysts read parts of thousands of messages and identify Soviet spies,
  including inside the Manhattan Project. The cipher was perfect; the key management wasn't.
- **DES (1977):** the US government published the **Data Encryption Standard** (FIPS 46) in January 1977,
  designed by IBM and reviewed by the **NSA**. Critics including Whitfield Diffie and Martin Hellman argued
  its 56-bit key was too short; later hardware proved them right.
- **Public-key cryptography (1976):** Diffie and Hellman's paper *New Directions in Cryptography* showed
  how two strangers can agree on a secret over a public channel. The NSA tried to limit the spread of
  their research, but the idea won. It protects every HTTPS session you open, and earned them the 2015
  Turing Award.

### Story 5: a 75-cent mystery (1986)
At Lawrence Berkeley Laboratory in **1986**, astronomer-turned-system-administrator **Clifford Stoll**
was asked to explain a **75-cent** error in the computer accounting. He traced it to an intruder using
the lab as a stepping stone into US military computers. Stoll logged everything, set up fake files as
bait, and the trail led to hackers in West Germany selling information to the Soviet **KGB**. His book
*The Cuckoo's Egg* (1989) is one of the first accounts of what we'd now call threat hunting.

## Example: Venona's mistake in one line of Python
A one-time pad XORs each byte of the message with a random key byte. If two messages use the **same**
key, XORing the two ciphertexts cancels the key out:

```python
import os
key = os.urandom(6)                                  # the "pad", wrongly used twice
m1, m2 = b"ATTACK", b"RETIRE"
c1 = bytes(a ^ k for a, k in zip(m1, key))           # ciphertext 1
c2 = bytes(a ^ k for a, k in zip(m2, key))           # ciphertext 2
mixed = bytes(a ^ b for a, b in zip(c1, c2))
print(mixed == bytes(a ^ b for a, b in zip(m1, m2)))  # True: the key has cancelled out
```

In words: `c1 = m1 XOR key`, `c2 = m2 XOR key`, so `c1 XOR c2 = m1 XOR m2`. The key is gone,
and the attacker is left with two plaintexts mixed together, which language patterns can pull apart.
That is exactly what the Venona analysts exploited, and it is the same reason modern protocols must
never reuse a nonce with the same key.

## Practice
1. What did the US create in February 1958 in response to Sputnik?
2. What problem was Paul Baran trying to solve at RAND?
3. Was ARPANET built to survive a nuclear war? What was its actual purpose?
4. Why was the 1963 hotline a teletype rather than a phone?
5. What mistake made Venona possible?
6. What did Diffie and Hellman's 1976 paper make possible?

*Answers:* ARPA (later DARPA) · keeping military communications working after a nuclear attack damaged parts of the network · no, according to the Internet Society; it was built to share research computers · written text avoids mishearing and allows careful translation · the Soviets reused one-time pad pages · two parties agreeing a shared secret over a public channel (public-key cryptography).

## Apply it
Do a Diffie-Hellman key agreement yourself with OpenSSL (modern X25519 keys) in a scratch folder:

```bash
openssl genpkey -algorithm X25519 -out alice.pem
openssl genpkey -algorithm X25519 -out bob.pem
openssl pkey -in alice.pem -pubout -out alice.pub
openssl pkey -in bob.pem -pubout -out bob.pub
openssl pkeyutl -derive -inkey alice.pem -peerkey bob.pub | xxd -p
openssl pkeyutl -derive -inkey bob.pem -peerkey alice.pub | xxd -p
```

The two hex strings match: Alice and Bob reached the same secret while only exchanging the public
`.pub` files. Write one sentence explaining why an eavesdropper who copies both `.pub` files still can't
compute it, then delete the folder. If `openssl` or `xxd` isn't installed, start a
temporary shell with `nix-shell -p openssl unixtools.xxd` first.

## Bridges
This lesson continues the history of computing and feeds straight into security: Diffie-Hellman and key
management are core Security+ cryptography topics, and Stoll's hunt is an early incident response case
study. Cold War fears also shaped the dystopian fiction in tech-and-society novels.

## Summary
- Sputnik (4 October 1957) led to ARPA (7 February 1958) and NASA (opened 1 October 1958).
- Baran's RAND work (1964) on survivable networks helped create packet switching, but ARPANET itself was built to share research computers, not to survive nuclear war.
- The 1963 hotline was a teletype link, chosen for clear written messages.
- Venona broke Soviet one-time pads because keys were reused; DES (1977) and public-key cryptography (Diffie-Hellman, 1976) brought cryptography into public view.
- Stoll's 1986 hunt from a 75-cent accounting error to KGB-linked hackers is an early incident response story.
