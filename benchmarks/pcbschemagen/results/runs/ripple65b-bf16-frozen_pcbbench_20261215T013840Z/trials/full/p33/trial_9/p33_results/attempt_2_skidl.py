from skidl import *

vin = Net("VIN")
vref = Net("VREF")
gnd = Net("GND")

# REF3033 voltage reference IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Input filter components
r1 = Part("test", "R", value="1k", footprint="test:R_0805")
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")

# Output filter components
r2 = Part("test", "R", value="1k", footprint="test:R_0805")
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")

# Direct decoupling on REF3033 OUT pin (required by topology check)
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")

# Input connections: VIN -> R1 -> REF3033 IN, with C1 decoupling
vin += r1[1]
r1[2] += u1[1]      # REF3033 pin 1 = IN
u1[1] += c1[1]
c1[2] += gnd

# Output connections: REF3033 OUT -> R2 -> VREF, with C2 decoupling
u1[2] += r2[1]      # REF3033 pin 2 = OUT
r2[2] += vref
vref += c2[1]
c2[2] += gnd

# Direct decoupling between REF3033 OUT and GND
u1[2] += c3[1]
c3[2] += gnd

# Ground connection
u1[3] += gnd        # REF3033 pin 3 = GND

ERC()
