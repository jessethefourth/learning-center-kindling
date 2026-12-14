---
id: lesson.elec_low_voltage.part1
topic: elec.low_voltage
part: 1
title: "Class 2 circuits: doorbells, thermostats and security systems"
est_minutes: 35
sources:
  - https://cablinginstall.com/standards/article/14276764/revisions-to-cable-requirements-in-the-2023-national-electrical-code
  - https://ring.com/us/en/support/articles/utvz2/Guidelines-for-Hardwiring-Your-Ring-Video-Doorbell
  - https://support.google.com/googlehome/answer/9251212
  - https://support.google.com/googlehome/answer/9246656
  - https://www.mikeholt.com/files/PDF/23_FREE_PDF_Fire_Alarm_Systems.pdf
---

## Learn
"Low voltage" in the trades means the small-signal and small-power systems in a building: doorbells,
thermostats, alarm panels, cameras, network cable, speakers, access control. It's where electrical work
and IT work meet, and it's the trade specialty closest to the networking you're studying.

### The key idea: power-limited circuits
Most of these systems are **Class 2** circuits. A Class 2 circuit is fed by a **listed Class 2 power
source** (a small transformer or power supply, labeled "Class 2") that is built so it *can't* deliver
much energy, even into a short circuit. Because the energy is capped at the source, a fault is unlikely
to start a fire or give a dangerous shock, so the code allows lighter wiring methods than for normal
power wiring.

In the NEC (2023 edition), Class 2 and Class 3 circuits are covered by **Article 725**, and the cables
for them by **Article 722**. One rule of thumb runs through those articles: **keep Class 2 wiring
separated from power wiring** (different boxes or a barrier), so a fault on the power side can't push
dangerous voltage onto the thin low-voltage wire.

**Analogy (banking):** a Class 2 power source is like a prepaid card with a hard daily limit. Even if
someone steals it (a short circuit), the damage is capped by design. Ordinary power wiring is the open
credit line: it needs fraud controls everywhere (breakers, heavy insulation, conduit) because the
source won't stop on its own.

**Security analogy:** it's least privilege for electricity. Limit what the source can deliver, and
every component downstream is safer by default.

### Three systems you already have at home
| System | How it's powered | Wires and what they do |
| --- | --- | --- |
| **Wired doorbell** | A small transformer steps building power down to low-voltage AC (often around 16 V AC; check the label). The button just closes a loop that rings the chime | Two thin wires to the button, more to the chime. Video doorbells need a transformer in the maker's specified range (Ring lists ranges per model, such as 16–24 V AC for its Pro models) |
| **Thermostat** | The furnace or air handler's own **24 V** transformer | Each wire is a request: R = 24 V supply, W = heat, Y = cooling, G = fan, **C = common**, which only gives a smart thermostat constant power; it doesn't control heating or cooling |
| **Security (burglar) alarm** | Panel with its own transformer **plus a backup battery** | Door and window contacts and motion sensors on loops ("zones"). Many zones are wired so that opening a door or **cutting the wire** both trigger an alarm (the panel watches for a change, not just a signal) |

**Fire alarm systems are different.** They're life-safety systems with their own NEC article
(**Article 760**), their own standard (NFPA 72) and usually specialist licensing and inspection. Plain
residential smoke alarms that aren't run by a fire alarm panel aren't covered by Article 760.

### Low voltage is not "no risk"
- The *transformer's* input side is connected to building power: that's mains work, for an electrician.
- A short on a low-voltage circuit can still blow the HVAC control fuse or ruin a smart thermostat.
  Google warns that putting the C wire in the wrong terminal can do exactly that.
- Batteries in alarm panels store real energy; short their terminals and they get hot.

## Example: why a smart thermostat keeps rebooting
A smart thermostat goes dark a few times a day. Reasoning it through:
1. Thermostats run on the HVAC system's 24 V control circuit (Class 2).
2. Without a **C wire**, many smart thermostats charge themselves by "borrowing" a trickle of current
   through the heating or cooling wires. Some systems don't allow enough borrowing, so the thermostat's
   battery drains.
3. Fix options: use a spare conductor in the cable as a C wire (connected at both ends), or the maker's
   power accessory. Google recommends its own Power Connector over third-party adapters.
4. The furnace end of that job is inside the HVAC equipment, which has building-power wiring too, so a
   cautious owner books an HVAC tech for it.

## Practice
1. What makes a circuit "Class 2"?
2. In the 2023 NEC, which article covers Class 2 and Class 3 circuits?
3. Which thermostat wire gives constant power but doesn't control heating or cooling?
4. Why does an alarm panel treat a cut sensor wire as an alarm?
5. Which NEC article covers fire alarm systems?
6. Why must Class 2 wiring be kept separate from power wiring?

*Answers:* it's fed by a listed Class 2 power source that limits the energy available · Article 725 · C (common) · the loop is supervised: any change (opened contact or broken wire) trips the zone, so cutting wires can't silently disable it · Article 760 · so a fault on the power side can't put dangerous voltage onto the low-voltage wiring.

## Apply it
Do a low-voltage survey of your home without opening anything:
1. Collect the plug-in power adapters for your router, switch, modem or other gear. Read each label and
   note the output voltage, the output current, and whether it's marked **Class 2** (many are).
2. Multiply output volts × amps for each to get its maximum output in watts.
3. In your thermostat's app or settings screen, find its wiring report (many smart thermostats show
   which terminals are connected) and note whether a C wire is present.
4. List every other low-voltage system you can see (doorbell, cameras, alarm keypad, coax, network
   jacks) in a table: system, power source, cable type.
Keep the table: part 2 adds network cabling and PoE to it.

## Bridges
This is the bridge between the elec and net fields: Ohm's law (watts = volts × amps) sizes these power
supplies, and the same supervised-loop idea that protects an alarm zone shows up in security as
tamper detection. Building automation and OT security, two of your higher career priorities, are mostly
low-voltage control wiring with a network attached.

## Summary
- Low voltage = doorbells, thermostats, alarms, cameras, network and AV: where electrical and IT work meet.
- Class 2 circuits are fed by listed, energy-limited power sources, so lighter wiring is allowed; NEC 2023 Article 725 (cables in 722).
- Keep Class 2 wiring separated from power wiring.
- Doorbells use a small transformer; thermostats use the HVAC 24 V control circuit (C wire = constant power); alarms use supervised loops and battery backup.
- Fire alarm systems are a separate, specialist area (Article 760, NFPA 72).
