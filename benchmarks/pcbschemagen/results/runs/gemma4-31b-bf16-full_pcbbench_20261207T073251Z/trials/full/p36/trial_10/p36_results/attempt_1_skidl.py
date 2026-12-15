from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal - treated as a part with 2 pins
# Footprint matches part name as per instructions
xtal = Part("test", "XTAL_8MHz", footprint="test:XTAL_8MHz")

# Load Capacitors (22pF is typical for 8MHz)
cl1 = C_0805(value="22pF")
cl2 = C_0805(value="22pF")

# Series Damping Resistor
rs = R_0805(value="1k")

# Connections
# Crystal Pin 1 to XIN
xtal[1] += xin

# Crystal Pin 1 to Load Cap 1 to GND
xin += cl1[1]
cl1[2] += gnd

# Crystal Pin 2 to Series Resistor to XOUT
xtal[2] += rs[1]
rs[2] += xout

# Crystal Pin 2 to Load Cap 2 to GND
xtal[2] += cl2[1]
cl2[2] += gnd

ERC()
