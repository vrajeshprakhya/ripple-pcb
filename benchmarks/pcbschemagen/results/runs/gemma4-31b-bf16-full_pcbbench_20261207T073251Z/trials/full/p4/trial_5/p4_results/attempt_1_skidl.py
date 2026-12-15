from skidl import *

# Define nets
line_in = Net("LINE_IN")
isns_iso = Net("ISNS_ISO")
vin = Net("VIN") # 50V Input
vdd = Net("VDD") # 3.3V Regulated
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin        # INPUT
ldo[1] += gnd        # ADJ/GND
ldo[2, 4] += vdd     # OUTPUT_1 and OUTPUT_2 tied together

# Decoupling for LDO
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

cout = C_0805(value="10uF")
cout[1] += vdd
cout[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in     # IP+
u1[4] += gnd         # IP- (Return path for the line current)
u1[8] += vdd         # VDD
u1[5] += gnd         # GND
u1[6] += gnd         # VREF
u1[7] += isns_iso    # VOUT

# Decoupling for ACS37010
cu1 = C_0805(value="100nF")
cu1[1] += vdd
cu1[2] += gnd

ERC()
