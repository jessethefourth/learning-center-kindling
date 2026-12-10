---
name: refresh-certs
description: Re-verify certification, licensing and career facts in kb/certifications.yaml and kb/careers.yaml against official sources. Use every few months or when the owner asks if cert info is current.
---

# Refresh certifications and careers

1. List every record in `kb/certifications.yaml` and `kb/careers.yaml`, starting with those whose `verified_on` is oldest or whose `status` is `unverified`.
2. For each record, check the issuer's official page first (CompTIA, Cisco, BICSI, NABCEP, OSHA, municipal licensing offices). Use reputable secondary sources only to fill gaps, and say so.
3. Update exam codes, versions, launch and retirement dates and status. Never write pay or pass-rate figures without a dated source.
4. For Pennsylvania electrician licensing, remember there's no statewide license. Check the specific municipality the owner names.
5. For career `demand`, check the BLS Occupational Outlook Handbook and put the figure and date in a note.
6. Set `verified_on` to today and list `sources`. Records you can't verify stay `status: unverified`.
7. Summarize what changed in plain language. Flag anything that affects the owner's plans, such as an exam version retiring before their target date.
