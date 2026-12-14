---
id: lesson.math_probability.part1
topic: math.probability
part: 1
title: "Chance, combined events and password guessing"
est_minutes: 35
---

## Learn
Probability puts a number on "how likely": 0 means impossible, 1 means certain, and 0.25 (25%) means
one time in four. Security is full of it: how likely is a guess to hit, a phishing email to be clicked,
two controls to fail together?

### The basic rule
When every outcome is equally likely:
**P(event) = favorable outcomes / total outcomes.** One guess at a 4-digit PIN: 1 / 10,000.

### Complement: "not"
P(not A) = 1 − P(A). If 2% of staff click a phishing link, 98% don't.

### AND for independent events: multiply
Events are **independent** if one doesn't change the odds of the other. Then
P(A and B) = P(A) × P(B). Two independent controls that each fail 10% of the time both fail
0.1 × 0.1 = 0.01 = 1% of the time. That's defense in depth in one line.

### OR: add, then remove the overlap
P(A or B) = P(A) + P(B) − P(A and B). Subtract the overlap so you don't count it twice. With the two
controls above: P(at least one fails) = 0.1 + 0.1 − 0.01 = 0.19.

### "At least one" over many tries
Adding small chances over many tries goes wrong (50 × 2% would be "100%"). Instead use the complement:
**P(at least one) = 1 − (1 − p)ⁿ.** If each of 50 employees independently clicks with p = 0.02:
1 − 0.98⁵⁰ ≈ 1 − 0.364 = **0.636**, about 64%. Small per-person risk becomes likely across a company.

### Keyspace: counting possible passwords
A password of length L drawn at random from N possible characters has **N^L** possibilities (the
keyspace; algebra part 2 exponents again).

| Password | Keyspace |
| --- | --- |
| 4-digit PIN | 10⁴ = 10,000 |
| 8 lowercase letters | 26⁸ ≈ 2.09 × 10¹¹ |
| 8 characters, upper + lower + digits (62) | 62⁸ ≈ 2.18 × 10¹⁴ |
| 8 characters from 94 printable symbols | 94⁸ ≈ 6.10 × 10¹⁵ |
| 4 random words from a 7,776-word list | 7,776⁴ ≈ 3.66 × 10¹⁵ |

Guessing at random, the chance of success with g guesses is g / keyspace, and on average a brute-force
attacker finds it after trying **half** the keyspace. Lockouts limit g, which is why a 4-digit phone PIN
is fine with a few tries allowed but hopeless against offline cracking.

**Big caveat:** these numbers assume truly random choices. People pick "Summer2026!", so attackers try
common words and patterns first. Real passwords are far weaker than their keyspace suggests, which is
why generated passwords and MFA matter.

**Analogy (banking):** a card's PIN is safe because the ATM keeps the card after a few wrong tries.
Lockout turns a 1-in-10,000 lottery into a few tickets only.

## Example: how long to exhaust an 8-character password?
Suppose an attacker stole a password hash and can test 10 billion (10¹⁰) guesses per second offline.
1. Keyspace for 8 characters from 94 symbols: 94⁸ ≈ 6.0957 × 10¹⁵.
2. Time to try everything: 6.0957 × 10¹⁵ / 10¹⁰ ≈ 609,570 seconds.
3. In days: 609,570 / 86,400 ≈ **7.1 days**, and on average half that, about 3.5 days.
4. Now 12 characters: 94¹² is 94⁴ ≈ 78 million times bigger, so roughly 1.5 million years.

Length beats complexity: each extra character multiplies the work by 94.

## Practice
1. An online form locks after 5 wrong tries. What is the chance a random attacker guesses a
   4-digit PIN before lockout?
2. Two independent backups each fail 5% of the time. Chance both fail?
3. Same backups: chance at least one fails?
4. A server has a 1% chance of a disk failure each month. Chance of at least one failure in 12 months
   (nearest percent)?
5. How many 6-digit PINs exist?
6. Doubling a password's length from 8 to 16 lowercase letters multiplies the keyspace by what?

*Answers:* 5 / 10,000 = 0.05% · 0.05 × 0.05 = 0.25% · 0.05 + 0.05 − 0.0025 = 9.75% · 1 − 0.99¹² ≈ 11% · 10⁶ = 1,000,000 · 26⁸ ≈ 2.09 × 10¹¹.

## Apply it
Open your password manager and look at its generator. Generate a 16-character random password and a
4-word passphrase, and compute the keyspace of each (N^L, where N is the character set size or word list
size). Then run `python3 -c "print(94**16 / 1e10 / 31_557_600)"` to see the years needed at 10 billion
guesses per second. Finally, check that your most important accounts use MFA, since no keyspace helps
if the password is phished.

## Bridges
Keyspace and lockouts are core to **sec.iam** and password attacks in **sec.threats_attacks**. Part 2
adds conditional probability and expected value, which drive alert triage in **sec.security_operations**,
fraud scoring in **fin.fraud_risk** and risk math in **sec.governance_risk**.

## Summary
- P = favorable / total; P(not A) = 1 − P(A).
- Independent AND: multiply. OR: add, then subtract the overlap.
- At least one in n tries: 1 − (1 − p)ⁿ, never n × p.
- Keyspace = N^L; average brute force needs half of it; length grows it fastest.
- Human-chosen passwords are much weaker than their keyspace.
