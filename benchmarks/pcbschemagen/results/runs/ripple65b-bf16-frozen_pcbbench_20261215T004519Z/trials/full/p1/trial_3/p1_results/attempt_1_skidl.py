from skidl import *

# Nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor divider: 60V -> ~3.16V
r1 = R_0805(value="180k")   # top resistor
r2 = R_0805(value="10k")    # bottom resistor

# Output filter / decoupling capacitor
c1 = C_0805(value="100nF")

# Connections
vin    += r1[1]
r1[2]  += r2[1]
r2[2]  += vsense

c1[1]  += vsense
c1[2]  += gnd

ERC()
