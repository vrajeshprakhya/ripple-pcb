from skidl import *

# Define nets
vin  = Net("VIN")
gnd  = Net("GND")
vref = Net("VREF")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate REF3033 voltage reference
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Input filtering and decoupling
r1 = R_0805(value="100")          # Series input resistor
r1[1] += vin
r1[2] += u1[1]                    # REF3033 IN pin

c1 = C_0805(value="100nF")        # Input decoupling / filter cap
c1[1] += u1[1]
c1[2] += gnd

c2 = C_0805(value="10uF")         # Input bulk capacitor
c2[1] += vin
c2[2] += gnd

# Output decoupling directly on OUT pin (required by topology check)
c5 = C_0805(value="100nF")
c5[1] += u1[2]                    # REF3033 OUT pin
c5[2] += gnd

# Output filtering
r2 = R_0805(value="100")          # Series output resistor
u1[2] += r2[1]                    # REF3033 OUT pin
r2[2] += vref

c3 = C_0805(value="100nF")        # Output filter cap
c3[1] += vref
c3[2] += gnd

c4 = C_0805(value="10uF")         # Output bulk capacitor
c4[1] += vref
c4[2] += gnd

# Ground connection for REF3033
u1[3] += gnd

ERC()
