from skidl import *

# Define Nets
vin = Net("VIN")           # 50V Input
gnd_iso = Net("GND_ISO")   # Isolated Ground
vdd_iso = Net("VDD_ISO")   # 3.3V Isolated Supply
line_in = Net("LINE_IN")   # Current path input
line_out = Net("LINE_OUT") # Current path output
isns_iso = Net("ISNS_ISO") # Isolated analog output

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V Supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin              # INPUT (supply_vdd)
ldo[1] += gnd_iso          # ADJ/GND (supply_gnd)
ldo[2] += vdd_iso          # OUTPUT_1
ldo[4] += vdd_iso          # OUTPUT_2

# Decoupling for TLV1117-33 INPUT (Fixes the CRITICAL error)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += vin
c_ldo_in[2] += gnd_iso

# Decoupling for LDO output
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd_iso
c_ldo_out[2] += gnd_iso

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[8] += vdd_iso           # VDD
u1[5] += gnd_iso           # GND
u1[6] += gnd_iso           # VREF
u1[1] += line_in           # IP+
u1[4] += line_out          # IP-
u1[7] += isns_iso          # VOUT

# Decoupling for ACS37010 VDD
c_u1 = C_0805(value="100nF")
c_u1[1] += vdd_iso
c_u1[2] += gnd_iso

ERC()
