from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# Since XTAL is not in the 'test' library, we use the generic 'R' part 
# from 'test' but override the value and footprint to represent the crystal.
xtal = Part("test", "R", value="8MHz", footprint="test:XTAL")

# Load capacitors
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

# Series damping resistor
rs = R_0805(value="1k")

# Connections
# XIN path: MCU XIN -> Crystal Pin 1 -> C1 -> GND
xin += xtal[1]
xin += c1[1]
c1[2] += gnd

# XOUT path: MCU XOUT -> Rs -> Crystal Pin 2 -> C2 -> GND
xout += rs[1]
rs[2] += xtal[2]
rs[2] += c2[1]
c2[2] += gnd

ERC()
