from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# Feedback divider (30k top, 10k bottom)
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")

# Inductor
l1 = L_0805(value="10uH")

# Capacitors
c1 = C_0805(value="100nF")   # IC decoupling VIN-GND
c2 = C_0805(value="10uF")    # Input bulk
c3 = C_0805(value="100nF")   # Bootstrap BOOT-SW
c4 = C_0805(value="10uF")    # Output bulk
c5 = C_0805(value="100nF")   # Output HF

# IC pin connections
u1[1] += gnd          # GND
u1[2] += sw           # SW
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN floating -> enabled
u1[6] += c3[1]        # BOOT to bootstrap cap

# Inductor: SW -> VOUT
l1[1] += sw
l1[2] += vout

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
r1[1] += vout
r1[2] += fb
r2[1] += fb
r2[2] += gnd

# Input capacitors: VIN to GND
c1[1] += vin
c1[2] += gnd
c2[1] += vin
c2[2] += gnd

# Bootstrap capacitor: BOOT (u1[6]) to SW
c3[2] += sw

# Output capacitors: VOUT to GND
c4[1] += vout
c4[2] += gnd
c5[1] += vout
c5[2] += gnd

ERC()
