from skidl import *

# Define nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates for passives as defined in the available components
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal: Using the R template because it is a 2-pin passive 
# and "XTAL" is not in the "test" library.
xtal = R_0805(value="8MHz")

# Series damping resistor
rs1 = R_0805(value="1k")

# Load capacitors
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

# Connections
# XOUT -> Crystal -> Resistor -> XIN
xout += xtal[1]
xtal[2] += rs1[1]
rs1[2] += xin

# Load capacitors to GND
xin  += c1[1]
c1[2] += gnd

xout += c2[1]
c2[2] += gnd

ERC()
