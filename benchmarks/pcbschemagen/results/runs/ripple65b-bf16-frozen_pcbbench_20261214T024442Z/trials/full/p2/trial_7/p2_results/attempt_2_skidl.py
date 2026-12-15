from skidl import *

# Nets
vin   = Net("VIN")
outp  = Net("OUTP")
outn  = Net("OUTN")
vdd1  = Net("VDD1")
gnd1  = Net("GND1")
vdd2  = Net("VDD2")
gnd2  = Net("GND2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Resistor divider: VIN -> R1 -> R2 -> R3 -> INP, R4 from INP to GND1
r1 = R_0805(value="100k")
r2 = R_0805(value="10k")
r3 = R_0805(value="10k")
r4 = R_0805(value="1k")

vin += r1[1]
r1[2] += r2[1]
r2[2] += r3[1]
r3[2] += u1[2]   # INP
r4[1] += u1[2]
r4[2] += gnd1
u1[3] += gnd1    # INN

# Outputs
u1[7] += outp    # OUTP
u1[6] += outn    # OUTN

# Supplies
u1[1] += vdd1    # VDD1
u1[4] += gnd1    # GND1
u1[5] += gnd2    # GND2
u1[8] += vdd2    # VDD2

# Decoupling capacitors
c1 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

ERC()
