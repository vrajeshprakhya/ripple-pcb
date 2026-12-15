from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")
fb = Net("FB")
boot = Net("BOOT")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd      # GND
u1[2] += sw       # SW
u1[3] += vin      # VIN
u1[4] += fb       # FB
u1[5] += NC       # EN floating -> NC
u1[6] += boot     # BOOT

# Passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="30k")  # Feedback top resistor
r2 = R_0805(value="10k")  # Feedback bottom resistor

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100uF")  # Input bulk capacitor
c2 = C_0805(value="100nF")  # Bootstrap capacitor
c3 = C_0805(value="100nF")  # IC decoupling capacitor
c4 = C_0805(value="100uF")  # Output bulk capacitor

L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
l1 = L_0805(value="10uH")   # Buck inductor

# Connections
# Input: VIN to u1[3], c1, c3
vin += u1[3]
vin += c1[1]
c1[2] += gnd
vin += c3[1]
c3[2] += gnd

# Inductor: between SW and VOUT
sw += l1[1]
l1[2] += vout

# Output capacitor: VOUT to GND
vout += c4[1]
c4[2] += gnd

# Feedback divider: VOUT -> r1 -> fb -> r2 -> GND
vout += r1[1]
r1[2] += fb
fb += u1[4]
fb += r2[1]
r2[2] += gnd

# Bootstrap capacitor: BOOT to SW
boot += c2[1]
c2[2] += sw

# Ground connections
gnd += u1[1]
gnd += c1[2]
gnd += c3[2]
gnd += c4[2]
gnd += r2[2]

# SW connections
sw += u1[2]
sw += l1[1]
sw += c2[2]

ERC()
