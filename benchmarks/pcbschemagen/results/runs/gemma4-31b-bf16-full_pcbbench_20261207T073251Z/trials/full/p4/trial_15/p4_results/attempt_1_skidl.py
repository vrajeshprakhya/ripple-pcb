from skidl import *

# Define Nets
line_in = Net("LINE_IN")
line_out = Net("LINE_OUT")
vdd_in = Net("VDD_IN")
vdd_3v3 = Net("VDD_3V3")
gnd_iso = Net("GND_ISO")
isns_iso = Net("ISNS_ISO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vdd_in      # INPUT
ldo[1] += gnd_iso     # ADJ/GND
ldo[2] += vdd_3v3     # OUTPUT_1
ldo[4] += vdd_3v3     # OUTPUT_2 (Parallel output)

# LDO Decoupling
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += vdd_in
c_ldo_in[2] += gnd_iso

c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd_iso

# Hall Effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in      # IP+
u1[4] += line_out     # IP-
u1[5] += gnd_iso      # GND
u1[6] += vdd_3v3      # VREF
u1[7] += isns_iso     # VOUT
u1[8] += vdd_3v3      # VDD

# Sensor Decoupling
c_u1_dec = C_0805(value="100nF")
c_u1_dec[1] += vdd_3v3
c_u1_dec[2] += gnd_iso

ERC()
