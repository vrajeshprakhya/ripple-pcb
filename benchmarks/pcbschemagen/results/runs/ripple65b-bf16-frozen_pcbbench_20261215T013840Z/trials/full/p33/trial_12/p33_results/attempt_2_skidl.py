from skidl import *

# Nets
vin = Net("VIN")
gnd = Net("GND")
vref = Net("VREF")

# IC: REF3033 (3.3V precision voltage reference)
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Instantiate passives
r1 = R_0805(value="1k")        # Input series resistor
c1 = C_0805(value="100nF")     # Input decoupling / filter capacitor
l1 = L_0805(value="10uH")      # Output series inductor
c2 = C_0805(value="100nF")     # Output decoupling capacitor (OUT pin to GND)
c3 = C_0805(value="100nF")     # Output filter capacitor (VREF to GND)

# Input filter: VIN -> R1 -> U1[1] -> C1 -> GND
vin += r1[1]
r1[2] += u1[1]
c1[1] += u1[1]
c1[2] += gnd

# Ground connection for REF3033
u1[3] += gnd

# Output decoupling: U1[2] (OUT) -> C2 -> GND
c2[1] += u1[2]
c2[2] += gnd

# Output filter: U1[2] -> L1 -> VREF -> C3 -> GND
u1[2] += l1[1]
l1[2] += vref
c3[1] += vref
c3[2] += gnd

ERC()
