from skidl import *

# Nets
vin  = Net("VIN")
vref = Net("VREF")
gnd  = Net("GND")

# REF3033 precision 3.3V voltage reference (SOT-23-3)
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin    # IN  (5V supply input)
u1[2] += vref   # OUT (3.3V reference output)
u1[3] += gnd    # GND

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input RC filter: series resistor + decoupling capacitor
r1 = R_0805(value="1k")
c1 = C_0805(value="100nF")

# Output decoupling capacitor
c2 = C_0805(value="100nF")

# Connections
vin  += r1[1]              # VIN -> series resistor
r1[2] += u1[1]             # resistor -> REF3033 IN
c1[1] += u1[1]             # input decoupling from IN pin
c1[2] += gnd               # ...to GND
c2[1] += u1[2]             # output decoupling from OUT pin
c2[2] += gnd               # ...to GND

ERC()
