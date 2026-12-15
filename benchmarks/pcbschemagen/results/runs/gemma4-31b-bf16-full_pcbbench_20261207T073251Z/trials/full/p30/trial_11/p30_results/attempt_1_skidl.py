from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
tc_plus = Net("TC+")
tc_minus = Net("TC-")
vout = Net("VOUT")

# Instantiate IC
u1 = Part("test", "AD8495", footprint="test:AD8495")

# Power and Reference connections
u1[7] += vdd        # +Vs
u1[3] += gnd        # -Vs
u1[2] += gnd        # REF (Zero offset)

# Input connections
u1[8] += tc_plus    # +IN
u1[1] += tc_minus   # -IN

# Output and Sense connections
u1[6] += vout       # Output voltage
u1[5] += vout       # SENSE connected to OUT

# Unused pins
u1[4] += NC         # NC pin

# Decoupling capacitor
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
