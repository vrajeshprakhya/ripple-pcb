from skidl import *

# Define nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instrumentation amplifier
u1 = Part("test", "INA333", footprint="test:INA333")

# Power connections
u1[7] += vdd      # V+
u1[4] += gnd      # V-

# Differential inputs
u1[3] += vinp     # Non-inverting input
u1[2] += vinn     # Inverting input

# Reference voltage
u1[5] += vref     # REF

# Output
u1[6] += vout     # OUT

# Gain-setting resistor between pins 1 and 8 (Rg = 1k -> gain ~101)
rg = R_0805(value="1k")
rg[1] += u1[1]
rg[2] += u1[8]

# Decoupling capacitor (100nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
