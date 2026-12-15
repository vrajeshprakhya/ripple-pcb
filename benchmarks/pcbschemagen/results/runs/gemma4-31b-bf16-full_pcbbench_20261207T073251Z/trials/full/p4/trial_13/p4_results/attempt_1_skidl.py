from skidl import *

# Define Nets
vin_50v = Net("VIN_50V")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")
line_in = Net("LINE_IN")
line_out = Net("LINE_OUT")
isns_iso = Net("ISNS_ISO")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin_50v    # INPUT
ldo[1] += gnd        # ADJ/GND
ldo[2] += vdd_3v3    # OUTPUT_1
ldo[4] += vdd_3v3    # OUTPUT_2 (Parallel output)

# LDO Decoupling/Stability Capacitors
cin = C_0805(value="10uF")
cout = C_0805(value="10uF")
cin[1] += vin_50v
cin[2] += gnd
cout[1] += vdd_3v3
cout[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[8] += vdd_3v3     # VDD
u1[5] += gnd         # GND
u1[1] += line_in     # IP+
u1[4] += line_out    # IP-
u1[6] += vdd_3v3     # VREF (Reference voltage)
u1[7] += isns_iso    # VOUT

# IC Decoupling Capacitor (100nF)
cdec = C_0805(value="100nF")
cdec[1] += vdd_3v3
cdec[2] += gnd

ERC()
