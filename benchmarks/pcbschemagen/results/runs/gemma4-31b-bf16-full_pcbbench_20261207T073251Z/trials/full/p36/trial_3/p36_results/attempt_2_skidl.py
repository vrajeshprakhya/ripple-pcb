from skidl import *

# Define nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate the Crystal as a generic part from the test library
# Using "XTAL" as the part name and a corresponding footprint
xtal = Part("test", "XTAL", footprint="test:XTAL", value="8MHz")

# Load Capacitors
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

# Series Damping Resistor
rs = R_0805(value="1k")

# Connections
# Path: XIN -> Crystal -> Rs -> XOUT
xin  += xtal[1]
xtal[2] += rs[1]
rs[2]   += xout

# Load capacitors connected from the oscillator nodes to ground
xin  += c1[1]
c1[2] += gnd

xout += c2[1]
c2[2] += gnd

ERC()
