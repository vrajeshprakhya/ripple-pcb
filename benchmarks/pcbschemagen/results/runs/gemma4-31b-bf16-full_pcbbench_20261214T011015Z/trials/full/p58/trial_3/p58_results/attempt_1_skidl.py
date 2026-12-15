from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# IC Connections
u1[6] += vdd           # VDD
u1[2] += gnd           # GND
u1[5] += sense         # SENSE
u1[1] += reset         # RESET (Open-drain)
u1[3] += Net("MR_NET") # Manual Reset
u1[4] += Net("CT_NET") # Delay Timing

# Decoupling capacitor for IC
cdec = C_0805(value="100nF")
cdec[1] += vdd
cdec[2] += gnd

# Reset output pull-up (Open-drain)
rpull_reset = R_0805(value="10k")
rpull_reset[1] += vdd
rpull_reset[2] += reset

# Manual Reset pull-up
rpull_mr = R_0805(value="10k")
rpull_mr[1] += vdd
rpull_mr[2] += Net("MR_NET")

# Delay timing capacitor
ctim = C_0805(value="1uF")
ctim[1] += Net("CT_NET")
ctim[2] += gnd

ERC()
