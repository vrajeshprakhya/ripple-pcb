from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# Crystal: pins 1 and 2 are the terminals
xtal = Part("test", "Crystal", footprint="test:Crystal")
# Load capacitors (22pF is common for 8MHz)
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")
# Damping resistor to prevent overdriving the crystal
rd = R_0805(value="47")

# Connections
# Crystal connected between XIN and the damping resistor
xtal[1] += xin
xtal[2] += rd[1]

# Damping resistor connected to XOUT
rd[2] += xout

# Load capacitors to ground
xin += c1[1]
c1[2] += gnd

xout += c2[1]
c2[2] += gnd

ERC()
