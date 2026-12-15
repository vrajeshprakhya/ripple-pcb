from skidl import *

# Define Nets
vin = Net("VIN_50V")
vdd = Net("VDD_3V3")
gnd = Net("GND")
line_in = Net("LINE_IN")
line_out = Net("LINE_OUT")
isns_iso = Net("ISNS_ISO")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin       # INPUT
ldo[1] += gnd       # ADJ/GND
ldo[2] += vdd       # OUTPUT_1
ldo[4] += vdd       # OUTPUT_2 (parallel output)

# LDO Filtering
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

cout = C_0805(value="10uF")
cout[1] += vdd
cout[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in     # IP+
u1[4] += line_out    # IP-
u1[5] += gnd         # GND
u1[6] += vdd         # VREF
u1[7] += isns_iso    # VOUT
u1[8] += vdd         # VDD

# Decoupling for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

ERC()
