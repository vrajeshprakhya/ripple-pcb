from skidl import *

# Nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Load capacitors (one per oscillator pin, to ground)
c1 = C_0805(value="100nF")   # XIN-side load capacitor
c2 = C_0805(value="100nF")   # XOUT-side load capacitor

# Series damping resistor
r1 = R_0805(value="1k")

# Damping resistor in series with C1 on the XIN side
xin += r1[1]
r1[2] += c1[1]
c1[2] += gnd

# Load capacitor C2 from XOUT to GND
xout += c2[1]
c2[2] += gnd

ERC()
