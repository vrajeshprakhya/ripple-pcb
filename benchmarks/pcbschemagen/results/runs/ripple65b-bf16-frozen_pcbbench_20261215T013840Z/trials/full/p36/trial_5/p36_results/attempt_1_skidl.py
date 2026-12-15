from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Crystal (8 MHz)
u1 = Part("test", "CRYSTAL", footprint="test:CRYSTAL")
u1[1] += xin
u1[2] += Net("CRYSTAL_OUT")

# Series damping resistor (1 kΩ)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1k")
r1[1] += u1[2]
r1[2] += xout

# Load capacitors (10 pF each)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="10pF")
c1[1] += u1[2]
c1[2] += gnd

c2 = C_0805(value="10pF")
c2[1] += u1[1]
c2[2] += gnd

ERC()
