from skidl import *

# Define nets
VINP = Net("VINP")
VINN = Net("VINN")
VREF = Net("VREF")
VDD  = Net("VDD")
GND  = Net("GND")
VOUT = Net("VOUT")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instrumentation amplifier
u1 = Part("test", "INA333", footprint="test:INA333")

# Gain-setting resistor between pins 1 and 8
rg = R_0805(value="1k")
u1[1] += rg[1]
u1[8] += rg[2]

# Differential inputs
u1[2] += VINN
u1[3] += VINP

# Power and reference
u1[4] += GND
u1[5] += VREF
u1[6] += VOUT
u1[7] += VDD

# Power supply decoupling
c1 = C_0805(value="100nF")
c1[1] += VDD
c1[2] += GND

# VREF bias divider (VDD/2 = 1.65V)
r1 = R_0805(value="100k")
r2 = R_0805(value="100k")
r1[1] += VDD
r1[2] += VREF
r2[1] += VREF
r2[2] += GND

# VREF bypass capacitor
c2 = C_0805(value="100nF")
c2[1] += VREF
c2[2] += GND

ERC()
