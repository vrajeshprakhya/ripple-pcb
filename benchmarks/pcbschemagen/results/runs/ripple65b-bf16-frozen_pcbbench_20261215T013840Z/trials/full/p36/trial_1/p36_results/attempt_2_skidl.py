from skidl import *

# Define nets
XIN = Net("XIN")
XOUT = Net("XOUT")
GND = Net("GND")
XIN_INT = Net("XIN_INT")  # Internal node between damping resistor and crystal

# Crystal oscillator (8 MHz Pierce)
u1 = Part("test", "CRYSTAL", footprint="test:CRYSTAL")
u1[1] += XIN_INT
u1[2] += XOUT

# Damping resistor (1k)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1k")
r1[1] += XIN
r1[2] += XIN_INT

# Load capacitors (10pF each)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="10pF")
c2 = C_0805(value="10pF")
c1[1] += XIN
c1[2] += GND
c2[1] += XOUT
c2[2] += GND

ERC()
