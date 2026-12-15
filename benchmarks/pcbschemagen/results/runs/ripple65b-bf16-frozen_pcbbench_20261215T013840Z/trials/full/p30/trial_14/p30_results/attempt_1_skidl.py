from skidl import *

# Define nets
tc_pos = Net("TC+")
tc_neg = Net("TC-")
vdd    = Net("VDD")
gnd    = Net("GND")
vout   = Net("VOUT")
vref   = Net("VREF")

# Instantiate AD8495
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_neg          # -IN to TC-
u1[2] += vref            # REF to mid-supply reference
u1[3] += gnd             # -Vs to GND
u1[4] += NC              # NC
u1[5] += vout            # SENSE to OUT
u1[6] += vout            # OUT to VOUT
u1[7] += vdd             # +Vs to VDD
u1[8] += tc_pos          # +IN to TC+

# Resistor divider for VREF (2.5 V)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vdd += r1[1]
r1[2] += vref
vref += r2[1]
r2[2] += gnd

# Decoupling capacitor
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
