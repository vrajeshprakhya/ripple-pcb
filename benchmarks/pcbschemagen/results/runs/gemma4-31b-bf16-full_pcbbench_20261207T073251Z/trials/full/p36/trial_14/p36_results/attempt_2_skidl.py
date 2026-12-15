from skidl import *

# Define nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates for passives based on available components list
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Crystal: Using L template as a 2-terminal passive proxy for the 8MHz Crystal
xtal = L_0805(value="8MHz")

# Series damping resistor
rs = R_0805(value="1k")

# Load capacitors
cl1 = C_0805(value="22pF")
cl2 = C_0805(value="22pF")

# Connections
# The crystal is placed between XOUT and XIN (via the damping resistor)
xout += xtal[1]
xtal[2] += rs[1]
rs[2] += xin

# Load capacitors connect the oscillator pins to ground
xin  += cl1[1]
cl1[2] += gnd

xout += cl2[1]
cl2[2] += gnd

ERC()
