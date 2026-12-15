from skidl import *

# Nets
vin  = Net("VIN")
vref = Net("VREF")
gnd  = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Voltage reference IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Input filter components
r1 = R_0805(value="100")
c1 = C_0805(value="100nF")
c2 = C_0805(value="1uF")

# Output filter components
r2 = R_0805(value="100")
c5 = C_0805(value="100nF")

# Direct output decoupling components (OUT pin to GND)
c3 = C_0805(value="100nF")
c4 = C_0805(value="10uF")

# ---- Input path: VIN -> R1 -> U1[1] (IN) ----
vin += r1[1]
r1[2] += u1[1]

# Input decoupling: C1 (100nF) and C2 (1uF) from IN to GND
u1[1] += c1[1]
c1[2] += gnd
u1[1] += c2[1]
c2[2] += gnd

# ---- Output path: U1[2] (OUT) -> R2 -> VREF ----
u1[2] += r2[1]
r2[2] += vref

# Output filter cap at VREF node
vref += c5[1]
c5[2] += gnd

# ---- Direct output decoupling: C3 (100nF) and C4 (10uF) from OUT to GND ----
u1[2] += c3[1]
c3[2] += gnd
u1[2] += c4[1]
c4[2] += gnd

# ---- Ground: U1[3] (GND) ----
u1[3] += gnd

ERC()
