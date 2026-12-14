---
id: lesson.elec_ev_charging.part1
topic: elec.ev_charging
part: 1
title: "Charging levels, connectors and networked chargers"
est_minutes: 35
sources:
  - https://afdc.energy.gov/fuels/electricity-stations
  - https://driveelectric.gov/charging-connector
  - https://saemobilus.sae.org/standards/j3400_202409-north-american-charging-system-nacs-electric-vehicles
  - https://saemobilus.sae.org/standards/j34001_202504-electric-vehicle-charging-adapter-safety-oem-qualified-device-designation
  - https://www.govinfo.gov/content/pkg/FR-2023-02-28/html/2023-03500.htm
---

## Learn
An EV's battery stores **DC**. Wall power is **AC**. Somewhere the AC must become DC, and *where* that
happens is the key difference between charging levels.

### AC vs DC charging
- **AC charging (Level 1 and Level 2):** the wall unit passes AC to the car. The car's **onboard
  charger** converts it to DC. The wall unit is technically **EVSE** (electric vehicle supply
  equipment): a smart, safe switch that tells the car how much current it may draw and only
  energizes the plug once it's connected.
- **DC fast charging (DCFC):** the big roadside cabinet does the conversion itself and feeds DC
  straight to the battery, bypassing the onboard charger.

| | Level 1 | Level 2 | DC fast |
| --- | --- | --- | --- |
| Supply | 120 V AC (ordinary outlet) | 240 V AC at home, 208 V AC in commercial buildings | Usually three-phase AC in, DC out |
| Power (U.S. DOE AFDC figures) | About 1.9 kW | 2.9–19.2 kW; most home units up to 7.2 kW | Up to 500 kW |
| Range added | About 5 miles per hour | About 25 miles per hour | About 100–200+ miles in 30 minutes |

**The slowest link wins.** AC charging power is the lowest of three limits: the EVSE's rating, the
circuit, and the car's onboard charger. A car with a 7.2 kW onboard charger charges at 7.2 kW even on
an 11.5 kW EVSE. DC fast charging is limited by the station and by what the battery accepts, which
falls as it fills (that's why the last 20% is slow).

**Analogy (networking):** throughput is set by the slowest hop. A gigabit switch can't speed up a
laptop with a 100 Mb/s NIC, and a big EVSE can't speed up a small onboard charger.

### Connectors in North America
- **SAE J1772** ("J plug"): five pins, AC Level 1 and 2. For years it was the standard AC plug on non-Tesla U.S. EVs.
- **CCS1** (Combined Charging System): the J1772 layout plus two large DC pins below. The main
  DC fast standard for non-Tesla EVs.
- **CHAdeMO:** an older DC fast connector, one of the three DC types found at U.S. stations.
- **SAE J3400 (NACS):** Tesla's connector, opened as the "North American Charging Standard" in
  November 2022. One small plug does both AC and DC. Status as checked on 2026-12-14:
  - SAE issued J3400 in December 2023 and revised it as a **Recommended Practice** on
    September 30, 2024 (J3400_202409, the newest version SAE lists).
  - Companion documents followed in 2025: **J3400/1** (adapter safety, April 2025) and **J3400/2**
    (connector and inlet dimensions, revised May 2025).
  - Most automakers announced plans to adopt J3400 ports starting around 2025, and adapters let
    CCS1 and J3400 cars use each other's stations.
  - The federal minimum standards for federally funded chargers (23 CFR 680, final rule February 28,
    2023) require each DC fast port to have a permanently attached **CCS1** connector; DOE's guidance
    says a J3400 connector may be added alongside it.

### Networked chargers
Public and workplace chargers are **networked**: they talk to a back-end over cellular or Ethernet
to start sessions, take payment, report faults and accept power limits. The common open protocol is
**OCPP** (Open Charge Point Protocol). To a security person, that makes each charger an IoT/OT device
with a payment terminal attached.

## Example
A car has a 60 kWh battery and a 7.2 kW onboard charger. The owner adds 40 kWh overnight.
- **Level 1** at 12 A from a 120 V outlet: 120 × 12 = 1,440 W = 1.44 kW. Time: 40 ÷ 1.44 =
  **27.8 hours** (before losses). Fine for short commutes, not for a big refill.
- **Level 2 EVSE** rated 40 A at 240 V: 240 × 40 = 9.6 kW, but the onboard charger caps it at
  **7.2 kW**. Time: 40 ÷ 7.2 = **5.6 hours**.
- **DC fast** at an average of 100 kW for the same 40 kWh: 40 ÷ 100 = 0.4 h = **24 minutes**.
Real times run a bit longer because some energy is lost as heat.

## Practice
1. At a Level 2 station, where is AC converted to DC?
2. A Level 2 EVSE can deliver 11.5 kW; the car's onboard charger is 6.6 kW. What's the charging power?
3. How long does a 7.2 kW charge take to add 36 kWh (ignore losses)?
4. Which connector adds two DC pins under the J1772 layout?
5. What kind of SAE document is J3400 as of its September 2024 revision?
6. Why should a security analyst care about OCPP?

*Answers:* in the car's onboard charger · 6.6 kW (the slowest link) · 36 ÷ 7.2 = 5 hours · CCS1 · a Recommended Practice · chargers are networked IoT/OT devices that take payments and accept remote commands, so they need hardening and segmentation like any other connected device.

## Apply it
**Calculation and research only:**
1. Open the U.S. DOE Alternative Fuels Data Center station locator (afdc.energy.gov/stations) and
   filter for electric stations within 15 miles of your home.
2. Count how many are Level 2 versus DC fast, and which connectors the DC fast sites list (CCS1,
   CHAdeMO, J3400). Note the date you checked.
3. Pick a real EV you might buy. From its manufacturer's spec page, write down the battery size (kWh)
   and onboard charger rating (kW).
4. Using this lesson's method, work out the time to add 40 kWh on Level 1 (1.44 kW), on a home Level 2
   unit (use the smaller of 9.6 kW and the onboard charger) and on a 100 kW DC charger.
5. Which option fits your actual weekly driving?

## Bridges
Networked chargers belong to the same world as sec.ot_ics: connected controllers in the physical
world, with payment data that also brings PCI-style concerns from fin.compliance. The "slowest link"
reasoning is the same bottleneck thinking used in network troubleshooting.

## Summary
- Level 1 and 2 send AC; the car's onboard charger converts it. DC fast charging converts in the station.
- Charging power is the smallest of EVSE, circuit and onboard-charger limits.
- Connectors: J1772 (AC), CCS1 (J1772 plus DC pins), CHAdeMO (older DC), SAE J3400/NACS (AC and DC).
- J3400 is an SAE Recommended Practice (revised 2024-09-30); federally funded DC fast ports must still
  have CCS1, with J3400 allowed alongside.
- Networked chargers are IoT/OT devices: a security topic as much as an electrical one.
