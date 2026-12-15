from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate crystal
crystal = Part("test", "CRYSTAL", footprint="test:CRYSTAL")

# Instantiate components
r1 = R_0805(value="1k")
c1 = C_0805(value="12pF")
c2 = C_0805(value="12pF")

# Connections
xin += r1[1]
r1[2] += crystal[1]
crystal[2] += xout
xin += c1[1]
c1[2] += gnd
xout += c2[1]
c2[2] += gnd

ERC()
