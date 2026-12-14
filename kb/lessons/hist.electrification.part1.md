---
id: lesson.hist_electrification.part1
topic: hist.electrification
part: 1
title: "Electrification: the war of the currents and the wiring of America"
est_minutes: 35
sources:
  - https://www.census.gov/about/history/stories/monthly/2026/september-2026.html
  - https://ethw.org/Milestones:Pearl_Street_Station,_1882
  - https://edison.rutgers.edu/life-of-edison/essaying-edison/essay/the-current-wars
  - https://www.pbs.org/tesla/ll/ll_warcur.html
  - https://www.pbs.org/tesla/ll/ll_niagara.html
  - https://ethw.org/Westinghouse_Electric_Corporation
  - https://www.ebsco.com/research-starters/law/rural-electrification-administration
  - https://www.history.com/articles/new-deal-great-depression-rural-electrification
---

## Learn
Every circuit you will ever wire as an electrician sits on decisions made between 1882 and 1940: why
homes get alternating current, why there are transformers on poles, why rural power often comes from a
**co-op**. This lesson tells that story.

### Story 1: Edison lights Wall Street (1882)
On **4 September 1882** Thomas Edison's **Pearl Street Station** in lower Manhattan began selling
electricity, the first commercial central power station in the US. Six steam-driven "Jumbo" dynamos
fed **direct current (DC)** at about 110 volts to customers in roughly one square mile. After a month it
had **59 customers**; by 1884 it had more than 500. Two months after Pearl Street opened, Edison licensed a
central station in **Shamokin, Pennsylvania**.

DC had a weakness. Power lost in a wire grows with the **square of the current** (P = I²R). To deliver
useful power at a low voltage you need a lot of current, so the wires get hot and the voltage sags with
distance. Edison's DC stations could only serve customers within about a mile, so a city would need a
power plant in every neighborhood.

### Story 2: AC, transformers and a Pittsburgh industrialist (1886–1888)
**Alternating current (AC)** solves this with the **transformer**: raise the voltage very high for the
long-distance line (small current, small losses), then step it back down near the customer. DC could not
be transformed easily with the technology of the day.

- **George Westinghouse**, already rich from his railway air brake, founded the **Westinghouse Electric
  Company** in **Pittsburgh** in **1886** to build AC systems.
- In late **1887** **Nikola Tesla** filed patents for a polyphase AC motor and transmission system. AC
  could now run motors, not just light bulbs. Westinghouse bought the patents.

### Story 3: the war of the currents (1888–1895)
Edison's side fought back with fear. An engineer named **Harold Brown**, given space in Edison's lab,
staged public demonstrations killing animals with AC to show how "deadly" it was. In **1890** New York
carried out the first execution by **electric chair**, using a Westinghouse AC generator Brown had
obtained, and Edison's allies tried to brand AC as the "executioner's current".

Westinghouse won on engineering and price:
- **1 May 1893:** Westinghouse lit the **World's Columbian Exposition** in Chicago with AC, about 100,000
  lamps, after underbidding General Electric. Millions of visitors saw AC work safely.
- **16 November 1896:** after Westinghouse won the contract to build the generators at **Niagara Falls**,
  the first hydroelectric power reached **Buffalo**, more than 20 miles away. Long-distance AC was proven.

Note the irony: Edison's company merged into General Electric, which also built AC equipment. And the
safety fear wasn't baseless: both AC and DC can kill at the right voltage, which is why your trade has
safety rules, grounding and an electrical code.

**Analogy (IT):** this is a standards war like many in tech: a first mover with a system that works
locally (DC) against a newer design that scales over distance (AC). The one that scaled won, and the
loser's company switched sides.

### Story 4: the farms are left in the dark (1935–1940s)
By the 1930s cities were wired, but private utilities saw little profit in running miles of line to a few
farms. In **1935 only about 11% of US farms had electricity**. Farm families pumped water by hand and
read by kerosene lamp.

- **11 May 1935:** President Franklin Roosevelt signed **Executive Order 7037**, creating the **Rural
  Electrification Administration (REA)**. The **Rural Electrification Act of 1936** gave it a lasting legal
  footing.
- The REA lent money at low interest to **electric cooperatives**: utilities owned by the farmers they
  served. Neighbors helped stake out lines and sign up members.
- **By 1939** more than 400 co-ops existed and about **25%** of farms had power. In the **1940 Census**,
  the first to ask, **78.7%** of occupied homes had electric lights.

Many of those co-ops still exist, including in rural Pennsylvania. If you work as an electrician outside
the cities, the utility at the other end of a service may be one.

## Example: why AC wins, in numbers
Send 10,000 watts over a line with 1 ohm of resistance.
- **At 100 V:** I = P / V = 10,000 / 100 = **100 A**. Loss = I²R = 100² × 1 = **10,000 W**. All the power is
  lost as heat in the wire.
- **At 10,000 V:** I = 10,000 / 10,000 = **1 A**. Loss = 1² × 1 = **1 W**.

Raising the voltage 100 times cut the current 100 times and the loss 10,000 times. That is the whole
argument for high-voltage transmission lines and the transformers that make them possible.

## Practice
1. When did Pearl Street Station start selling power, and what kind of current did it use?
2. Why couldn't Edison's DC system send power long distances economically?
3. Which device gave AC its advantage, and what does it do?
4. What two events in 1893 and 1896 proved AC to the public?
5. What did the REA lend money to, and why?
6. Using P = I²R, what is the loss if 5 A flows through a 2-ohm line?

*Answers:* 4 September 1882; direct current · low voltage means high current, and losses grow with the square of the current · the transformer; it raises or lowers AC voltage · the Chicago World's Columbian Exposition lit with AC (1893) and Niagara Falls power reaching Buffalo (1896) · farmer-owned electric cooperatives, because private utilities wouldn't build rural lines · 5² × 2 = 50 W.

## Apply it
Rebuild the war of the currents in a free circuit simulator such as Falstad's (falstad.com/circuit).
No real wiring is involved. Build two circuits, each with a 1-ohm resistor standing in for a long wire:
- **Circuit A (low voltage):** a 10 V source, the 1-ohm "wire", and a 1-ohm load.
- **Circuit B (high voltage):** a 100 V source, the same 1-ohm "wire", and a 99-ohm load.

Hover over each resistor to read its power. Work out by hand first with P = I²R what share of the
power the wire wastes in each circuit (A: 5 A, 25 W in the wire and 25 W in the load, so half is
wasted; B: 1 A, 1 W in the wire and 99 W in the load, so 1%), then check the simulator agrees. That
is Westinghouse's whole argument on one screen.

## Bridges
AC theory explains in detail why AC won, and this history explains why the grid runs on it (bridge: The
war of the currents). It follows directly from the Industrial Revolution: electric motors replaced the
steam engine's belts and shafts, and today's grid control systems are a core part of OT security.

## Summary
- Edison's Pearl Street Station (4 September 1882) sold DC power in lower Manhattan; DC lost too much power over distance.
- AC plus the transformer allowed high-voltage, low-current transmission; Westinghouse (Pittsburgh, 1886) and Tesla's 1887 motor patents made it practical.
- Edison's side ran a fear campaign, but AC won at the 1893 Chicago fair and with Niagara power reaching Buffalo in 1896.
- Rural America lagged: about 11% of farms had power in 1935; the REA (1935) and farmer co-ops changed that.
