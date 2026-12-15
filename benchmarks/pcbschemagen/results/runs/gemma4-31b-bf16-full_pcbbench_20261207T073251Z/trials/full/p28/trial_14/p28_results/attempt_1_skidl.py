from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
vinp = Net("VINP")
vinn = Net("VINN")
vout = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate INA333
u1 = Part("test", "INA333", footprint="test:INA333")

# Power and Ground connections
u1[7] += vdd    # V+
u1[4] += gnd    # V-

# Decoupling capacitor for VDD
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Input connections
u1[3] += vinp   # +In
u1[2] += vinn   # -In

# Reference voltage connection
u1[5] += vref   # Ref

# Output connection
u1[6] += vout   # OUT

# Gain setting resistor Rg (Pins 1 and 8)
# Using 1k for a gain of approx 51
rg1 = R_0805(value="1k")
u1[1] += rg1[1]
rg1[2] += u1[8]

ERC()
