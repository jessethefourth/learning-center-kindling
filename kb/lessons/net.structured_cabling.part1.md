---
id: lesson.net_structured_cabling.part1
topic: net.structured_cabling
part: 1
title: "Pathways, spaces and cable handling: getting the cable there undamaged"
est_minutes: 35
sources:
  - https://en.wikipedia.org/wiki/ANSI/TIA-568
  - https://www.thefoa.org/tech/ref/premises/install.html
  - https://thefoa.org/tech/ref/install/bend_radius.html
  - https://montana.edu/uit/wiringguidelines/install-guide-tele-cable.html
  - https://expertce.com/courses/electricians-guide-for-nec-2023/lessons/how-are-communications-and-catv-coaxial-cable-installations-handled-in-the-2023-nec/
  - https://ecmweb.com/national-electrical-code/code-basics/article/20890128/article-800-communications-circuits
---

## Learn
You already know the map of a structured cabling system (entrance facility, telecom rooms, backbone,
horizontal runs, work areas) and the 90 m + 10 m channel rule from `elec.low_voltage` part 2, and the
cable categories and plenum ratings from `net.network_hardware`. This lesson is about the installer's
side: **how the cable gets from the rack to the jack without being damaged on the way.** Most failed
certification tests come from handling, not from bad cable.

### The standards family (what each one is for)
Structured cabling in North America is described by a family of TIA standards. You don't need to own
them, but you do need to know which one answers which question:

| Standard | Covers (in plain words) |
| --- | --- |
| TIA-568 series | The cabling itself: copper and fiber components, link lengths, wiring schemes, field testing |
| TIA-569 | **Pathways and spaces**: the routes and rooms the cable lives in |
| TIA-606 | **Administration**: labeling and records (part 2) |
| TIA-607 | Grounding and bonding of telecom systems |

These are paid, copyrighted documents. Kindling only summarizes them; a job's written specification
(often a section numbered 27 xx xx in a building spec) tells you which editions and extra rules apply.
The **NEC** (the fire and electrical code) is separate: it decides which cable *listings* may go where
and keeps communications cable apart from power wiring.

### Pathways: how cable is carried
A **pathway** is anything that carries cable: conduit, cable tray, J-hooks, sleeves through walls,
raceway on a wall surface. A **space** is a room or enclosure where cable ends or is managed (the
telecom room, an equipment room, a wall box).

- **J-hooks** are the everyday pathway above a drop ceiling: wide, smooth hooks screwed to the
  structure. Cable must hang from its own supports. One university cabling spec (Montana State) calls
  for support **at least every 4 feet** and keeps cable **at least 1 foot above** ceiling tiles; it
  should never lie on the tiles or the ceiling grid.
- **Cable tray** (ladder or basket) carries big bundles along corridors and into telecom rooms.
- **Conduit** protects cable through walls, floors and hard-to-reach places. Use pull strings and
  keep bends sweeping, not sharp.
- **Firestopping:** every hole you make through a fire-rated wall or floor must be sealed again with
  a listed firestop product. Breaking a fire barrier for a cable and leaving the hole open is one of
  the most serious installation faults.
