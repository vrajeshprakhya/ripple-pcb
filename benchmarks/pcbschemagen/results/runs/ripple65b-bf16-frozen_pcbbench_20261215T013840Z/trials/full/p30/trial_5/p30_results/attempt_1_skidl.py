from skidl import *

# Define nets
TCp = Net("TC+")
TCn = Net("TC-")
vdd = Net("VDD")
gnd = Net("GND")
vout = Net("VOUT")

# Instantiate AD8495
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += TCn          # -IN  (thermocouple -)
u1[2] += NC           # REF  (unused)
u1[3] += gnd          # -Vs  (negative supply)
u1[4] += NC           # NC   (no connect)
u1[5] += u1[6]        # SENSE to OUT (normal operation)
u1[6] += vout         # OUT  (output)
u1[7] += vdd          # +Vs  (positive supply)
u1[8] += TCp          # +IN  (thermocouple +)

# Decoupling capacitor
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
