from skidl import *

# Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")
vdd2 = Net("VDD2")
gnd_pri = Net("GND_PRI")
gnd_sec_ls = Net("GND_SEC_LS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor divider
r1 = R_0805(value="4.7M")
r2 = R_0805(value="4.7k")

# Decoupling capacitors
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# AMC1350 isolated amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Connect resistor divider
vin += r1[1]
r1[2] += r2[1]
r2[2] += gnd_pri
r2[1] += u1[2]      # INP
u1[3] += gnd_pri    # INN

# Connect output
u1[6] += outn       # OUTN
u1[7] += outp       # OUTP

# Connect power pins
u1[1] += vdd1       # VDD1
u1[4] += gnd_pri    # GND1
u1[8] += vdd2       # VDD2
u1[5] += gnd_sec_ls # GND2

# Decoupling capacitors
c1[1] += vdd1
c1[2] += gnd_pri
c2[1] += vdd2
c2[2] += gnd_sec_ls

ERC()
