from skidl import *

# Define nets
VIN  = Net("VIN")
VOUT = Net("VOUT")
GND  = Net("GND")

# TLV1117-33 LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += GND      # ADJ/GND
u1[2] += VOUT     # OUTPUT_1
u1[3] += VIN      # INPUT
u1[4] += VOUT     # OUTPUT_2

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling capacitor (100nF between VIN and GND)
c1 = C_0805(value="100nF")
c1[1] += VIN
c1[2] += GND

# Output bulk capacitor (10uF between VOUT and GND)
c2 = C_0805(value="10uF")
c2[1] += VOUT
c2[2] += GND

# Output high-frequency capacitor (100nF between VOUT and GND)
c3 = C_0805(value="100nF")
c3[1] += VOUT
c3[2] += GND

ERC()
