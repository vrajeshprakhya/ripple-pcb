from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate INA333
u1 = Part("test", "INA333", footprint="test:INA333")

# Power and Ground connections
u1[7] += vdd    # V+
u1[4] += gnd    # V-

# Input connections
u1[3] += vinp   # +In
u1[2] += vinn   # -In

# Reference and Output
u1[5] += vref   # Ref
u1[6] += vout   # OUT

# Gain setting resistor Rg (Gain = 1 + 100k/Rg)
# For G=101, Rg = 1k
rg1 = R_0805(value="1k")
u1[1] += rg1[1]
u1[8] += rg1[2]

# Decoupling capacitor for VDD
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

ERC()
