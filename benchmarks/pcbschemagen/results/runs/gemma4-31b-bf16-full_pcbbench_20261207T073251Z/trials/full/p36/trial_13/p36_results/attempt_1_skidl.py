from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal Component
# Using the "test" library as requested. 
# A crystal is essentially a 2-pin passive device.
XTAL = Part("test", "XTAL", footprint="test:XTAL", value="8MHz")

# Instantiate components
r_damping = R_0805(value="1k")
c_load1 = C_0805(value="22pF")
c_load2 = C_0805(value="22pF")

# Connections
# XOUT -> Damping Resistor -> Crystal Pin 1
xout += r_damping[1]
r_damping[2] += XTAL[1]

# Crystal Pin 1 -> Load Cap 1 -> GND
XTAL[1] += c_load1[1]
c_load1[2] += gnd

# Crystal Pin 2 -> XIN
XTAL[2] += xin

# Crystal Pin 2 -> Load Cap 2 -> GND
XTAL[2] += c_load2[1]
c_load2[2] += gnd

ERC()
