from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Resistors for feedback divider
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")

# Capacitors
c1 = C_0805(value="10uF")   # input bulk
c2 = C_0805(value="100nF")  # decoupling
c3 = C_0805(value="100nF")  # bootstrap
c4 = C_0805(value="10uF")   # output

# Inductor
l1 = L_0805(value="10uH")

# Connections
# IC pins
u1[1] += gnd          # GND
u1[2] += l1[1]        # SW to inductor
u1[3] += vin          # VIN
u1[4] += r1[1]        # FB to top of divider
u1[4] += r2[1]        # FB to bottom of divider
u1[5] += NC           # EN to NC (floating = enabled)
u1[6] += c3[1]        # BOOT to bootstrap cap

# Feedback divider
r1[2] += vout
r2[2] += gnd

# Inductor to output
l1[2] += vout

# Input bulk cap
c1[1] += vin
c1[2] += gnd

# Decoupling cap (100nF between VIN and GND)
c2[1] += u1[3]
c2[2] += gnd

# Bootstrap cap (between BOOT and SW)
c3[2] += u1[2]

# Output cap
c4[1] += vout
c4[2] += gnd

ERC()
