from skidl import *

# Define Nets
line_in = Net("LINE_IN")
isns_iso = Net("ISNS_ISO")
vin_50v = Net("VIN_50V")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin_50v    # INPUT
ldo[1] += gnd        # ADJ/GND
ldo[2] += vdd_3v3    # OUTPUT_1
ldo[4] += vdd_3v3    # OUTPUT_2

# Decoupling for LDO Input (Fixes missing decoupling on supply_vdd for TLV1117)
c_in = C_0805(value="100nF")
c_in[1] += vin_50v
c_in[2] += gnd

# Decoupling for LDO Output / VDD Rail
c_out = C_0805(value="100nF")
c_out[1] += vdd_3v3
c_out[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in     # IP+
u1[4] += Net("LINE_OUT") # IP-
u1[8] += vdd_3v3     # VDD
u1[5] += gnd         # GND
u1[6] += gnd         # VREF
u1[7] += isns_iso    # VOUT

# Decoupling for ACS37010 VDD
c_u1 = C_0805(value="100nF")
c_u1[1] += vdd_3v3
c_u1[2] += gnd

ERC()
