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

# Decoupling capacitor for the IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Input connections
u1[3] += vinp   # +In
u1[2] += vinn   # -In

# Reference voltage connection
u1[5] += vref   # Ref

# Output connection
u1[6] += vout   # Out

# Gain setting resistor (Rg)
# G = 1 + (50k / Rg). Using 470 ohm for G approx 107
rg1 = R_0805(value="470")
u1[1] += rg1[1]
u1[8] += rg1[2]

ERC()
