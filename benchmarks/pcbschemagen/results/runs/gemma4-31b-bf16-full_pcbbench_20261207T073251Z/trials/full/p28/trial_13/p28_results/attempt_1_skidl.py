from skidl import *

# Define nets
vdd   = Net("VDD")
gnd   = Net("GND")
vinp  = Net("VINP")
vinn  = Net("VINN")
vref  = Net("VREF")
vout  = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate INA333
u1 = Part("test", "INA333", footprint="test:INA333")

# Power and Decoupling
u1[7] += vdd
u1[4] += gnd
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Inputs and Outputs
u1[3] += vinp  # Non-inverting input
u1[2] += vinn  # Inverting input
u1[6] += vout  # Output
u1[5] += vref  # Reference voltage

# Gain Resistor Rg (Pins 1 and 8)
# Rg = 10k for G = 1 + (100k/10k) = 11
rg1 = R_0805(value="10k")
u1[1] += rg1[1]
rg1[2] += u1[8]

ERC()
