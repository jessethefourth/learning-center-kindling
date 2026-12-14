---
id: lesson.sec_incident_response.part1
topic: sec.incident_response
part: 1
title: "Incident response: the lifecycle and preserving evidence"
est_minutes: 45
objectives: [cert.comptia_security_plus:4.7, cert.comptia_cysa_plus:3.2]
sources:
  - https://csrc.nist.gov/pubs/sp/800/61/r2/final
  - https://csrc.nist.gov/pubs/sp/800/61/r3/final
  - https://csrc.nist.gov/pubs/sp/800/86/final
  - https://www.rfc-editor.org/rfc/rfc3227
---

## Learn
An **incident** is something that threatens the confidentiality, integrity or availability of systems
or data: ransomware, a stolen laptop, a phished account. **Incident response (IR)** is the plan for
handling one calmly instead of improvising. It's a kitchen fire drill. You don't invent the plan while
the grease fire is burning.

**The lifecycle.** The classic model is from NIST SP 800-61 Rev. 2. Security courses usually teach it
as these steps:
1. **Preparation:** plans, contact lists, tools, backups, logging and training, all *before* anything happens.
2. **Detection:** noticing something is wrong, from alerts, logs or a user report.
3. **Analysis:** is it real? What is it, how big is it, and what's affected? Decide its severity.
4. **Containment:** stop the spread. Isolate the host, disable the account, block the address. Short-term first, then longer-term.
5. **Eradication:** remove the cause: the malware, the attacker's access, the vulnerability they used.
6. **Recovery:** restore from known-good backups, watch closely, and return to normal.
7. **Lessons learned:** a blameless review. What happened, what worked, and what to change in step 1.

NIST's 2025 Revision 3 reorganizes this guidance around the NIST Cybersecurity Framework 2.0
functions (Govern, Identify, Protect, Detect, Respond, Recover). The ideas are the same, arranged as a
continuous loop instead of a line.

**Evidence: don't destroy it while fixing things.**
- **Order of volatility** (RFC 3227): collect the most short-lived data first. That means CPU state
  and memory, then network connections and running processes, then temporary files, then disk, then
  remote logs, then archives. Pulling the plug wipes memory, which may hold the attacker's tools or keys.
- **Chain of custody:** a written record of who had the evidence, when, and what they did with it. Without
  it, evidence may not hold up later.
- **Integrity:** take a **hash** (for example SHA-256) of each disk image or file when you collect it.
  A matching hash later proves nothing changed.
- **Legal hold:** when litigation is possible, the relevant data must be preserved, not deleted on
  schedule. NIST SP 800-86 covers bringing forensics into IR.

## Example
Monday 09:12: a user reports a pop-up demanding bitcoin. **Detection.**
- **Analysis:** files on a shared drive have a new extension, and one workstation is writing to them. Severity: high.
- **Containment:** pull that workstation's network cable (don't power it off), disable the user's
  account, and block the share. Note every action and its time.
- **Evidence:** capture memory, then image the disk and hash both, and start a chain-of-custody form.
- **Eradication:** find how it got in (a phishing attachment), remove it, and patch.
- **Recovery:** restore the share from last night's offline backup and watch for signs of reinfection.
- **Lessons learned:** add attachment filtering and run phishing training. Backups worked, so keep testing them.

Accurate timestamps matter at every step. That's why NTP (in the network services lesson) is a security tool too.

## Practice
1. You find a compromised server. Why not just power it off?
2. Which step comes right after containment?
3. What two things make collected evidence trustworthy later?
4. Name two things that belong in *preparation*.

*Answers:* powering off erases memory, which is the most volatile evidence · eradication · chain of
custody and integrity hashes · for example, a contact list, offline backups, centralized logging,
an IR plan and training.

## Apply it
Write a one-page IR plan for your home network. Include:
1. Who to call: your bank, your email provider's account-recovery page, your ISP.
2. Where your backups are, and when you last tested restoring one.
3. How you'd isolate a device: which cable to pull, or how to block it in the router.
4. How you'd check your own Linux logs: `journalctl --since "1 hour ago"` and `last` for recent logins.

Then practice integrity checking: run `sha256sum` on any file, change one character, run it again, and
compare the hashes.

## Bridges
Incident response follows the same pattern as a kitchen's response to a food-safety problem or a bank's response to fraud: contain first, find the cause, fix it, and write down what you learned. It leads directly into the CySA+ security operations and reporting topics.

## Summary
- The lifecycle: preparation, detection, analysis, containment, eradication, recovery, lessons learned (NIST SP 800-61).
- Collect evidence in order of volatility. Keep a chain of custody. Hash what you collect.
- Preparation decides how well everything else goes.
