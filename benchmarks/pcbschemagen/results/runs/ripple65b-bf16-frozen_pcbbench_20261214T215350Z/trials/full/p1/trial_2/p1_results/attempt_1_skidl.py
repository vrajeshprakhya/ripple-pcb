from skidl import *

# Nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor divider: 60V -> 3.3V
# R1 = 56k (top), R2 = 3.3k (bottom)
r1 = R_0805(value="56k")
r2 = R_0805(value="3.3k")

# Filter capacitor at the sense node
c1 = C_0805(value="100nF")

# Connections
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

# Decoupling / filtering cap from VSENSE to GND
c1[1] += vsense
c1[2] += gnd

ERC()
