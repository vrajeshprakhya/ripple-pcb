from skidl import *

# Define nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")

# Instantiate INA333
u1 = Part("test", "INA333", footprint="test:INA333")

# Connect power
u1[7] += vdd
u1[4] += gnd

# Connect differential inputs
u1[3] += vinp
u1[2] += vinn

# Connect reference voltage
u1[5] += vref

# Connect output
u1[6] += vout

# Gain-setting resistor between pins 1 and 8
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1k")
u1[1] += r1[1]
u1[8] += r1[2]

# Decoupling capacitor between VDD and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
