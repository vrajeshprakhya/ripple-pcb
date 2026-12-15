from skidl import *

# ---------------- Nets ----------------
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
gate  = Net("GATE")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD  = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# ---------------- P-MOSFET reverse-polarity switch ----------------
# Source -> VIN, Drain -> VOUT, Gate -> gate divider
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin          # All Source pins to VIN
q1[5, 6, 7, 8, 9] += vout   # All Drain pins to VOUT
q1[4] += gate               # Gate

# ---------------- Gate voltage divider (R1/R2 = 10k) ----------------
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vin += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# ---------------- TVS / reverse-polarity clamp ----------------
# Schottky clamp from GND to VIN (anode=GND, cathode=VIN)
d1 = D_SOD(value="BAT165")
d1[2] += gnd                # Anode
d1[1] += vin                # Cathode

# ---------------- Indicator LED with series resistor ----------------
r3 = R_0805(value="1k")
d2 = D_SOD(value="BAT165")
vout += r3[1]
r3[2] += d2[2]              # LED anode
d2[1] += gnd                # LED cathode

# ---------------- Decoupling ----------------
c1 = C_0805(value="100nF")
vout += c1[1]
c1[2] += gnd

ERC()
