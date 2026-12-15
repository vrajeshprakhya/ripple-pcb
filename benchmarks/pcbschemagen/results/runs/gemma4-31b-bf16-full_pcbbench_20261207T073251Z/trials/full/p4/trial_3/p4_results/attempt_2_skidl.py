from skidl import *

# Define Nets
line_in = Net("LINE_IN")
isns_iso = Net("ISNS_ISO")
vin = Net("VIN") # 50V Input
vdd = Net("VDD") # 3.3V Rail
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin      # INPUT (supply_vdd)
ldo[1] += gnd      # ADJ/GND
ldo[2] += vdd      # OUTPUT_1
ldo[4] += vdd      # OUTPUT_2

# Decoupling for LDO INPUT pin (Fixes the supply_vdd decoupling error)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += vin
c_ldo_in[2] += gnd

# Decoupling for LDO OUTPUT pin
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd
c_ldo_out[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in   # IP+
u1[4] += Net("LINE_OUT") # IP-
u1[8] += vdd       # VDD
u1[5] += gnd       # GND
u1[6] += gnd       # VREF
u1[7] += isns_iso  # VOUT

# Decoupling for ACS37010 VDD
c_u1 = C_0805(value="100nF")
c_u1[1] += vdd
c_u1[2] += gnd

ERC()
