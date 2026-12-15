from skidl import *

# Define nets
tc_plus = Net("TC+")
tc_minus = Net("TC-")
vdd = Net("VDD")
gnd = Net("GND")
vout = Net("VOUT")

# Instantiate AD8495 thermocouple amplifier
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_minus   # -IN (thermocouple -)
u1[2] += NC         # REF (unused)
u1[3] += gnd        # -Vs (negative supply)
u1[4] += NC         # NC (no connect)
u1[5] += u1[6]      # SENSE tied to OUT for normal operation
u1[6] += vout       # OUT (output voltage)
u1[7] += vdd        # +Vs (positive supply)
u1[8] += tc_plus    # +IN (thermocouple +)

# 100nF decoupling capacitor between VDD and GND
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

ERC()
