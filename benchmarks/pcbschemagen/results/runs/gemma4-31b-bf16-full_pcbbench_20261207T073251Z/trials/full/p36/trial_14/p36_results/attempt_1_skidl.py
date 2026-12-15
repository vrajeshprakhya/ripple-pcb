from skidl import *

# Define nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal component (treated as a 2-pin passive device)
# Using "XTAL" as the part name, footprint matches part name
xtal = Part("test", "XTAL", footprint="test:XTAL")

# Series damping resistor to prevent crystal overdriving
rs = R_0805(value="1k")

# Load capacitors
cl1 = C_0805(value="22pF")
cl2 = C_0805(value="22pF")

# Connections
# Path: XOUT -> Crystal -> Resistor -> XIN
xout += xtal[1]
xtal[2] += rs[1]
rs[2] += xin

# Load capacitors to ground
xin  += cl1[1]
cl1[2] += gnd

xout += cl2[1]
cl2[2] += gnd

ERC()
