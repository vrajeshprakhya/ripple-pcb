from skidl import *

# Nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Series damping resistor (1k)
r1 = Part("test", "R", value="1k", footprint="test:R_0805")

# Crystal oscillator (8MHz)
x1 = Part("test", "CRYSTAL", footprint="test:CRYSTAL")
x1[1] += xin
x1[2] += r1[1]
r1[2] += xout

# Load capacitors (22pF)
c1 = Part("test", "C", value="22pF", footprint="test:C_0805")
c1[1] += xin
c1[2] += gnd

c2 = Part("test", "C", value="22pF", footprint="test:C_0805")
c2[1] += x1[2]
c2[2] += gnd

ERC()
