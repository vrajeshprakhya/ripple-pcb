from skidl import *

# Define nets
vdd   = Net("VDD")
gnd   = Net("GND")
vinp  = Net("VINP")
vinn  = Net("VINN")
vref  = Net("VREF")
vout  = Net("VOUT")

# Component Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate INA333
u1 = Part("test", "INA333", footprint="test:INA333")

# Power and Decoupling
u1[7] += vdd
u1[4] += gnd
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Signal Inputs
u1[3] += vinp
u1[2] += vinn

# Reference and Output
u1[5] += vref
u1[6] += vout

# Gain Resistor (Rg)
# Gain = 1 + (100k / Rg). For Rg=1k, Gain=101.
rg1 = R_0805(value="1k")
u1[1] += rg1[1]
rg1[2] += u1[8]

ERC()
