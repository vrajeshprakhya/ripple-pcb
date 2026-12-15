from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate LDO
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")

# LDO Connections
u1[3] += vin    # Pin 3: INPUT
u1[1] += gnd    # Pin 1: ADJ/GND
u1[2] += vout   # Pin 2: OUTPUT_1
u1[4] += vout   # Pin 4: OUTPUT_2

# Input Filter Capacitor
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

# Output Filter Capacitor
cout = C_0805(value="10uF")
cout[1] += vout
cout[2] += gnd

# Decoupling Capacitor (Requirement: 100nF between VDD and GND)
cdec = C_0805(value="100nF")
cdec[1] += vin
cdec[2] += gnd

ERC()
