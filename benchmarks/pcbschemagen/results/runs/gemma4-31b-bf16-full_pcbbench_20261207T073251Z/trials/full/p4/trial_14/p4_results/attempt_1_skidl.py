from skidl import *

# Define nets
vin = Net("VIN") # 50V Input
vdd = Net("VDD") # 3.3V Rail
gnd = Net("GND")
line_in = Net("LINE_IN")
line_out = Net("LINE_OUT")
isns_iso = Net("ISNS_ISO")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Supply: LDO 3.3V
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin   # INPUT
ldo[1] += gnd   # ADJ/GND
ldo[2] += vdd   # OUTPUT_1
ldo[4] += vdd   # OUTPUT_2 (Parallel output)

# LDO Decoupling
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

cout = C_0805(value="10uF")
cout[1] += vdd
cout[2] += gnd

# Current Sensor: ACS37010
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in    # IP+
u1[4] += line_out   # IP-
u1[5] += gnd        # GND
u1[6] += gnd        # VREF (Reference to GND)
u1[7] += isns_iso   # VOUT
u1[8] += vdd        # VDD

# Decoupling for IC
cu1 = C_0805(value="100nF")
cu1[1] += vdd
cu1[2] += gnd

ERC()
