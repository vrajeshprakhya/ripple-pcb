from skidl import *

# Define nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate INA333
u1 = Part("test", "INA333", footprint="test:INA333")

# Gain-setting resistor (Rg between pins 1 and 8)
rg1 = R_0805(value="1k")
u1[1] += rg1[1]
u1[8] += rg1[2]

# Differential inputs
u1[2] += vinn
u1[3] += vinp

# Power supply
u1[4] += gnd
u1[7] += vdd

# Reference voltage
u1[5] += vref

# Output
u1[6] += vout

# VREF divider: VDD -> R1 -> VREF -> R2 -> GND
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vdd += r1[1]
r1[2] += vref
vref += r2[1]
r2[2] += gnd

# VREF filter capacitor
c1 = C_0805(value="100nF")
c1[1] += vref
c1[2] += gnd

# Decoupling capacitor for INA333 (VDD to GND)
c2 = C_0805(value="100nF")
c2[1] += u1[7]
c2[2] += u1[4]

ERC()
