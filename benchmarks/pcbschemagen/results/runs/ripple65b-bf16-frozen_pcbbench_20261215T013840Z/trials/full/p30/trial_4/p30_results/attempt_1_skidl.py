from skidl import *

# Nets
tc_plus = Net("TC+")
tc_minus = Net("TC-")
vdd = Net("VDD")
gnd = Net("GND")
vout = Net("VOUT")
vdd_half = Net("VDD_HALF")

# IC: AD8495
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_minus   # -IN
u1[2] += vdd_half   # REF
u1[3] += gnd        # -Vs
u1[4] += NC         # NC
u1[5] += vout       # SENSE
u1[6] += vout       # OUT
u1[7] += vdd        # +Vs
u1[8] += tc_plus    # +IN

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Decoupling capacitor for AD8495
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Reference voltage divider (VDD/2)
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vdd += r1[1]
r1[2] += vdd_half
vdd_half += r2[1]
r2[2] += gnd

# Filter capacitor for reference
c2 = C_0805(value="10uF")
c2[1] += vdd_half
c2[2] += gnd

# Output filter capacitor
c3 = C_0805(value="100nF")
c3[1] += vout
c3[2] += gnd

ERC()
