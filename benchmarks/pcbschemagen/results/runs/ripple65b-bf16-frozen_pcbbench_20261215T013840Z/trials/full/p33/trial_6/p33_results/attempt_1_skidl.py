from skidl import *

# Nets
vin = Net("VIN")
gnd = Net("GND")
vref = Net("VREF")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC: REF3033 (3.3V precision reference)
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Passives
r1 = R_0805(value="1k")      # Input series resistor
r2 = R_0805(value="1k")      # Output series resistor
c1 = C_0805(value="100nF")   # Input decoupling/filter capacitor
c2 = C_0805(value="100nF")   # Output filter capacitor
c3 = C_0805(value="100nF")   # Output decoupling capacitor

# Input path: VIN -> r1 -> u1[1] (IN)
vin += r1[1]
r1[2] += u1[1]

# Input decoupling: u1[1] to GND via c1
c1[1] += u1[1]
c1[2] += gnd

# IC ground
u1[3] += gnd

# Output path: u1[2] (OUT) -> r2 -> VREF
u1[2] += r2[1]
r2[2] += vref

# Output filter: VREF to GND via c2
c2[1] += vref
c2[2] += gnd

# Output decoupling: u1[2] to GND via c3
c3[1] += u1[2]
c3[2] += gnd

ERC()
