from skidl import *

# Define nets
tc_p  = Net("TC+")
tc_n  = Net("TC-")
vdd   = Net("VDD")
gnd   = Net("GND")
vout  = Net("VOUT")
ref   = Net("REF")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate AD8495
u1 = Part("test", "AD8495", footprint="test:AD8495")

# Connect thermocouple inputs
u1[1] += tc_n          # -IN
u1[8] += tc_p          # +IN

# Power supply
u1[3] += gnd           # -Vs
u1[7] += vdd           # +Vs

# Output and sense
u1[6] += vout          # OUT
u1[5] += u1[6]         # SENSE tied to OUT

# Reference divider (100k / 100k -> 2.5V)
r1 = R_0805(value="100k")
r2 = R_0805(value="100k")
r1[1] += vdd
r1[2] += ref
r2[1] += ref
r2[2] += gnd
u1[2] += ref           # REF

# Unused pin
u1[4] += NC

# Decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
