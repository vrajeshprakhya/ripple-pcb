from skidl import *

# Define Nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal Component
# Using a generic Part for the Crystal as it's the core of the oscillator
xtal = Part("test", "Crystal", value="8MHz", footprint="test:Crystal")

# Load Capacitors
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

# Series Damping Resistor
rs1 = R_0805(value="1k")

# Connections
# XIN side: Crystal pin 1 and Load Cap 1
xin += xtal[1]
xin += c1[1]
c1[2] += gnd

# XOUT side: Crystal pin 2 -> Series Resistor -> XOUT node
xtal[2] += rs1[1]
rs1[2] += xout

# Load Cap 2 connected to XOUT node
xout += c2[1]
c2[2] += gnd

ERC()
