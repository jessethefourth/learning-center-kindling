---
id: lesson.math_logic_boolean
topic: math.logic_boolean
title: "Binary, hex and logic: the language under subnetting"
est_minutes: 40
sources:
  - https://www.rfc-editor.org/rfc/rfc791
  - https://www.rfc-editor.org/rfc/rfc4291
---

## Learn
Computers store everything as **bits**: on or off, 1 or 0. Think of a row of light switches.
Eight switches in a row make one **byte**, and each switch is worth a different amount:

| Switch | 8th | 7th | 6th | 5th | 4th | 3rd | 2nd | 1st |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Worth | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

To read a byte, add up the values of the switches that are on. `11000000` = 128 + 64 = **192**.
All eight on, `11111111`, = **255**, the biggest number one byte can hold. That's why every part of an
IPv4 address like `192.168.1.10` is between 0 and 255: each part is one byte (RFC 791).

**Decimal to binary:** go left to right. Does 128 fit? If so, write 1 and subtract it. Then try 64,
and so on down to 1.
Example: 168 → 128 fits (40 left) → 64 doesn't (0) → 32 fits (8 left) → 16 no → 8 fits (0 left)
→ 4, 2, 1 no. That gives `10101000`.

**Hexadecimal (hex)** is a shorthand: one hex digit stands for exactly 4 bits. The digits are 0–9, then
A = 10, B = 11, C = 12, D = 13, E = 14 and F = 15. So `1111` = F, and the byte `11111111` = `FF` = 255.
`1010 1000` = `A8` = 168. You'll see hex in MAC addresses (`3c:52:82:1a:9f:04`) and in IPv6 addresses,
which are written as eight groups of four hex digits (RFC 4291).

**Boolean logic** is the math of on and off:
- **AND**: 1 only if *both* inputs are 1. Two switches **in series**: the lamp lights only if both are closed.
- **OR**: 1 if *either* input is 1. Two switches **in parallel**.
- **NOT**: flips it. A normally-closed contact.

Subnetting is mostly AND. A computer finds its network by ANDing its address with the subnet mask, bit
by bit. Wherever the mask has a 1, the address bit passes through. Wherever the mask has a 0, the
result is 0.

## Example
Address `192.168.1.77`, mask `255.255.255.192`. Only the last byte matters, because the mask is all
ones in the first three:
```
77  = 0100 1101
192 = 1100 0000
AND = 0100 0000  = 64
```
So the network is `192.168.1.64`. The same AND that a PLC uses to combine contacts is the one a router
uses to sort traffic.

## Practice
1. Convert 10, 100 and 224 to binary.
2. Convert `11110000` and `00011111` to decimal.
3. What's `C0` in decimal? (C = 12, so 12 × 16 + 0.)
4. AND `1011 0110` with `1111 0000`.

*Answers:* `00001010`, `01100100`, `11100000` · 240, 31 · 192 · `1011 0000`.

## Apply it
Run `ip addr` in a terminal. Find your computer's IPv4 address and its `/` number (for example `/24`).
Write the last byte of your address in binary, then do the AND with the mask by hand. Check your answer
against what `ip route` shows as your local network.

## Bridges
Subnet masks and PLC ladder logic both run on Boolean logic: an AND of an IP address and a mask gives the network, and a rung of ladder logic is an AND/OR expression controlling a motor.

## Summary
- A byte is 8 bits, worth 128 down to 1. That's why IPv4 parts run from 0 to 255.
- One hex digit is 4 bits. F = 15, FF = 255.
- AND is series, OR is parallel. A network address is the IP address ANDed with its mask.
