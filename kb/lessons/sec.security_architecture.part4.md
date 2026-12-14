---
id: lesson.sec_security_architecture.part4
topic: sec.security_architecture
part: 4
title: "Resilience and recovery: redundancy, backups, sites and recovery metrics"
est_minutes: 40
objectives: [cert.comptia_security_plus:3.4]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final
---

## Learn
Availability is the third leg of the CIA triad, and ransomware made it a security problem, not just
an IT one. Objective 3.4 covers how architecture keeps services running (resilience) and how you get
them back when they stop (recovery). NIST SP 800-34 (contingency planning) is the classic US
government guide to this planning.

**Analogy (kitchens):** a restaurant keeps two ovens (redundancy), a supplier contract with a backup
supplier (platform diversity), a generator for the walk-in (power), yesterday's prep frozen (backups),
and an agreement to cook in a sister restaurant if there's a fire (alternate site). A fire drill
(testing) proves the plan works before you need it.

### Recovery metrics
| Metric | Question it answers | Drives |
| --- | --- | --- |
| **RPO** (recovery point objective) | How much data can we afford to lose, measured in time? | Backup/replication frequency |
| **RTO** (recovery time objective) | How fast must the service be back? | Site type, redundancy, automation |
| **MTD** (maximum tolerable downtime) | After how long does the outage do unacceptable damage? | RTO must be shorter than MTD |
| **MTTR** (mean time to repair) | On average, how long does a fix take? | Spares, staffing, runbooks |
| **MTBF** (mean time between failures) | On average, how long does it run between failures? | Hardware choice, redundancy |

RPO looks **backward** (data lost since the last good copy); RTO looks **forward** (time until
running again). Availability can be estimated as MTBF ÷ (MTBF + MTTR). These figures come from a
**business impact analysis (BIA)**, which ranks business functions by how much an outage hurts.

### High availability and redundancy
- **Load balancing:** several active servers share the work; if one dies the others carry on
  (active/active).
- **Clustering:** servers work as one logical system with shared storage and failover; often
  active/passive (a standby takes over).
- **Geographic dispersion:** copies in different regions, so one storm, flood or power grid failure
  can't take all of them.
- **Platform diversity:** different operating systems, vendors or clouds, so one vulnerability or one
  vendor's outage doesn't hit everything. **Multi-cloud** is the cloud version. The cost: more skills,
  more tools to secure.

### Site considerations
| Site | Ready to run? | Cost | Typical RTO |
| --- | --- | --- | --- |
| **Hot site** | Fully equipped, data replicated, can take over almost immediately | Highest | Minutes to hours |
| **Warm site** | Hardware and network in place; data and some config must be loaded | Medium | Hours to days |
| **Cold site** | Space, power and cooling only | Lowest | Days to weeks |

Cloud has blurred these: a "pilot light" cloud environment is a warm site you pay for mostly when
you use it.

### Storage and backups
- **RAID** (redundant array of independent disks) protects against disk failure, *not* against
  deletion, corruption or ransomware: those are copied to every disk instantly.
  - RAID 0: striping, no redundancy. RAID 1: mirroring (half the raw capacity usable).
  - RAID 5: striping with parity, survives 1 disk failure (usable = disks − 1).
  - RAID 6: double parity, survives 2 failures (usable = disks − 2).
  - RAID 10: mirrored pairs striped (half usable; survives one failure per mirror pair).
- **Backup types:** *full* (everything); *incremental* (changes since the last backup of any kind;
  fast to take, restore needs the full plus every incremental); *differential* (changes since the last
  full; restore needs the full plus only the latest differential).
- **Snapshots:** point-in-time image of a VM or volume; quick to roll back, but usually on the same
  storage, so not a backup on their own.
- **Replication:** copies data to another system continuously or on a schedule (low RPO), but it
  replicates mistakes and ransomware too.
- **Journaling:** records every change in a log, so you can replay to a point in time.
- **Onsite vs offsite:** onsite is fast to restore; offsite survives the building. Keep at least one
  copy **offline or immutable**, so ransomware can't encrypt it. Encrypt backups: a stolen backup
  is a breach.
- **Frequency** is set by the RPO; **recovery** must be tested, because an untested backup is a hope.

### Power
- **UPS** (uninterruptible power supply): batteries that bridge the gap for minutes and allow a clean
  shutdown or a generator start.
