from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Instantiate TPS3808
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Connect IC pins
u1[6] += vdd          # VDD
u1[2] += gnd          # GND
u1[1] += reset             # RESET output (open-drain)
u1[3] += NC                # MR unused (internally pulled to VDD)

# Decoupling capacitor (100nF between VDD and GND)
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

# Pull-up resistor on RESET (10k to VDD)
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r1[1] += vdd
r1[2] += reset

# Threshold divider: SENSE -> R2 -> u1[5] -> R3 -> GND
r2 = Part("test", "R", value="1k", footprint="test:R_0805")
r3 = Part("test", "R", value="10k", footprint="test:R_0805")
sense += r2[1]
r2[2] += u1[5]
u1[5] += r3[1]
r3[2] += gnd

# Delay capacitor on CT pin (100nF to GND)
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
u1[4] += c2[1]
c2[2] += gnd

ERC()
