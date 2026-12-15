from skidl import *

# Nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r1 = R_0805(value="1k")      # Series damping resistor
c1 = C_0805(value="12pF")    # Load capacitor for XIN
c2 = C_0805(value="12pF")    # Load capacitor for XOUT
x1 = Part("test", "CRYSTAL", footprint="test:CRYSTAL")  # 8 MHz crystal

# Connections
xin += r1[1]
r1[2] += x1[1]
x1[2] += xout
c1[1] += xin
c1[2] += gnd
c2[1] += xout
c2[2] += gnd

ERC()
