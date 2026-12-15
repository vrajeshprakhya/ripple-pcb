from skidl import *

# ============================================================
#  Reverse-polarity protection : P-MOSFET + gate divider
#  + TVS clamp + indicator LED   (VIN=12V -> VOUT=12V)
# ============================================================

# ---------------- Nets ----------------
vin   = Net("VIN")
gnd   = Net("GND")
vout  = Net("VOUT")
vgate = Net("VGATE")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_D    = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# ---------------- 1) Input TVS / transient clamp ----------------
# Schottky : pin1 = cathode -> VIN , pin2 = anode -> GND
d_tvs = D_D(value="TVS")
d_tvs[1] += vin
d_tvs[2] += gnd

# ---------------- 2) P-MOSFET pass element ----------------
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vout      # Source pins  -> VOUT
q1[4]       += vgate     # Gate         -> divider
q1[5, 6, 7, 8, 9] += vin # Drain pins   -> VIN

# ---------------- 3) Gate voltage divider ----------------
# R1 : VOUT -> gate ; R2 : gate -> GND   => Vgs = -VOUT/2 (ON)
r1 = R_0805(value="10k")
r1[1] += vout
r1[2] += vgate

r2 = R_0805(value="10k")
r2[1] += vgate
r2[2] += gnd

# ---------------- 4) Indicator LED ----------------
# LED lights only when VOUT is positive (forward polarity)
d_led = D_D(value="LED")
r3   = R_0805(value="1k")
r3[1] += vout
r3[2] += d_led[2]        # anode
d_led[1] += gnd          # cathode

# ---------------- 5) Output bulk / decoupling ----------------
c1 = C_0805(value="100nF")
c1[1] += vout
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vout
c2[2] += gnd

ERC()
