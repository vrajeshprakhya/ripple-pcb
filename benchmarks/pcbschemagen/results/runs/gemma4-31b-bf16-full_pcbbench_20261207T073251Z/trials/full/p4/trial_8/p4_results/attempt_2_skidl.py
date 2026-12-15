from skidl import *

# Define Nets
vin = Net("VIN")
gnd = Net("GND")
vdd = Net("VDD")
line_in = Net("LINE_IN")
line_out = Net("LINE_OUT")
isns_iso = Net("ISNS_ISO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += vin      # INPUT
u_ldo[1] += gnd      # ADJ/GND
u_ldo[2] += vdd      # OUTPUT_1
u_ldo[4] += vdd      # OUTPUT_2

# Decoupling for LDO Input (Fixes missing decoupling on supply_vdd for TLV1117)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += vin
c_ldo_in[2] += gnd

# Decoupling for LDO Output (Stability)
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd
c_ldo_out[2] += gnd

# Hall-effect Current Sensor
u_sensor = Part("test", "ACS37010", footprint="test:ACS37010")
u_sensor[8] += vdd      # VDD
u_sensor[5] += gnd      # GND
u_sensor[6] += vdd      # VREF
u_sensor[7] += isns_iso # VOUT
u_sensor[1] += line_in   # IP+
u_sensor[4] += line_out  # IP-

# IC Decoupling Capacitor (100nF between VDD and GND)
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

ERC()
