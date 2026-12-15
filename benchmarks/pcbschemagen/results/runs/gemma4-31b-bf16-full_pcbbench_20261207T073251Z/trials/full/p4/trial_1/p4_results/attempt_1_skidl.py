from skidl import *

# Define Nets
line_in = Net("LINE_IN")
isns_iso = Net("ISNS_ISO")
vin_50v = Net("VIN_50V")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin_50v    # Input
ldo[1] += gnd         # GND
ldo[2] += vdd_3v3     # Output 1
ldo[4] += vdd_3v3     # Output 2

# Decoupling for LDO output
c_ldo = C_0805(value="10uF")
c_ldo[1] += vdd_3v3
c_ldo[2] += gnd

# Hall-effect Current Sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in      # IP+ (Current path in)
u1[4] += NC           # IP- (Current path out - usually connected to load, here marked NC as it's the exit)
u1[8] += vdd_3v3      # VDD
u1[5] += gnd          # GND
u1[6] += gnd          # VREF
u1[7] += isns_iso     # VOUT

# Decoupling for ACS37010 VDD
c_dec = C_0805(value="100nF")
c_dec[1] += vdd_3v3
c_dec[2] += gnd

# Note: In a real circuit, IP- (pin 4) would connect to the load. 
# Since the task defines LINE_IN as the input node and focuses on the sensor, 
# we treat the current path as LINE_IN -> IP+ -> IP- -> Load.
# To avoid ERC errors on unconnected pins for the specific part definition:
u1[4] += Net("LINE_OUT") 

ERC()
