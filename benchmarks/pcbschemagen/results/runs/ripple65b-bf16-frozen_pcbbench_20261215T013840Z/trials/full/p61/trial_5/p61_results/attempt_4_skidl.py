from skidl import *

# ---------------- Nets ----------------
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
gate = Net("GATE")

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Input transient clamp (Schottky) ----------------
# d1: anode (pin 2) -> GND, cathode (pin 1) -> VIN.
# Reverse-biased at +12V; conducts to clamp negative transients.
d1 = Part("test", "D", footprint="test:D_SOD123")
d1[2] += gnd      # anode
d1[1] += vin      # cathode

# ---------------- P-MOSFET pass element ----------------
# Source -> VOUT, Drain -> VIN, Gate -> divider tap.
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vout      # all Source pins
q1[5, 6, 7, 8, 9] += vin # all Drain pins (incl. tab pin 9)
q1[4] += gate            # Gate

# ---------------- Gate voltage divider (100k / 100k) ----------------
r1 = R_0805(value="100k")  # VOUT -> gate
r2 = R_0805(value="100k")  # gate -> GND
vout += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# ---------------- Output decoupling ----------------
c1 = C_0805(value="100nF")
c1[1] += vout
c1[2] += gnd

# ---------------- Indicator (Schottky + 1k series resistor) ----------------
r_led = R_0805(value="1k")
vout += r_led[1]
r_led[2] += d2_anode_net
d2_anode_net = Net("D2_ANODE")
# Rebuild cleanly: resistor -> anode, cathode -> GND
r_led[2] += d2_anode_net
d2 = Part("test", "D", footprint="test:D_SOD123")
d2[2] += d2_anode_net   # anode
d2[1] += gnd            # cathode

ERC()
