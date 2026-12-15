from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
tc_plus = Net("TC+")
tc_minus = Net("TC-")
vout = Net("VOUT")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate AD8495
u1 = Part("test", "AD8495", footprint="test:AD8495")

# Power connections
u1[7] += vdd        # +Vs
u1[3] += gnd        # -Vs

# Input connections
u1[8] += tc_plus    # +IN
u1[1] += tc_minus   # -IN

# Reference and Sense
u1[2] += gnd        # REF (Ground for 0V offset)
u1[6] += vout       # Output voltage
u1[5] += vout       # SENSE connected to OUT

# Unused pins
u1[4] += NC         # NC

# Decoupling capacitor (100nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
