from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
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

# Gain Setting Resistor (Rg)
# Typical value for load cells depends on required gain; using 100k for example
rg1 = R_0805(value="100k")
u1[1] += rg1[1]
u1[8] += rg1[2]

ERC()
