from skidl import *

# Define nets
vdd   = Net("VDD")
gnd   = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate passives FIRST (before IC connections)
r1 = R_0805(value="10k")     # RESET pull-up
c1 = C_0805(value="100nF")   # Delay capacitor for CT
c2 = C_0805(value="100nF")   # Decoupling capacitor

# Instantiate TPS3808 supervisor IC
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Connect IC pins (using pin numbers)
u1[6] += vdd      # VDD
u1[2] += gnd      # GND
u1[5] += sense    # SENSE
u1[1] += reset    # RESET (open-drain)
u1[4] += c1[1]    # CT to delay capacitor
u1[3] += NC       # MR unused

# Connect RESET pull-up
r1[1] += reset
r1[2] += vdd

# Connect delay capacitor to ground
c1[2] += gnd

# Connect decoupling capacitor
c2[1] += vdd
c2[2] += gnd

ERC()
