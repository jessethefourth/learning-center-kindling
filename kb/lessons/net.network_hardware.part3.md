---
id: lesson.net_network_hardware.part3
topic: net.network_hardware
part: 3
title: "Topologies, architectures and the equipment room"
est_minutes: 45
objectives: [cert.comptia_network_plus:1.6, cert.comptia_network_plus:2.4]
sources:
  - https://www.cisco.com/c/en/us/td/docs/solutions/Enterprise/Campus/campover.html
  - https://www.cisco.com/c/en/us/products/collateral/switches/nexus-7000-series-switches/white-paper-c11-737022.html
  - https://datacenters.lbl.gov/sites/default/files/ASHRAE%20Thermal%20Guidelines_%20SVLG%202015.pdf
  - https://www.nfpa.org/codes-and-standards/nfpa-75-standard-development/75
---

## Learn
### Topologies: the shape of the network
- **Star / hub and spoke:** every device links to a central point. Your home switch is a star. In a
  WAN, branch offices (spokes) all connect to headquarters (hub). Simple, but the hub is a single
  point of failure.
- **Mesh:** devices link to many others. *Full mesh* links everyone to everyone (n × (n − 1) ÷ 2
  links), so it survives failures but gets expensive fast. *Partial mesh* links only the important ones.
- **Point to point:** one direct link between two sites, like a leased line or a wireless bridge.
- **Hybrid:** a mix, which is what most real networks are (stars in each building, a mesh between sites).

### Architectures: how big networks are layered
**Three-tier hierarchical model** (common on campuses):
| Layer | Job |
| --- | --- |
| **Access** | Where users plug in: edge switches, PoE, APs, VLAN assignment |
| **Distribution** | Gathers the access switches; routing between VLANs, policy, redundancy |
| **Core** | The fast backbone between distribution blocks; just moves traffic quickly |

A **collapsed core** merges core and distribution into one layer. It suits a single building that
doesn't need three tiers.

**Spine and leaf** (data centers): every **leaf** switch (where servers plug in) connects to every
**spine** switch, and leaves never connect to each other. Any server reaches any other in exactly two
switch hops (leaf → spine → leaf), so delay is predictable, and you grow by adding a leaf or a spine.

**Traffic flows:**
- **North-south:** traffic entering or leaving the data center (users and the internet to servers).
- **East-west:** traffic *between* servers inside it (web server to database). Modern apps make lots
  of east-west traffic, which is why spine and leaf replaced three tiers in data centers, and why
  security teams now inspect east-west traffic too, not just the perimeter.

### Physical installations
**Locations.** The **MDF** (main distribution frame) is the main equipment room: where the internet
connection arrives and the core switches live. Each floor or wing has an **IDF** (intermediate
distribution frame), a smaller closet holding access switches, linked back to the MDF (often by fiber).

**Racks.** Equipment height is measured in **rack units**: 1U = 1.75 in (44.45 mm). Standard racks are
19 in wide; a full-height rack is often 42U. Plan U space, depth and weight before buying.

**Airflow: port-side exhaust/intake.** Data centers use *hot and cold aisles*: equipment pulls cool air
from the cold aisle and blows hot air into the hot aisle. A switch's fans move air either front to back
or back to front, so you must order the version (port-side intake or port-side exhaust) that matches
which way its ports face in the rack. Get it wrong and it breathes its neighbour's exhaust.

**Cabling.** Long building runs end on a **patch panel** (copper) or **fiber distribution panel**, then
short patch cords connect panel to switch. Building cable stays untouched; changes happen with patch
cords. Racks and cabinets should be **lockable**, because physical access beats every password.

**Power (described, not hands-on):**
- **UPS** (uninterruptible power supply): a battery that keeps gear running through short outages and
  smooths dips, long enough for a generator to start or for a clean shutdown.
- **PDU** (power distribution unit): the power strip for a rack; managed PDUs report the load per outlet.
- **Power load:** add up the watts (or amps) of everything on a circuit and UPS, and leave headroom.
  Electricians size continuous loads so they don't run a circuit at its full rating.
- **Voltage:** gear must match the supply. US offices use 120 V; data centers often use 208 V or
  240 V circuits, which draw fewer amps for the same watts (P = V × I).

**Environment:**
- **Temperature:** too hot shortens hardware life. ASHRAE's widely used recommended inlet range is
  18–27 °C (64–81 °F).
- **Humidity:** too dry encourages static discharge; too humid risks condensation and corrosion.
  Monitor it with sensors.
- **Fire suppression:** water sprinklers ruin electronics, so server rooms often use *clean agent*
  gas systems or *pre-action* sprinklers that only fill with water after a detector confirms fire.

**Analogy (restaurant kitchen):** the MDF is the main kitchen, IDFs are the prep stations on each
floor, the patch panel is the labelled pass, and the hot/cold aisle is like never pointing the fryer
exhaust at the walk-in cooler.

## Example
A two-floor office with 120 users. Design it:
1. One building, so a **collapsed core**: two core/distribution switches in the **MDF** on floor 1.
2. Each floor gets an **IDF** with access switches; IDFs link to the MDF over multimode fiber to a
   **fiber distribution panel**, desk runs land on **patch panels**.
3. Each IDF rack is **lockable**, has a **UPS** and a metered **PDU**. Add up the switch and PoE load
   and keep the UPS well under its rating.
4. Switches are ordered with airflow that matches the room's cold aisle (port-side intake if the
   ports face the cold aisle).
5. Temperature and humidity sensors report to the monitoring system.

## Practice
1. Server-to-server traffic inside a data center: north-south or east-west?
2. How many links does a full mesh of 5 sites need?
3. A switch is 2U. How tall is that in inches?
4. Which layer of the three-tier model do users plug into?
5. Why avoid ordinary water sprinklers in a server room?

*Answers:* east-west · 10 (5 × 4 ÷ 2) · 3.5 in · access · water destroys the equipment, so clean agent or pre-action systems are used.

## Apply it
Draw your home network as a topology diagram: modem/ONT, router, any switches, APs and devices.
Label what shape it is (almost certainly a star) and where the single point of failure is. Then check
your own gear's power: read the watt rating on the router's and modem's power bricks and add them
up. That total is the load a small UPS would need to carry. (Reading labels only; don't open anything.)

## Bridges
Data center power, UPS and PDU work is where networking meets the electrician trade, and the
"data center" career path combines both. East-west traffic is also where attackers move laterally,
a core CySA+ detection topic.

## Summary
- Star/hub and spoke, mesh, point to point and hybrid describe shape. Full mesh = n(n − 1)/2 links.
- Campus: access, distribution, core (or a collapsed core). Data center: spine and leaf.
- North-south enters or leaves; east-west stays inside.
- MDF = main room, IDF = floor closet. 1U = 1.75 in. Match fan direction to the aisles; lock the racks.
- UPS rides through outages, PDU spreads power in the rack, size the load with headroom, and watch temperature, humidity and fire suppression.
