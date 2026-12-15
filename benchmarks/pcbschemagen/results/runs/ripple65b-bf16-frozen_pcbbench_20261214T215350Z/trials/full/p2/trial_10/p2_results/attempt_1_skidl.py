from skidl import *

# Nets
vin   = Net("VIN")
vdd1  = Net("VDD1")
gnd1  = Net("GND1")
vdd2  = Net("VDD2")
gnd2  = Net("GND2")
vsense = Net("VSENSE")
outp  = Net("OUTP")
outn  = Net("OUTN")

# Isolated amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1
u1[2] += vsense
u1[3] += gnd1
u1[4] += gnd1
u1[5] += gnd2
u1[6] += outn
u1[7] += outp
u1[8] += vdd2

# Resistor divider
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="3.3M")
r2 = R_0805(value="27k")

vin   += r1[1]
r1[2] += vsense
vsense += r2[1]
r2[2] += gnd1

# Decoupling capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

c1[1] += vdd1
c1[2] += gnd1
c2[1] += vdd2
c2[2] += gnd2

ERC()
