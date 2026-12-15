from skidl import *

# Define Nets
line_in = Net("LINE_IN")
isns_iso = Net("ISNS_ISO")
vin = Net("VIN")
vdd = Net("VDD")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin      # INPUT (supply_vdd)
ldo[1] += gnd      # ADJ/GND
ldo[2] += vdd      # OUTPUT_1
ldo[4] += vdd      # OUTPUT_2

# Decoupling for LDO INPUT (supply_vdd)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += vin
c_ldo_in[2] += gnd

# Bulk capacitor for LDO OUTPUT stability
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd
c_ldo_out[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in   # IP+
u1[4] += Net("LINE_OUT") # IP-
u1[8] += vdd       # VDD (supply_vdd)
u1[5] += gnd       # GND
u1[6] += vdd       # VREF
u1[7] += isns_iso  # VOUT

# Decoupling for ACS37010 VDD (supply_vdd)
c_u1_dec = C_0805(value="100nF")
c_u1_dec[1] += vdd
c_u1_dec[2] += gnd

ERC()
