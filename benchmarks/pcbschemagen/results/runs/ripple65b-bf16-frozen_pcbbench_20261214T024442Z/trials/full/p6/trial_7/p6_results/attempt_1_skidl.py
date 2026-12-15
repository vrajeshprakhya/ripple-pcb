from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
fb = Net("FB")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# Passives
r1 = R_0805(value="30k")   # Feedback top resistor
r2 = R_0805(value="10k")   # Feedback bottom resistor
c1 = C_0805(value="10uF")  # Input bulk capacitor
c2 = C_0805(value="100nF") # Input decoupling capacitor
c3 = C_0805(value="10uF")  # Output capacitor
c4 = C_0805(value="100nF") # Bootstrap capacitor
l1 = L_0805(value="10uH")  # Inductor

# IC connections
u1[1] += gnd          # GND
u1[2] += vout         # SW -> VOUT
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN -> NC (floating, defaults to enabled)
u1[6] += c4[1]        # BOOT -> bootstrap cap

# Input capacitors
vin += c1[1]
c1[2] += gnd
vin += c2[1]
c2[2] += gnd

# Inductor
vin += l1[1]
l1[2] += vout

# Output capacitor
vout += c3[1]
c3[2] += gnd

# Feedback divider
vout += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# Bootstrap capacitor
c4[2] += vout

ERC()
