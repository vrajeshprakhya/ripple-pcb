from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal component
# Using a generic Part for the crystal since it's a 2-pin passive
crystal = Part("test", "Crystal", value="8MHz", footprint="test:Crystal")

# Load capacitors
cl1 = C_0805(value="22pF")
cl2 = C_0805(value="22pF")

# Series damping resistor
rs = R_0805(value="47")

# Connections
# Crystal connects between XIN and the internal oscillator node
crystal[1] += xin
crystal[2] += Net("XTAL_OUT_NODE")

# Load capacitor 1: XIN to GND
cl1[1] += xin
cl1[2] += gnd

# Load capacitor 2: Crystal output node to GND
cl2[1] += Net("XTAL_OUT_NODE")
cl2[2] += gnd

# Series resistor: Crystal output node to XOUT net
rs[1] += Net("XTAL_OUT_NODE")
rs[2] += xout

ERC()
