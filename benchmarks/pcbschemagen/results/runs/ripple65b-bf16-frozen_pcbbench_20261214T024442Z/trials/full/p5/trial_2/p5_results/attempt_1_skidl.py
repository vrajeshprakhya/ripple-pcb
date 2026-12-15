from skidl import *

# Define nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# Instantiate LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[3] += vin      # INPUT (VDD)
u1[4] += vout     # OUTPUT_2

# Instantiate capacitors via TEMPLATE
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")   # Input decoupling
c2 = C_0805(value="10uF")    # Output stability

# Connect input decoupling capacitor between VIN and GND
c1[1] += vin
c1[2] += gnd

# Connect output capacitor between VOUT and GND
c2[1] += vout
c2[2] += gnd

ERC()
