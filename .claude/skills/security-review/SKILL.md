---
name: security-review
description: Review the Kindling codebase against docs/SECURITY.md at the end of each phase, explain findings in plain language and fix or record them. Use at phase end or when the owner asks for a security check.
---

# Security review

1. Read `docs/SECURITY.md`. Run `git diff` against the last reviewed commit (recorded at the bottom of SECURITY.md) to see what changed.
2. Go through the review checklist in SECURITY.md item by item. Actually run the checks where possible:
   - `ss -tlnp` while the servers are running, to confirm app ports listen on 127.0.0.1 only
   - `make audit`
   - `git ls-files` for secrets and data files
   - a `curl -I` against the running app to check security headers
3. Read every new endpoint, input path, HTML rendering path and outbound request.
4. Report findings as a table: severity (high/medium/low), what it is, why it matters (one plain sentence), and the fix.
5. Fix high and medium findings after the owner approves. Low findings get fixed or added to "Accepted risks".
6. Update the threat model table if the attack surface changed, and record today's date and commit hash as "Last reviewed".
7. End with 2–3 sentences teaching the most interesting finding, and link it to a Security+ concept where it fits.
