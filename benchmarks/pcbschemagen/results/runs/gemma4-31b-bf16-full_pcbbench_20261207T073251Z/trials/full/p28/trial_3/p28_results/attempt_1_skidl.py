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

# Power connections
u1[7] += vdd
u1[4] += gnd

# Decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Signal connections
u1[3] += vinp
u1[2] += vinn
u1[5] += vref
u1[6] += vout

# Gain resistor Rg (Pins 1 and 8)
# Using 100 Ohm for significant gain (standard value)
rg1 = R_0805(value="100")
rg1[1] += u1[1]
rg1[2] += u1[8]

ERC()
