from skidl import *

# Define nets
line_in = Net("LINE_IN")
isns_iso = Net("ISNS_ISO")
vdd = Net("VDD")
gnd = Net("GND")
isense_gnd = Net("ISENSE_GND")
vref = Net("VREF")

# Instantiate the isolated current sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in      # IP+ (Current path +)
u1[4] += isense_gnd   # IP- (Current path -)
u1[5] += gnd          # GND
u1[6] += vref         # VREF
u1[7] += isns_iso     # VOUT (isolated analog output)
u1[8] += vdd          # VDD

# Decoupling capacitor for the IC
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
