---
id: lesson.net_cloud_modern.part1
topic: net.cloud_modern
part: 1
title: "Cloud concepts and connectivity"
est_minutes: 40
objectives: [cert.comptia_network_plus:1.3]
sources:
  - https://csrc.nist.gov/pubs/sp/800/145/final
  - https://www.etsi.org/technologies/nfv
  - https://docs.aws.amazon.com/vpc/latest/userguide/how-it-works.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
  - https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/securitylists.htm
  - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html
  - https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html
---

## Learn
"The cloud" is someone else's data center that you rent through a web page or an API (an
**application programming interface**: a way for programs, not people, to send commands). The network
pieces you know from A+ (routers, firewalls, NAT, VPNs) are all still there; they're just **software you
configure** instead of boxes you rack.

**NFV (network functions virtualization)** is the idea underneath: a router, firewall or load balancer
runs as software on ordinary servers instead of as dedicated hardware. A virtual firewall can be created in
a minute and deleted when you're done.

**The building blocks** (names follow AWS, the most common; other providers use similar ones):

| Piece | What it is | On-premises equivalent |
| --- | --- | --- |
| **VPC** (virtual private cloud) | Your own private, isolated network inside the provider's cloud. You pick its address range (e.g. `10.0.0.0/16`) and split it into subnets. | Your LAN and its subnets |
| **Network security group** | Firewall rules attached to individual instances (virtual machines) or their network interfaces. **Stateful**: it remembers an allowed outgoing connection and lets the reply back automatically. | A host firewall on each server |
| **Network security list** | Firewall rules applied to a whole **subnet** (Oracle Cloud's term; AWS calls its version a **network ACL**, which is **stateless**, so replies need their own rule). | An ACL on the router interface for that subnet |
| **Internet gateway** | Connects a VPC to the internet in both directions. A subnet whose route table points to it is a **public subnet**. | Your edge router |
| **NAT gateway** | Lets instances in a **private subnet** start connections out to the internet (to download updates) while blocking connections that start from outside. | Your home router's NAT |

**Getting from your office to the cloud** (cloud connectivity options):
- **VPN:** an encrypted IPsec tunnel across the public internet to the VPC. Quick and cheap to set up, but
  performance depends on the internet.
- **Direct Connect:** a private, dedicated circuit from your site (or a colocation facility) into the
  provider's network, not over the internet. Steadier latency and bandwidth, takes longer to provision.
  "Direct Connect" is AWS's product name; Azure calls the equivalent ExpressRoute.

**Deployment models** (NIST SP 800-145):
- **Public cloud:** shared infrastructure owned by a provider, open to any customer.
- **Private cloud:** cloud-style infrastructure used by one organization (in its own data center or hosted).
- **Hybrid cloud:** two or more of these joined together, e.g. a bank keeps its core ledger in a private
  cloud and runs its marketing site in a public one, connected by VPN or Direct Connect.

**Service models** answer "how much do *you* manage?". Banking analogy: IaaS is renting an empty vault
(you bring the shelves, the locks and the ledger), PaaS is renting a furnished branch (you just bring the
staff), SaaS is using someone else's bank entirely (you just log in).

| Model | Provider runs | You run | Example |
| --- | --- | --- | --- |
| **IaaS** (infrastructure as a service) | Hardware, network, virtualization | OS, patches, apps, data | A virtual machine in a VPC |
| **PaaS** (platform as a service) | All of the above plus OS and runtime | Your code and data | A managed database or app hosting service |
| **SaaS** (software as a service) | Everything | Your accounts and data | Webmail, Microsoft 365 |

The more the provider runs, the less you can misconfigure, but also the less you control. In every model
you remain responsible for your data and who can access it.

**Three properties to tell apart:**
- **Scalability:** the *ability* to grow to handle more load, either **vertically** (a bigger server) or
  **horizontally** (more servers).
- **Elasticity:** growing *and shrinking automatically* as demand changes, minute by minute, so you only pay
  for what you use. Scalability is the capacity; elasticity is it happening on its own.
- **Multitenancy:** many customers ("tenants") share the same physical hardware, kept apart by
  software isolation. It's what makes public cloud efficient, and it's why isolation bugs matter.

## Example
Design a VPC for a small web app with a database.
1. Create a VPC `10.0.0.0/16`.
2. Make a **public subnet** `10.0.1.0/24` and route `0.0.0.0/0` (everything) to the **internet gateway**.
   Put the web server here.
3. Make a **private subnet** `10.0.2.0/24` with its default route pointing to a **NAT gateway** that sits in
   the public subnet. Put the database here: it can fetch updates but nobody on the internet can reach it.
4. **Security group** on the web server: allow TCP 443 from anywhere. Security group on the database: allow
   its port only from the web server's security group, nothing else.
5. **Network ACL / security list** on the private subnet as a second layer: deny everything from the internet.
6. The office connects with a site-to-site **VPN** for admin work; if traffic grows, upgrade to **Direct Connect**.
7. Put the web servers in an auto-scaling group: **elastic** at busy times, shrinking at night.

## Practice
1. A VM in a private subnet must download OS updates but must never accept inbound connections from the
   internet. What does its route point to?
2. You manage the OS and patches, the provider manages the hardware. Which service model?
3. A site adds servers automatically at 9 a.m. and removes them at 6 p.m. Which property is that?
4. Which filters at the subnet level: a security group or a security list / network ACL?
5. A trading firm needs consistent, low-latency, non-internet connectivity to its VPC. VPN or Direct Connect?

*Answers:* a NAT gateway · IaaS · elasticity · a security list / network ACL (security groups attach to instances) · Direct Connect

## Apply it
No cloud account needed. On your laptop:
1. List five services you use and sort them into SaaS, PaaS or IaaS (your email is SaaS; a rented VPS
   would be IaaS).
2. Find where one SaaS service lives: `dig +short <a-site-you-use>` then `whois <one-of-those-IPs> | grep -i -E 'orgname|netname'`.
   Many will belong to a big cloud or CDN provider: multitenancy in action.
3. Your home router is a tiny "VPC": run `ip route` and spot your default route (your "internet gateway").
   Your router also does NAT for every device, like a NAT gateway. Sketch your home network using the VPC
   diagram from the Example and mark which parts are "public" and "private".

## Bridges
In FinTech, hybrid cloud plus Direct Connect is common: card data stays in tightly controlled private
systems while customer-facing apps scale in public cloud, and security groups are a key PCI DSS
segmentation control there. For OT, cloud connectivity is how factory data reaches analytics platforms,
usually one way, out through a NAT gateway or broker, never straight in.

## Summary
- NFV turns routers and firewalls into software; a VPC is your private network in the cloud.
- Security groups are stateful, per instance; security lists / network ACLs filter per subnet.
- Internet gateway = two-way internet for public subnets; NAT gateway = outbound-only for private subnets.
- Connect with VPN (over the internet) or Direct Connect (private circuit); deploy public, private or hybrid.
- IaaS, PaaS, SaaS shift management to the provider; scalability is capacity, elasticity is automatic, multitenancy is sharing.