- **Don't use other trades' pipes as hangers.** The 2023 NEC (800.133) says communications cables must
  not be strapped or taped to the outside of a raceway (an electrician's conduit) as their support.

### Separation from power
Two reasons to keep data cable away from power: **safety** (a fault on the power wiring must never
reach the data cable) and **noise** (motors, ballasts and power cords couple interference into copper).

- The **NEC** (800.133 in the 2023 edition) generally requires communications cables to be at least
  **2 in (50 mm)** from light and power conductors, with exceptions such as when the power conductors
  are inside a raceway or a sheathed cable. Check the edition your municipality has adopted.
- For noise, the FOA's installation guide simply says to route away from fluorescent lights and power
  cables. Cross power wiring at a right angle rather than running alongside it.
- Fiber carries light, not current, so it ignores interference. That is one reason it is used near
  motors and drives.

You will only ever *describe* power wiring here: the electrician installs it. Your job is to keep clear
of it.

### Cable handling: the four ways to ruin a good cable
Twisted pair works because each pair's twist rate is precise; crushing, stretching or kinking it
changes the twist and the cable fails crosstalk tests later.

| Rule | Copper (Cat 5e/6/6A) | Fiber |
| --- | --- | --- |
| **Pull tension** | Under **25 lbf** for 4-pair UTP (FOA; the MSU spec says the same for Cat 6A) | Follow the cable's datasheet; pull on the strength member (aramid yarn), never the fibers |
| **Bend radius** | Common spec: at least **4 × the cable diameter** for installed 4-pair cable (MSU, for Cat 6A) | **20 × diameter while pulling, 10 × after** installation (FOA general rule; the datasheet wins) |
| **Crushing** | Cable ties only finger-tight ("snug is tight enough"); hook-and-loop (Velcro) preferred | Same, and never step on or staple it |
| **Twisting/kinking** | Pay cable out of the box, don't yank it into loops | Use a swivel when pulling; lay slack in a figure-8 |

A few more habits from the FOA and the MSU spec:
- Mark **both ends** of every cable with its destination *before* you pull, so you never lose track of
  which is which.
- Cable is marked with a distance every few feet; note the number at the start of a pull and you
  know the length used.
- Keep bundles reasonable (MSU prefers 24 cables or fewer), which also helps with PoE heat.
- Leave **service slack**: MSU's spec calls for a little slack at each outlet box and a few feet of
  recoverable slack at transitions, so a jack can be re-terminated without a new pull.

**Analogy (kitchen):** cable is like a delicate sauce: a perfect recipe (Cat 6A cable) still breaks if
you boil it (pull too hard), whisk it too hard (kink it) or leave it on the stove too long (crush it
under a tight tie). The standard is the recipe; handling is the technique.

### Safety on the job
Cabling work is mostly ladders, ceilings and hand tools: use a properly rated ladder at the right
angle, wear eye protection when working overhead or with fiber, and never cut into an existing wall
or ceiling without knowing what is behind it. These are the habits `elec.safety` builds.

## Example: planning one office run
A new desk needs two Cat 6A jacks. The telecom room is 55 m away by the hallway ceiling route.

1. **Length:** 55 m of route + about 3 m up and down walls + slack at both ends ≈ 60 m per cable.
   Well under the 90 m permanent link limit. Two cables: about 120 m from the box.
2. **Pathway:** J-hooks at no more than 4 ft (about 1.2 m) apart along the 55 m route:
   55 ÷ 1.2 ≈ 46 hooks, so plan about 47 (round up and add one at the end). If the ceiling is a
   return-air plenum, the cable must be plenum-rated (CMP).
3. **Separation:** the route passes a row of light fixtures. Keep the cable on hooks at least 2 in from
   any open power wiring and cross the light whips at right angles.
4. **Bend radius:** the Cat 6A cable is about 7.5 mm across, so the tightest installed bend is
   4 × 7.5 = 30 mm radius. Where the cable drops into the wall, use a sweep, not a sharp corner.
5. **Pull:** label both cables "2A-01" and "2A-02" at both ends (part 2 explains the scheme), pull them
   together by hand with steady tension, and leave slack coiled loosely at the rack end.

## Practice
1. Which TIA standard covers pathways and spaces, and which covers labeling and records?
2. What is the usual maximum pulling tension for 4-pair UTP?
3. A fiber cable is 6 mm in diameter. Using the FOA general rule, what is the minimum bend radius while
   pulling, and after installation?
4. Under the 2023 NEC, how far must communications cable generally stay from open power conductors?
5. Why is it a fault to zip-tie a bundle of Cat 6 cable as tight as you can?
6. A route is 30 m long and the spec calls for a J-hook at least every 4 ft (1.2 m). About how many
   hooks do you need?

*Answers:* TIA-569 for pathways and spaces; TIA-606 for administration (labeling and records) · under 25 lbf (pounds-force) · 20 × 6 = 120 mm while pulling; 10 × 6 = 60 mm installed · at least 2 in (50 mm), unless an exception applies (e.g. power in a raceway or sheathed cable) · crushing the jacket deforms the pair twists, which hurts crosstalk and return loss, so the link can fail certification; ties should be finger-tight, or use hook-and-loop · 30 ÷ 1.2 = 25 spaces, so about 26 hooks (one at each end of every space).

## Apply it
Make and use a bend-radius gauge (no power wiring involved):
1. Take any Ethernet patch cable or spare Cat 5e/6 you own. Measure its diameter with a ruler or
   calipers (about 5–8 mm is typical).
2. Work out 4 × the diameter and cut a cardboard disc with that radius. That disc is your minimum
   installed bend for horizontal cable.
3. Route the cable from your router or switch to a device as if it were a permanent run: support it
   every couple of feet (hooks, cable clips or tape on a shelf edge), keep every bend around the disc
   or wider, and bundle it with hook-and-loop ties, not tight zip ties.
4. Note where it passes power cords and re-route so it crosses them at a right angle.
5. Write the run in a notes file: start, end, length estimate, and where it crosses power. You'll add
   labels to it in part 2.

## Bridges
This is where `elec.safety` and `net.network_hardware` meet: ladder and overhead habits plus the
cable types from Network+. The NEC separation and support rules connect to `elec.nec_navigation`, and
the same care with bend radius and noise matters in OT plants (`sec.ot_ics`), where fiber is chosen
near motors and drives.

## Summary
- TIA-568 is the cabling, TIA-569 the pathways and spaces, TIA-606 the labeling, TIA-607 the grounding; the job spec says which editions apply.
- Support cable on its own pathway (J-hooks, tray, conduit); never lay it on ceiling tiles or strap it to another trade's raceway; firestop every hole.
- Keep communications cable away from power: the 2023 NEC generally requires 2 in (50 mm), and cross power at right angles.
- Handle copper gently: under 25 lbf of pull, bends of at least 4 × diameter, finger-tight ties; fiber: 20 × diameter while pulling, 10 × installed.
- Label both ends before pulling and leave service slack.
