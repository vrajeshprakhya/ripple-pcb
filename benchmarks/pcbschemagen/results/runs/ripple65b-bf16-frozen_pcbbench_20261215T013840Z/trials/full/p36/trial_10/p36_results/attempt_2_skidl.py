from skidl import *

# Nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for multiple passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 8 MHz crystal
x1 = Part("test", "CRYSTAL", footprint="test:CRYSTAL")

# Series damping resistor (1k)
r1 = R_0805(value="1k")

# Load capacitors (12pF)
c1 = C_0805(value="12pF")
c2 = C_0805(value="12pF")

# Connections
x1[1] += xin
x1[2] += r1[1]
r1[2] += xout

c1[1] += xin
c1[2] += gnd

c2[1] += xout
c2[2] += gnd

ERC()
