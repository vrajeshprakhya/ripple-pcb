from skidl import *

# Define Nets
line_in = Net("LINE_IN")
isns_iso = Net("ISNS_ISO")
vin = Net("VIN") # 50V Input
vdd = Net("VDD") # 3.3V Rail
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator to provide 3.3V from 50V
# Note: TLV1117-33 is used to step down VIN to VDD
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin      # INPUT
ldo[1] += gnd      # ADJ/GND
ldo[2] += vdd      # OUTPUT_1
ldo[4] += vdd      # OUTPUT_2 (Parallel output)

# Decoupling for LDO output
c_ldo = C_0805(value="100nF")
c_ldo[1] += vdd
c_ldo[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in   # IP+ (Current path in)
u1[4] += Net("LINE_OUT") # IP- (Current path out)
u1[8] += vdd       # VDD
u1[5] += gnd       # GND
u1[6] += gnd       # VREF (Reference tied to GND for basic sensing)
u1[7] += isns_iso  # VOUT (Isolated analog signal)

# Decoupling for ACS37010
c_u1 = C_0805(value="100nF")
c_u1[1] += vdd
c_u1[2] += gnd

ERC()
