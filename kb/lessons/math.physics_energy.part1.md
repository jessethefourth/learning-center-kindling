---
id: lesson.math_physics_energy.part1
topic: math.physics_energy
part: 1
title: "Energy, work and power: joules, watts, kilowatt-hours and efficiency"
est_minutes: 40
sources:
  - https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a
  - https://www.energystar.gov/products/electric_cooking_products
  - https://www.energy.gov/articles/making-switch-induction-stoves-or-cooktops
---

## Learn
**Energy** is the ability to make something happen: heat a pot, spin a fan, lift a crate. It's never created or
destroyed, only converted from one form to another (electrical → heat, chemical → motion). That's
**conservation of energy**, and it's why every "where did the energy go?" question has an answer.

### Work: energy moved by a force
**Work** is energy transferred when a force moves something: **W = F × d** (force in newtons × distance in
metres). The unit is the **joule (J)**: 1 J = 1 newton pushing through 1 metre. To lift something, the force
needed is its weight, **F = m × g** (mass in kg × 9.8 m/s², the pull of gravity near Earth's surface).

### Power: how fast energy moves
**Power** is energy per second: **P = E ÷ t**. The unit is the **watt (W)**: 1 W = 1 joule per second.
A 1,500 W kettle turns 1,500 J of electrical energy into heat every second. Power is a *rate*, like a
connection speed in Mb/s; energy is the *amount*, like the size of the download in MB.

### Units you'll actually meet
| Unit | What it measures | Equal to |
| --- | --- | --- |
| joule (J) | energy | 1 W for 1 s |
| watt (W), kilowatt (kW) | power (a rate) | 1 J/s; 1 kW = 1,000 W |
| watt-hour (Wh) | energy | 1 W for 1 hour = 3,600 J |
| kilowatt-hour (kWh) | energy (what the electric bill counts) | 1 kW for 1 hour = 3,600,000 J = 3.6 MJ |
| food Calorie (kcal) | energy | 4,184 J |

Two conversions to memorize: **kWh = kW × hours**, and **1 kWh = 3.6 million J**. The most common mistake is
mixing up W (a rate) with Wh (an amount): "my PC uses 300 W" says nothing about the bill until you add hours.

### Electrical power
For electricity, **P = V × I** (volts × amps). A 12 V battery supplying 2 A delivers 24 W. A battery's
capacity in Wh is its voltage × its amp-hours: a 5,000 mAh (5 Ah) phone battery at 3.7 V holds about
5 × 3.7 = 18.5 Wh. (Mains appliances follow the same formula; this lesson only *calculates* with them.)

### Efficiency
No conversion is perfect: some energy always leaves as unwanted heat, sound or light.
**Efficiency = useful energy out ÷ energy in** (× 100 for a percentage). It can never exceed 100%.
Kitchen numbers from US government sources: ENERGY STAR says induction transfers about **85%** of its heating
energy to what's in the cookware, and the Department of Energy says induction is up to **three times** more
efficient than gas stoves and up to 10% more efficient than conventional smooth-top electric ranges.

**Analogy (banking):** energy is the money, power is the spending rate, and the kWh is the unit on the
statement. Efficiency is what's left after fees: you send $100 and $85 arrives, so the transfer is 85%
efficient, and the $15 didn't vanish, it went somewhere else (as heat in the room).

## Example: boiling water in an electric kettle, worked twice
A 1,500 W kettle heats 1 litre (1 kg) of water from 20 °C to 100 °C in 4 minutes.

**Energy in (electrical):**
- Way 1, in joules: E = P × t = 1,500 W × 240 s = **360,000 J**.
- Way 2, in kWh: 1.5 kW × (4 ÷ 60) h = 6 ÷ 60 = **0.1 kWh**. Check: 0.1 × 3,600,000 = 360,000 J. ✓

**Energy into the water (useful):** water needs 4,186 J to warm 1 kg by 1 °C (its specific heat).
- Way 1: 4,186 × 1 kg × 80 °C = **334,880 J**.
- Way 2: 4,186 × 80 = 4,000 × 80 + 186 × 80 = 320,000 + 14,880 = 334,880 J. ✓

**Efficiency:** 334,880 ÷ 360,000 ≈ 0.930, so about **93%**. Check: 0.93 × 360,000 = 334,800, close to
334,880. ✓ The rest warmed the kettle body and the air.

**Cost:** EIA's preliminary figure for Pennsylvania residential electricity in September 2026 was 22.20 cents
per kWh (your own bill shows your real rate). 0.1 kWh × 22.20 ¢ = **2.22 cents**. Check: 22.20 ÷ 10 = 2.22. ✓

**Same job on an induction hob at 85%:** energy needed = 334,880 ÷ 0.85 ≈ **393,976 J** (≈ 0.109 kWh).
Check: 0.85 × 393,976 ≈ 334,880. ✓

**Lifting the stockpot:** you lift a 10 kg pot of stock 1.5 m onto a shelf in 2 s.
Work = m × g × h = 10 × 9.8 × 1.5 = **147 J** (check: 98 N × 1.5 m = 147 J ✓). Power = 147 ÷ 2 = **73.5 W**.
Lifting the pot takes less energy than the kettle uses in a tenth of a second (1,500 × 0.1 = 150 J), which is
why heating is the big energy cost in a kitchen.

## Practice
1. How much work does it take to lift a 20 kg sack of flour 1.2 m onto a counter?
2. A 1,200 W microwave runs for 3 minutes. How much energy is that in joules and in kWh?
3. A motor takes in 500 J and delivers 400 J of mechanical work. What's its efficiency, and where did the
   rest go?
4. A 10 W router runs 24 hours a day for a year (365 days). How many kWh, and what does it cost at
   22.20 cents per kWh?
5. A device converts 360,000 J in 5 minutes. What's its power?
6. A 10,000 mAh power bank is rated at 3.7 V. How many watt-hours does it hold?

*Answers:* 20 × 9.8 × 1.2 = 235.2 J · 1,200 × 180 s = 216,000 J = 1.2 kW × 0.05 h = 0.06 kWh · 400 ÷ 500 =
80%; the other 100 J became heat and sound · 10 × 8,760 h = 87,600 Wh = 87.6 kWh; 87.6 × $0.222 ≈ $19.45 ·
360,000 ÷ 300 s = 1,200 W · 10 Ah × 3.7 V = 37 Wh.

## Apply it
Measure your own kettle's efficiency (or a pot on your hob, if it's electric). Read the wattage on the
kettle's rating label. Put exactly 1 litre of cold water in, measure its temperature with a kitchen
thermometer, then time how long it takes to boil. Calculate the energy in (watts × seconds) and the useful
energy (4,186 × 1 × temperature rise), and divide. Do each calculation two ways (joules and kWh), as in the
example. Then compute the cost per boil using the rate on your electric bill. Expect somewhere between 80% and
95%; if you get over 100%, a number (usually the time or the wattage) is wrong.

## Bridges
P = V × I is the power form of elec.ohms_law, and kWh is the unit behind elec.solar_pv and elec.ev_charging
sizing. The kitchen side lives in cul.heat_transfer: induction heats the pan directly, which is why it wastes
less energy than a gas flame heating the air around the pot. Data center and PoE power budgets are this same
arithmetic at scale.

## Summary
- Energy is conserved and only changes form; work = force × distance, measured in joules.
- Power = energy ÷ time, in watts (J/s); watts are a rate, watt-hours are an amount.
- kWh = kW × hours, and 1 kWh = 3.6 million J; electrical power = volts × amps.
- Efficiency = useful energy out ÷ energy in, always under 100%; the rest leaves as heat.
- Check every calculation a second way (joules vs kWh, or multiply back) before trusting it.
