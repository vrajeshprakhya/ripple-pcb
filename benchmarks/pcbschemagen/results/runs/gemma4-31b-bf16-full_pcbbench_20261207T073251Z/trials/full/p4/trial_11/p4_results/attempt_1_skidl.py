from skidl import *

# Define Nets
line_in = Net("LINE_IN")
isns_iso = Net("ISNS_ISO")
vin = Net("VIN") # Input supply for the LDO
vdd = Net("VDD")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin      # INPUT
ldo[1] += gnd      # ADJ/GND
ldo[2] += vdd      # OUTPUT_1
ldo[4] += vdd      # OUTPUT_2 (Parallel output pin)

# LDO Bulk Capacitor
c_bulk = C_0805(value="10uF")
c_bulk[1] += vdd
c_bulk[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in   # IP+
u1[4] += Net("LINE_OUT") # IP- (Current path exit)
u1[8] += vdd       # VDD
u1[5] += gnd       # GND
u1[6] += vdd       # VREF (Connected to VDD for ratiometric)
u1[7] += isns_iso # VOUT

# Decoupling capacitor for ACS37010
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

ERC()
