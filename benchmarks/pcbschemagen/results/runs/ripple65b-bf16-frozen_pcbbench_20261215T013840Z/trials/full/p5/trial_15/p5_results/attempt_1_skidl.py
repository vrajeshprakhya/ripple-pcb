from skidl import *

# Define nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# Passive templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate capacitors
c1 = C_0805(value="100nF")   # Input decoupling
c2 = C_0805(value="10uF")    # Output capacitor

# Instantiate LDO
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")

# Connect LDO pins
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[3] += vin      # INPUT
u1[4] += vout     # OUTPUT_2

# Input decoupling: 100nF between VIN and GND
c1[1] += vin
c1[2] += gnd

# Output capacitor: 10uF between VOUT and GND
c2[1] += vout
c2[2] += gnd

ERC()
