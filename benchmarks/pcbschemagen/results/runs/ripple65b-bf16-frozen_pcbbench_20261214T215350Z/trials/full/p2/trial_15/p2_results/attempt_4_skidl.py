from skidl import *

# Define nets
vin     = Net("VIN")
outp    = Net("OUTP")
outn    = Net("OUTN")
vdd1    = Net("VDD1")
gnd1    = Net("GND1")
vdd2    = Net("VDD2")
gnd2    = Net("GND2")
div_mid = Net("DIV_MID")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor divider: 400V -> ~3.3V
r1 = R_0805(value="1.2M")
r2 = R_0805(value="10k")

# Decoupling capacitors
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Isolated amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Connect resistor divider
r1[1] += vin
r1[2] += div_mid
r2[1] += div_mid
r2[2] += gnd1

# Connect AMC1350 primary side
u1[1] += vdd1       # VDD1
u1[2] += div_mid    # INP
u1[3] += gnd1       # INN
u1[4] += gnd1       # GND1

# Connect AMC1350 secondary side
u1[5] += gnd2       # GND2
u1[6] += outn       # OUTN
u1[7] += outp       # OUTP
u1[8] += vdd2       # VDD2

# Decoupling capacitors
c1[1] += vdd1
c1[2] += gnd1
c2[1] += vdd2
c2[2] += gnd2

ERC()
