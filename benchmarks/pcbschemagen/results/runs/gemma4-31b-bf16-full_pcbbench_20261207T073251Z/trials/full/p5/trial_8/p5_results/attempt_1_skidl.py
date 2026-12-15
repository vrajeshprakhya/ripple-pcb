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
u1[3] += vin      # Pin 3: Input
u1[1] += gnd      # Pin 1: GND
u1[2] += vout     # Pin 2: Output 1
u1[4] += vout     # Pin 4: Output 2

# Input Filtering
cin_bulk = C_0805(value="10uF")
cin_bulk[1] += vin
cin_bulk[2] += gnd

# Decoupling capacitor for the IC (100nF between VDD/Input and GND)
cin_decouple = C_0805(value="100nF")
cin_decouple[1] += vin
cin_decouple[2] += gnd

# Output Filtering
cout = C_0805(value="10uF")
cout[1] += vout
cout[2] += gnd

ERC()
