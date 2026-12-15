from skidl import *

# Define Nets
vin = Net("VIN")             # 50V Input
vdd_3v3 = Net("VDD_3V3")     # Regulated 3.3V
gnd = Net("GND")             # System Ground
line_in = Net("LINE_IN")     # High voltage current input
line_out = Net("LINE_OUT")   # High voltage current output
isns_iso = Net("ISNS_ISO")   # Isolated analog output

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin                # Input
ldo[1] += gnd                # GND
ldo[2] += vdd_3v3            # Output 1
ldo[4] += vdd_3v3            # Output 2 (Parallel output pins)

# LDO Decoupling/Stability
cin = C_0805(value="10uF")
cout = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd
cout[1] += vdd_3v3
cout[2] += gnd

# Hall-effect Isolated Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[8] += vdd_3v3             # VDD
u1[5] += gnd                 # GND
u1[6] += gnd                 # VREF (Connect to GND for 0V ref)
u1[7] += isns_iso            # VOUT

# Current Path
u1[1] += line_in             # IP+
u1[4] += line_out            # IP-

# IC Decoupling (100nF between VDD and GND)
cdep = C_0805(value="100nF")
cdep[1] += vdd_3v3
cdep[2] += gnd

ERC()
