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
u1[6] += vdd         # VDD
u1[2] += gnd         # GND
u1[5] += sense       # SENSE
u1[1] += reset       # RESET (Open-drain)
u1[4] += Net("CT_NET") # CT (Delay programming)
u1[3] += NC          # MR (Manual Reset - internally pulled up)

# Decoupling capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Sense filter capacitor
c_sense = C_0805(value="100nF")
c_sense[1] += sense
c_sense[2] += gnd

# Reset pull-up resistor
r_pullup = R_0805(value="10k")
r_pullup[1] += vdd
r_pullup[2] += reset

# Delay timing resistor (CT to GND)
r_ct = R_0805(value="10k")
r_ct[1] += Net("CT_NET")
r_ct[2] += gnd

ERC()
