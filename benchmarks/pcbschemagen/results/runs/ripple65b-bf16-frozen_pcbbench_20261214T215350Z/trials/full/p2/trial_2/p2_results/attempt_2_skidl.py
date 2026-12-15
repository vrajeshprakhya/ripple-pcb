from skidl import *

vin = Net("VIN")
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")
outp = Net("OUTP")
outn = Net("OUTN")

u1 = Part("test", "AMC1350", footprint="test:AMC1350")

R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1.2M")
r2 = R_0805(value="10k")

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Resistor divider: VIN -> r1 -> INP -> r2 -> GND1
vin += r1[1]
r1[2] += u1[2]
u1[2] += r2[1]
r2[2] += gnd1

# INN to primary-side ground
u1[3] += gnd1

# Primary-side supply
u1[1] += vdd1
u1[4] += gnd1

# Secondary-side supply
u1[8] += vdd2
u1[5] += gnd2

# Decoupling capacitors
c1[1] += vdd1
c1[2] += gnd1
c2[1] += vdd2
c2[2] += gnd2

# Outputs
u1[7] += outp
u1[6] += outn

ERC()
