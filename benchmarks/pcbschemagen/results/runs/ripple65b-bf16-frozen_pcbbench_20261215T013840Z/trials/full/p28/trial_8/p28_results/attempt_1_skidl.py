from skidl import *

# Nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# INA333 instrumentation amplifier
u1 = Part("test", "INA333", footprint="test:INA333")

# Gain-setting resistor between pins 1 and 8 (Rg = 1k -> gain ~101)
r_gain = R_0805(value="1k")
u1[1] += r_gain[1]
u1[8] += r_gain[2]

# Differential inputs
u1[2] += vinn
u1[3] += vinp

# Power and reference
u1[4] += gnd
u1[5] += vref
u1[6] += vout
u1[7] += vdd

# Decoupling capacitor (100nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# VREF biasing: VDD/2 = 1.65V via 100k/100k divider
r1 = R_0805(value="100k")
r2 = R_0805(value="100k")
vdd += r1[1]
r1[2] += vref
vref += r2[1]
r2[2] += gnd

# Filter capacitor for VREF
c2 = C_0805(value="100nF")
c2[1] += vref
c2[2] += gnd

ERC()
