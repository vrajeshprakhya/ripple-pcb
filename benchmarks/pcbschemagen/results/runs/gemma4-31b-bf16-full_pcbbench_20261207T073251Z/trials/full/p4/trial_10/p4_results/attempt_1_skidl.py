from skidl import *

# Define Nets
vin = Net("VIN")           # 50V Input
vdd_3v3 = Net("VDD_3V3")   # 3.3V Regulated Rail
gnd = Net("GND")           # System Ground
line_in = Net("LINE_IN")   # High voltage current path in
isns_iso = Net("ISNS_ISO") # Isolated analog output

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin              # Input
ldo[1] += gnd              # GND
ldo[2] += vdd_3v3          # Output 1
ldo[4] += vdd_3v3          # Output 2 (Parallel output pins)

# LDO Decoupling
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

cout = C_0805(value="10uF")
cout[1] += vdd_3v3
cout[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[8] += vdd_3v3           # VDD
u1[5] += gnd               # GND
u1[6] += gnd               # VREF (Reference to GND)
u1[1] += line_in           # IP+ (Current Path In)
u1[4] += Net("LINE_OUT")   # IP- (Current Path Out)
u1[7] += isns_iso          # VOUT (Analog Output)

# Decoupling for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd_3v3
c_dec[2] += gnd

ERC()
