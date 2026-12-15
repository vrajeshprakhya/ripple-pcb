from skidl import *

# Define nets
tc_plus = Net("TC+")
tc_minus = Net("TC-")
vdd = Net("VDD")
gnd = Net("GND")
vout = Net("VOUT")

# Instantiate AD8495
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_minus   # -IN
u1[2] += gnd        # REF
u1[3] += gnd        # -Vs
u1[4] += NC         # NC
u1[5] += u1[6]      # SENSE to OUT
u1[6] += vout       # OUT
u1[7] += vdd        # +Vs
u1[8] += tc_plus    # +IN

# Decoupling capacitor
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