- **Generator:** runs for hours or days on fuel; takes time to start, which is why a UPS sits in front.

### Capacity planning
Plan for **people** (enough trained staff, cross-training, succession), **technology** (licences,
compute, bandwidth to absorb peaks and a failover's extra load) and **infrastructure** (space, power,
cooling). A failover to a site that can carry only half the load is half a plan.

### Testing
- **Tabletop exercise:** people talk through a scenario around a table; cheap, finds gaps in roles and plans.
- **Simulation:** a realistic drill (for example a phishing or ransomware simulation) without real damage.
- **Failover test:** actually switch to the backup system or site.
- **Parallel processing:** run the recovery system alongside production on the same work and compare results.

### Disaster recovery vs business continuity
- **Business continuity plan (BCP) / continuity of operations (COOP):** keeps the *business* functioning
  during a disruption, including manual workarounds (paper forms when the system is down).
- **Disaster recovery plan (DRP):** restores the *IT systems and data* after a disaster. The DRP is a
  part of continuity planning.

## Example: sizing recovery for an online bakery shop
The shop takes orders all day; losing more than 15 minutes of orders or being down more than 4 hours
during the holidays would be serious.
1. **RPO 15 minutes:** database replication to a second region every few minutes, plus nightly full
   backups and hourly incrementals kept offsite and immutable for 30 days.
2. **RTO 4 hours:** a warm site in another cloud region with the web tier defined in infrastructure as code,
   so it can be rebuilt quickly.
3. **Storage:** the database server uses RAID 10 on 4 × 2 TB disks = 4 TB usable, for speed and one-disk tolerance.
4. **Availability check:** if the server's MTBF is 2,000 hours and MTTR is 4 hours, availability ≈
   2,000 ÷ 2,004 ≈ 99.8%.
5. **Testing:** a tabletop every quarter and a real failover test before the holiday season.
6. **Restore math:** a crash on Thursday at noon with a Sunday full plus hourly incrementals means
   restoring Sunday's full and then every incremental since, in order.

## Practice
1. Five 4 TB disks in RAID 5: how much usable space? And in RAID 6?
2. Backups run nightly at midnight; the server dies at 6 p.m. What is the worst-case data loss, and
   which metric does that describe?
3. A company has a full backup on Sunday and differentials every other night. The server fails Thursday
   morning. Which backups are needed to restore?
4. Why is RAID not a backup?
5. Which site has power and cooling but no hardware?
6. A team talks through a ransomware scenario in a meeting room. What kind of test is it?

*Answers:* RAID 5 = 16 TB (5 − 1 = 4 disks × 4 TB); RAID 6 = 12 TB (5 − 2 = 3 × 4 TB) · 18 hours, the RPO the schedule actually achieves · Sunday's full plus Wednesday night's differential · it copies deletions, corruption and ransomware to every disk instantly and doesn't survive the loss of the whole array or building · a cold site · a tabletop exercise.

## Apply it
Run a backup and restore drill on Kindling and measure your own RPO and RTO.
1. `make backup-encrypted` (note the time; that's your recovery point).
2. Copy the new file from `data/backups/` to a USB drive you keep unplugged (offline, offsite-ish).
3. Restore that same file with `make restore FILE=data/backups/<the file>` and time it from start to the
   app being usable again. Because it is the backup you just took, no progress is lost.
4. Write down: RPO (how often you back up today), RTO (the time you measured), and what would happen
   if your disk died (your NixOS config is infrastructure as code; is it in git somewhere off this machine?).
5. Decide a schedule, for example a weekly encrypted backup to the USB drive.

## Bridges
This closes the loop with *Incident response*: recovery is its last technical phase, and a tested
backup is the main defence against ransomware. Data center careers live in this part (UPS, generators,
cooling), and the electrical field explains why a generator needs a UPS in front of it.

## Summary
- RPO = acceptable data loss (backward), RTO = time to restore (forward), both must fit inside MTD; MTBF and MTTR describe reliability.
- Redundancy: load balancing, clustering, geographic dispersion and platform diversity (multi-cloud).
- Hot, warm and cold sites trade cost against recovery time.
- RAID survives disk failure, not ransomware; use full/incremental/differential backups with an offline or immutable, encrypted copy.
- Test with tabletops, simulations, failover and parallel processing; BCP keeps the business going, DRP restores IT.
