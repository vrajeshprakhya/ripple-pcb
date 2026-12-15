from skidl import *

# Nets
vin  = Net("VIN")
vref = Net("VREF")
gnd  = Net("GND")

# IC
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin      # placeholder, will be overridden by series resistor
u1[1] += NC       # not used, will be connected properly below

# Actually connect properly:
# Remove the previous connection by re-declaring? In SKiDL, we can just connect again.
# Better to define fresh:
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors
r1 = R_0805(value="1k")
r2 = R_0805(value="1k")

# Capacitors
c1 = C_0805(value="100nF")
c2 = C_0805(value="10uF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="10uF")

# Input filtering: VIN -> R1 -> REF3033 IN
vin += r1[1]
r1[2] += u1[1]

# Input decoupling: 100nF and 10uF from IN to GND
u1[1] += c1[1]
c1[2] += gnd
u1[1] += c2[1]
c2[2] += gnd

# Output filtering: REF3033 OUT -> R2 -> VREF
u1[2] += r2[1]
r2[2] += vref

# Output decoupling: 100nF and 10uF from VREF to GND
vref += c3[1]
c3[2] += gnd
vref += c4[1]
c4[2] += gnd

# Ground connection
u1[3] += gnd

ERC()
