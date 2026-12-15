from skidl import *

# ==================== Nets ====================
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
gate = Net("GATE")

# ==================== Templates ====================
R_0805   = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805   = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# ==================== Pass MOSFET (Reverse Polarity Protection) ====================
# P-channel topology: Source -> VIN, Drain -> VOUT
u1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
u1[1, 2, 3] += vin      # All Source pins -> VIN
u1[5, 6, 7, 8, 9] += vout  # All Drain pins -> VOUT
u1[4] += gate           # Gate -> divider midpoint

# ==================== Gate Voltage Divider ====================
# VIN --[r1]-- GATE --[r2]-- GND   =>  gate = VIN/2
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
r1[1] += vin
r1[2] += gate
r2[1] += gate
r2[2] += gnd

# ==================== TVS / Transient Clamp ====================
# Cathode (pin 1) to VIN, Anode (pin 2) to GND
d1 = D_BAT165(value="BAT165")
d1[1] += vin
d1[2] += gnd

# ==================== Indicator LED ====================
# Anode (pin 2) -> VOUT, Cathode (pin 1) -> r3 -> GND
d2 = D_BAT165(value="LED")
r3 = R_0805(value="1k")
d2[2] += vout
d2[1] += r3[1]
r3[2] += gnd

# ==================== Decoupling Capacitors ====================
c1 = C_0805(value="100nF")
c1[1] += vout
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vin
c2[2] += gnd

ERC()
