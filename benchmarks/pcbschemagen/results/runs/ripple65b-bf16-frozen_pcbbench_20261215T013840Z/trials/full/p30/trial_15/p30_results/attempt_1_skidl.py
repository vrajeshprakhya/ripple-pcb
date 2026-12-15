from skidl import *

# Define nets
tc_plus = Net("TC+")
tc_minus = Net("TC-")
vdd = Net("VDD")
gnd = Net("GND")
vout = Net("VOUT")

# AD8495 thermocouple amplifier
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_minus   # -IN (thermocouple minus)
u1[2] += NC         # REF (unused, offset adjustment not required)
u1[3] += gnd        # -Vs (negative supply)
u1[4] += NC         # NC (no connect)
u1[5] += vout       # SENSE (connect to OUT for normal operation)
u1[6] += vout       # OUT (output voltage)
u1[7] += vdd        # +Vs (positive supply)
u1[8] += tc_plus    # +IN (thermocouple plus)

# Decoupling capacitor for AD8495
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
