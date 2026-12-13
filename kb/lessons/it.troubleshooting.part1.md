---
id: lesson.it_troubleshooting.part1
topic: it.troubleshooting
part: 1
title: "Troubleshooting like a pro: the method, root cause and the ticket"
est_minutes: 35
sources:
  - https://www.comptia.org/en/blog/use-a-troubleshooting-methodology-for-more-efficient-it-support/
---

## Learn
You already know the CompTIA method from A+. This part turns it from an exam list into a habit, adds
the tools help desks use to find the *real* cause, and shows how it carries straight into Network+.

### The method (CompTIA's seven steps)
1. **Identify the problem.** Ask the user, list the symptoms, find out **what changed**, reproduce it,
   and back up data before you touch anything.
2. **Establish a theory of probable cause.** Question the obvious (plugged in? right account?).
   Research the error message.
3. **Test the theory.** Confirmed: plan the fix. Not confirmed: new theory, or escalate.
4. **Establish a plan of action** and identify potential effects (who else is affected, is there a
   change window?).
5. **Implement the solution or escalate.**
6. **Verify full system functionality** and add preventive measures.
7. **Document** findings, actions, outcomes and lessons learned.

The two steps people skip are **"what changed?"** (most outages follow a change: an update, a new
cable, a new password) and **documentation** (without it, the next tech starts from zero).

### Three ways to search for the cause
| Approach | How | Best when |
| --- | --- | --- |
| **Bottom-up** | Start at the physical layer: power, cable, link light, then up | Hardware or "nothing works" |
| **Top-down** | Start at the application: error message, app settings, then down | One app fails, others work |
| **Divide and conquer (half-split)** | Test in the middle, e.g. ping the gateway, then go up or down | Long chains with many parts |

Half-splitting is a binary search: each test removes half the suspects. Eight possible causes need at
most three good tests.

### Beyond A+: symptom, cause and root cause
- **Symptom:** the printer queue is stuck.
- **Cause:** the print spooler service crashed.
- **Root cause:** a bad driver pushed in last night's update crashes the spooler.
Restarting the spooler fixes the cause for an hour. Rolling back the driver and blocking it fixes the
root cause. A simple root cause tool is the **5 whys**: keep asking "why?" until the answer is
something you can change in a process, not just a part.

### Escalation and the ticket
- **Escalate** when the fix is outside your permissions, skills or the change policy, or when the
  service-level clock is running out. Escalating early with a good ticket is not failure.
- A good ticket has: who and where, exact symptom and error text, when it started, what changed,
  what you tested and the results, and what you think it is. The next tier should never need to
  repeat your tests.

**Analogy (security):** this is incident response in miniature. Identify = detection and analysis,
test = confirm it's real, plan and implement = containment and eradication, verify = recovery,
document = lessons learned. Security+ and CySA+ use the same rhythm.

## Example: "the Wi-Fi is slow" at a small office
1. **Identify:** three users say pages load slowly since Monday. Wired PCs are fine. What changed? A
   new microwave in the break room, and the ISP did maintenance on Sunday.
2. **Theory:** wired is fine, so it's not the ISP. Suspect interference or the AP.
3. **Test:** a speed test next to the AP is fast; near the break room it's slow, worse when the
   microwave runs. Theory confirmed: 2.4 GHz interference.
4. **Plan:** move those laptops to 5 GHz (enable band steering). Effect: one old scanner only does
   2.4 GHz, so keep 2.4 GHz on, on channel 1, 6 or 11 away from the noise.
5. **Implement** after hours.
6. **Verify:** speed tests in every room, with the microwave on. Preventive: note AP placement in the
   floor plan.
7. **Document:** ticket notes, plus a knowledge-base article "slow Wi-Fi near break room".
Root cause (5 whys): slow pages, because of weak 2.4 GHz signal, because of microwave noise, because
the laptops preferred 2.4 GHz, because band steering was never configured.

## Practice
1. Which step of the method includes "back up data before making changes"?
2. One app fails to connect while everything else on the PC works. Top-down or bottom-up?
3. You test at the middle of a chain and it works. Which half do you search next?
4. The VPN client crashes daily; reinstalling fixes it for a day. Is reinstalling a fix for the cause or the root cause?
5. Name three things every escalation ticket should include.
6. Which step do you do after implementing a fix and before documenting?

*Answers:* step 1, identify the problem · top-down · the half after the working point (further from you), since everything up to the middle is proven good · the cause only; the root cause (e.g. a conflicting update or profile) is still there · any three of: user and location, exact symptom and error text, when it started, what changed, tests done and results, your theory · verify full system functionality and add preventive measures.

## Apply it
Pick a real nuisance on your own system (a slow boot, a flaky Bluetooth device, a service in
`systemctl --failed`, a website that won't load) and work it through all seven steps in writing,
with timestamps. Use `journalctl -b -p warning` for clues. Finish with a five-line ticket written as if
you were escalating it to someone else, and a 5-whys chain. Keep it in your lab notes; it's practice
for the documentation that Network+ and CySA+ expect.

## Bridges
net.troubleshooting_tools applies these same seven steps to networks, layer by layer, with tools like
`ping`, `traceroute` and switch counters. The rhythm matches sec.incident_response. And on a help desk,
es.it_support_vocab lets you run the same process with Spanish-speaking users (bridge.help_desk_spanish).

## Summary
- CompTIA's seven steps: identify, theorize, test, plan, implement or escalate, verify, document.
- Always ask "what changed?" and back up before changing anything.
- Search bottom-up, top-down, or by half-splitting, depending on the problem.
- Fix the root cause, not just the symptom; the 5 whys gets you there.
- A good ticket means nobody repeats your tests.
