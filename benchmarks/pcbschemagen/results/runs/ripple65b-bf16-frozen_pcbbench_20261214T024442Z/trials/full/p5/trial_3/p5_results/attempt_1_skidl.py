from skidl import *

# Define nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# Instantiate the LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd      # ADJ/GND -> GND
u1[2] += vout     # OUTPUT_1 -> VOUT
u1[3] += vin      # INPUT -> VIN
u1[4] += vout     # OUTPUT_2 -> VOUT

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Decoupling and bulk capacitors
c1 = C_0805(value="100nF")  # Input decoupling
c2 = C_0805(value="100nF")  # Output decoupling
c3 = C_0805(value="10uF")   # Input bulk
c4 = C_0805(value="10uF")   # Output bulk

# Connect input decoupling (VIN to GND)
c1[1] += vin
c1[2] += gnd

# Connect output decoupling (VOUT to GND)
c2[1] += vout
c2[2] += gnd

# Connect input bulk capacitor (VIN to GND)
c3[1] += vin
c3[2] += gnd

# Connect output bulk capacitor (VOUT to GND)
c4[1] += vout
c4[2] += gnd

ERC()
